// board-check: compare the board with what is really there.
//
//   node board-check.mjs --root <project folder> [options]
//
//   --main <branch>         the main branch (default: main)
//   --board <file>          the board (default: docs/factory/board.md under the root)
//   --worktrees <folder>    where job worktrees live (default: .claude/worktrees under the root)
//   --databases "<command>" a command of yours that only reads and prints one job database per line
//   --skip <prefix>         leave out branches that start with this (may be repeated)
//   --days <n>              what counts as recent (default: 3)
//   --all                   list everything
//
// It only prints. It stops, deletes, writes and restarts nothing: git runs without optional locks,
// and the only other programs it runs are lsof and your database command. Nothing it lists is
// approved or safe to remove.

import { execFile } from 'node:child_process'
import { existsSync, readFileSync, readdirSync, realpathSync, statSync } from 'node:fs'
import { basename, join, resolve, sep } from 'node:path'
import { argv } from 'node:process'

const options = { main: 'main', days: '3', skip: [], all: false }
for (let i = 2; i < argv.length; i += 1) {
  const name = argv[i].replace(/^--/, '')
  if (name === 'all') options.all = true
  else if (name === 'skip') options.skip.push(argv[++i])
  else if (['root', 'main', 'board', 'worktrees', 'databases', 'days'].includes(name)) options[name] = argv[++i]
  else throw new Error(`unknown option ${argv[i]}`)
}

const real = (path) => {
  try {
    return realpathSync(path)
  } catch {
    return path
  }
}
const root = real(resolve(options.root ?? '.'))
const boardFile = resolve(root, options.board ?? 'docs/factory/board.md')
const worktreeFolder = resolve(root, options.worktrees ?? '.claude/worktrees')
const days = Number(options.days)
const all = options.all
const mainRef = `refs/heads/${options.main}`
const width = 120
const atOnce = 4

const run = (command, args, settings = {}) =>
  new Promise((done) => {
    execFile(command, args, { maxBuffer: 64 * 1024 * 1024, timeout: 60_000, ...settings }, (error, stdout, stderr) =>
      done({ ok: !error, code: error?.code ?? 0, out: stdout ?? '', err: stderr ?? '' }),
    )
  })
const gitRun = (args, dir = root) => run('git', ['--no-optional-locks', '-C', dir, ...args])
const git = async (args, dir) => (await gitRun(args, dir)).out
const lines = (text) => text.split('\n').filter(Boolean)

async function pool(items, work) {
  const results = new Array(items.length)
  let next = 0
  await Promise.all(
    Array.from({ length: atOnce }, async () => {
      while (next < items.length) {
        const i = next++
        results[i] = await work(items[i])
      }
    }),
  )
  return results
}

// ---------------------------------------------------------------- the board

const wordsOf = (text) => (text.match(/[^\s`|,;()[\]"']+/g) ?? []).map((word) => word.replace(/[.:]+$/, ''))
const portsIn = (text) => [...text.matchAll(/(?<![\d:]):(\d{4,5})(?!\d)/g)].map((match) => Number(match[1]))
const shaPattern = /\b(?=[0-9a-f]*\d)[0-9a-f]{7,40}\b/g

function readBoard() {
  if (!existsSync(boardFile)) return null
  const text = readFileSync(boardFile, 'utf8')
  const work = []
  const previews = []
  let section = ''
  for (const line of text.split('\n')) {
    if (line.startsWith('## ')) section = line.slice(3).toLowerCase()
    if (!line.startsWith('|') || /^\|[\s:-]*\|/.test(line)) continue
    const cells = line.split('|').slice(1, -1).map((cell) => cell.trim())
    if (section.startsWith('work') && cells[0] !== 'ID') {
      work.push({ id: cells[0], item: cells[1] ?? '', state: cells[2] ?? '' })
    }
    if (section.startsWith('previews') && cells[0] !== 'Address') {
      previews.push({ address: cells[0], serves: cells[1] ?? '' })
    }
  }
  return {
    work,
    previews,
    ports: [...new Set(portsIn(text))].sort((a, b) => a - b),
    words: new Set(wordsOf(text)),
    shas: text.match(shaPattern) ?? [],
  }
}

// ---------------------------------------------------------------- git

async function unmergedBranches() {
  const refs = lines(
    await git([
      'for-each-ref',
      'refs/heads',
      `--no-merged=${mainRef}`,
      '--format=%(refname:lstrip=2)%09%(committerdate:unix)%09%(objectname)',
    ]),
  )
    .map((line) => line.split('\t'))
    .map(([name, date, sha]) => ({ name, date: Number(date), sha }))
    .filter((branch) => !options.skip.some((prefix) => branch.name.startsWith(prefix)))

  // A commit rebased with conflicts changes its patch id, but keeps its author date and subject.
  const onMain = new Set(lines(await git(['log', '--format=%at%x09%s', mainRef])))

  const checked = await pool(refs, async (branch) => {
    const ref = `refs/heads/${branch.name}`
    const plus = lines(await git(['cherry', mainRef, ref]))
      .filter((line) => line.startsWith('+ '))
      .map((line) => line.slice(2))
    if (plus.length === 0) return null
    const keys = lines(await git(['show', '-s', '--format=%at%x09%s', ...plus]))
    if (keys.every((key) => onMain.has(key))) return null
    // Squashed work: every file the branch touched reads the same on the main branch.
    const files = lines(await git(['diff', '--name-only', '--no-renames', `${mainRef}...${ref}`]))
    if (files.length === 0) return null
    if (files.length <= 400 && (await gitRun(['diff', '--quiet', mainRef, ref, '--', ...files])).ok) return null
    return { ...branch, commits: plus.length }
  })
  return checked.filter(Boolean).sort((a, b) => b.date - a.date)
}

async function worktrees(since) {
  const entries = (await git(['worktree', 'list', '--porcelain']))
    .split('\n\n')
    .filter((block) => block.startsWith('worktree '))
    .map((block) => {
      const field = (key) => block.match(new RegExp(`^${key} (.+)$`, 'm'))?.[1]
      return {
        path: real(field('worktree')),
        head: field('HEAD') ?? '',
        branch: field('branch')?.replace('refs/heads/', '') ?? null,
      }
    })
  return pool(entries, async (tree) => {
    const isMain = tree.path === root
    const name = isMain ? 'main folder' : basename(tree.path)
    if (!existsSync(tree.path)) return { ...tree, name, isMain, gone: true, dirty: 0, date: 0 }
    const committed = Number((await git(['show', '-s', '--format=%ct', tree.head])).trim()) || 0
    const date = Math.max(committed, Math.floor(statSync(tree.path).birthtimeMs / 1000))
    // `git status` is the slow part: older worktrees are only looked into with --all.
    const look = all || date >= since
    const dirty = look ? lines(await git(['status', '--porcelain'], tree.path)).length : 0
    return { ...tree, name, isMain, gone: false, dirty, date }
  })
}

// ---------------------------------------------------------------- ports and databases

async function listeners(trees) {
  const listed = await run('lsof', ['-nP', '-iTCP', '-sTCP:LISTEN', '-Fpcn'])
  // lsof also exits with 1 when nothing listens; only a missing program is an error.
  if (listed.code === 'ENOENT') return { error: 'lsof is not installed', ports: new Map() }
  const ports = new Map()
  let pid = 0
  for (const line of lines(listed.out)) {
    if (line[0] === 'p') pid = Number(line.slice(1))
    if (line[0] === 'n') {
      const port = Number(line.slice(line.lastIndexOf(':') + 1))
      if (port && !ports.has(port)) ports.set(port, { port, pid })
    }
  }
  const pids = [...new Set([...ports.values()].map((listener) => listener.pid))]
  const folders = new Map()
  if (pids.length) {
    const cwds = await run('lsof', ['-a', '-p', pids.join(','), '-d', 'cwd', '-Fpn'])
    let owner = 0
    for (const line of lines(cwds.out)) {
      if (line[0] === 'p') owner = Number(line.slice(1))
      if (line[0] === 'n') folders.set(owner, line.slice(1))
    }
  }
  const deepestFirst = [...trees].sort((a, b) => b.path.length - a.path.length)
  for (const listener of ports.values()) {
    const cwd = folders.get(listener.pid)
    listener.tree = cwd ? (deepestFirst.find((t) => cwd === t.path || cwd.startsWith(t.path + sep)) ?? null) : null
  }
  return { ports }
}

async function databases() {
  if (!options.databases) return null
  const result = await run(options.databases, [], { shell: true, cwd: root, timeout: 20_000 })
  return result.ok
    ? { names: lines(result.out).map((name) => name.trim()).filter(Boolean) }
    : { error: lines(result.err)[0] ?? 'the command failed' }
}

// ---------------------------------------------------------------- report

const out = []
const print = (line = '') => out.push(line)

// One labelled list, wrapped; without --all it is cut after `max` lines.
function list(label, items, max) {
  if (items.length === 0) return
  const rows = []
  let row = `  ${label} (${items.length}):`
  let inRow = 0
  let shown = 0
  for (const item of items) {
    if (inRow > 0 && row.length + item.length + 2 > width) {
      rows.push({ text: row, shown })
      row = '   '
      inRow = 0
    }
    row += `${inRow ? ',' : ''} ${item}`
    inRow += 1
    shown += 1
  }
  rows.push({ text: row, shown })
  const kept = all ? rows : rows.slice(0, max)
  for (const r of kept) print(r.text)
  const left = items.length - kept.at(-1).shown
  if (left > 0) out[out.length - 1] += ` … +${left} more (--all)`
}

if (!(await gitRun(['rev-parse', '--verify', '--quiet', mainRef])).ok) {
  console.log(`board-check: no branch "${options.main}" in ${root}; name it with --main`)
  process.exit(1)
}

const since = Date.now() / 1000 - days * 86400
const board = readBoard()
const dbs = await databases()
const trees = await worktrees(since)
const [branches, listening] = await Promise.all([unmergedBranches(), listeners(trees)])
const { ports } = listening

const onBoard = (word) => Boolean(word) && Boolean(board?.words.has(word))
const shaOnBoard = (head) => Boolean(board?.shas.some((sha) => head.startsWith(sha)))
const treeOnBoard = (tree) => onBoard(tree.branch) || onBoard(tree.name) || shaOnBoard(tree.head)

// A branch already inside a branch the board names (a release, a feature) is carried by it.
const carried = new Set()
for (const branch of branches.filter((b) => onBoard(b.name))) {
  const inside = await git([
    'for-each-ref',
    'refs/heads',
    `--merged=refs/heads/${branch.name}`,
    `--no-merged=${mainRef}`,
    '--format=%(refname:lstrip=2)',
  ])
  for (const name of lines(inside)) if (name !== branch.name) carried.add(name)
}

const recent = branches.filter((b) => b.date >= since)
const older = branches.filter((b) => b.date < since)
const unlisted = recent.filter((b) => !onBoard(b.name) && !shaOnBoard(b.sha) && !carried.has(b.name))
const inside = recent.filter((b) => !onBoard(b.name) && carried.has(b.name))

const others = trees.filter((t) => !t.isMain)
const newTrees = others.filter((t) => !t.gone && t.date >= since && !treeOnBoard(t))
const unmerged = new Set(branches.map((b) => b.name))
const named = new Set([...unlisted, ...inside].map((b) => b.name))
const dirtyTrees = newTrees.filter((t) => t.dirty > 0)
const spentTrees = []
const ownWork = []
for (const tree of newTrees.filter((t) => t.dirty === 0 && !named.has(t.branch))) {
  const merged = tree.branch
    ? !unmerged.has(tree.branch)
    : (await gitRun(['merge-base', '--is-ancestor', tree.head, mainRef])).ok
  if (merged) spentTrees.push(tree)
  else ownWork.push(tree)
}

const served = [...ports.values()].filter((l) => l.tree && !l.tree.isMain).sort((a, b) => a.port - b.port)
const offBoard = served.filter((l) => !board?.ports.includes(l.port))
// Ports the system hands out at random (49152 up) belong to a test run and go with it.
const unlistedPorts = offBoard.filter((l) => l.port < 49152)
const passing = offBoard.length - unlistedPorts.length

const where = (t) => `${t.name} [${t.branch ?? 'detached'}] at ${t.head.slice(0, 9)}`

const mismatches = []
if (board) {
  if (!listening.error) {
    for (const port of board.ports) {
      if (!ports.has(port)) mismatches.push(`:${port} is on the board and nothing listens there`)
    }
  }
  const known = new Set([...branches.map((b) => b.name), ...trees.map((t) => t.branch).filter(Boolean)])
  const branchesIn = (text) => wordsOf(text).filter((word) => known.has(word))
  for (const row of board.previews) {
    const sha = row.serves.match(shaPattern)?.[0]
    const expected = new Set(branchesIn(row.serves))
    for (const work of board.work) {
      if (wordsOf(row.serves).includes(work.id)) for (const b of branchesIn(work.item)) expected.add(b)
    }
    if (!sha && expected.size === 0) continue
    for (const port of portsIn(row.address)) {
      const tree = ports.get(port)?.tree
      if (!tree) continue
      if (sha ? tree.head.startsWith(sha) : expected.has(tree.branch)) continue
      mismatches.push(`:${port} is served from ${where(tree)}; its row says "${row.serves}"`)
    }
  }
  for (const row of board.work.filter((w) => /^READY\b/.test(w.state))) {
    mismatches.push(`${row.id} is READY: start it, or say what it waits for`)
  }
}

print(`board-check: ${board ? boardFile : `NO BOARD at ${boardFile}`}`)
print()
print(`Not on the board (last ${days} days):`)
list('branches with work not on the main branch', unlisted.map((b) => `${b.name} +${b.commits}`), 9)
list('ports served from a worktree', unlistedPorts.map((l) => `:${l.port} ${l.tree.name} (pid ${l.pid})`), 4)
if (passing) print(`  (+${passing} short-lived port(s) of test runs)`)
list('worktrees with uncommitted changes', dirtyTrees.map((t) => `${t.name} (${t.dirty})`), 3)
list('other worktrees with work not on the main branch', ownWork.map((t) => t.name), 2)
list('clean worktrees already merged', spentTrees.map((t) => t.name), 1)
if (![unlisted, unlistedPorts, dirtyTrees, ownWork, spentTrees].some((l) => l.length)) print('  nothing')
print()
print('Board vs reality:')
for (const m of all ? mismatches : mismatches.slice(0, 8)) print(`  ${m}`)
if (!all && mismatches.length > 8) print(`  … +${mismatches.length - 8} more (--all)`)
if (!mismatches.length) print('  no difference found')
if (listening.error) print(`  ports not checked (${listening.error})`)
print()

if (inside.length) print(`Inside a branch the board names: ${inside.length} recent branches`)
if (all) list('them', inside.map((b) => b.name), 0)
print(`Older branches with work not on the main branch: ${older.length}`)
if (all) list('them', older.map((b) => `${b.name} +${b.commits}`), 0)
const oldTrees = others.filter((t) => !t.gone && t.date < since)
const gone = others.filter((t) => t.gone)
print(
  `Worktrees: ${others.length}; older than ${days} days: ${oldTrees.length}` +
    `${all ? '' : ' (changes not looked at without --all)'}; folder missing: ${gone.length}`,
)
if (all) {
  list('older', oldTrees.map((t) => `${t.name}${t.dirty ? ` (dirty ${t.dirty})` : ''}`), 0)
  list('missing', gone.map((t) => t.name), 0)
  list('served from a worktree', served.map((l) => `:${l.port} ${l.tree.name}`), 0)
}
if (existsSync(worktreeFolder)) {
  const registered = new Set(trees.map((t) => t.path))
  const leftovers = readdirSync(worktreeFolder, { withFileTypes: true })
    .filter((entry) => entry.isDirectory() && !registered.has(real(join(worktreeFolder, entry.name))))
    .map((entry) => entry.name)
  if (leftovers.length) print(`Folders in the worktree folder that git doesn't know: ${leftovers.length}`)
  if (all) list('them', leftovers, 0)
}
if (dbs?.error) print(`Job databases: not checked (${dbs.error})`)
else if (dbs) {
  print(`Job databases: ${dbs.names.length}`)
  if (all) list('them', dbs.names, 0)
}
print('Listed is not approved and not safe to remove: put it on the board or ask.')

console.log(out.join('\n'))
