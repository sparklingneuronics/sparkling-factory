export const meta = {
  name: 'flow-scoring',
  description:
    'Score flow specs with role-play raters to the rubric (fixed persona pairs and scenarios), then write one comparison note',
  whenToUse:
    'Scoring a flow spec before a mock is built, or comparing several versions in one run. Args {specs:[{tag,path}], rubric, scenarios, note, context, groups?, targets?, baseline?, model?, effort?}. Expensive (one rater per group of persona pairs per version): say what would start and wait for the owner’s go.',
  phases: [
    { title: 'Load', detail: 'the scenarios file: persona pairs and their scenarios' },
    {
      title: 'Score',
      detail: 'raters per group of pairs and version: the measures first, the ratings from the rubric',
    },
    { title: 'Note', detail: 'one comparison note for the owner' },
  ],
}

// Usage (Claude Code's Workflow tool). Every version is scored in ONE run, by the same raters:
//   Workflow({ scriptPath: '<this file>', args: {
//     specs: [                         // the words each version was built from (not the mock's look)
//       { tag: 'rev2', path: 'docs/factory/mocks/booking/spec-rev2.md' },
//       { tag: 'rev3', path: 'docs/factory/mocks/booking/spec-rev3.md' },
//     ],                               // (one spec: spec: '<path>', tag: '<name>')
//     rubric: 'docs/factory/mocks/rubric.md',
//     scenarios: 'docs/factory/mocks/booking/scenarios.json',
//       // { evaluators: [{ key, first, second, scenarios: [{ id, title, setup, category }] }] },
//       // category: core | everyday | edge; ids are unique
//     note: 'docs/factory/mocks/booking/notes/scoring.md',   // the ONE file this writes
//     context: 'A restaurant app where guests ask for a table and the host answers. …',
//       // what the product is, who the people are, what matters (money, personal data, …)
//     // optional:
//     targets: { core: 4.5, everyday: 4.0, edge: 3.5 },   // headline targets, reported met or not
//     baseline: '…',                   // earlier numbers or a note's path, for the note to compare with
//     groups: [{ name: 'regulars', keys: ['booking-regulars'] }],
//                                      // persona pairs per rater (default: two pairs each)
//     model: 'opus', effort: 'xhigh',  // the raters (these are the defaults)
//   } })
// Paths are as the agents see them: absolute, or relative to the project. Raters only read: the
// spec, the rubric and this prompt. The only file written is `note`. Headline = the mean of simple,
// easy and flexible (1 to 5, higher is better); complex runs the other way.

const fail = (message) => {
  throw new Error(`flow-scoring: ${message}`)
}
if (!args || typeof args !== 'object') fail('needs args { specs, rubric, scenarios, note, context }')
const specs = Array.isArray(args.specs)
  ? args.specs
  : typeof args.spec === 'string'
    ? [{ tag: args.tag || 'spec', path: args.spec }]
    : []
if (!specs.length || !specs.every((s) => s && typeof s.tag === 'string' && typeof s.path === 'string'))
  fail('specs must be [{ tag, path }]')
for (const key of ['rubric', 'scenarios', 'note', 'context']) {
  if (typeof args[key] !== 'string' || !args[key]) fail(`${key} must be a non-empty string`)
}
const rubric = args.rubric
const scenariosFile = args.scenarios
const noteFile = args.note
const context = args.context
const targets = args.targets && typeof args.targets === 'object' ? args.targets : null
const rater = { model: args.model || 'opus', effort: args.effort || 'xhigh' }
const json = (x) => JSON.stringify(x)
const readOnly = 'Read-only: change nothing anywhere; the files you are told to read are all you need.'

const STR = { type: 'string' }
const NUM = { type: 'number' }
const obj = (properties, required = Object.keys(properties)) => ({
  type: 'object',
  properties,
  required,
})
const list = (items) => ({ type: 'array', items })

const PLAN = obj({
  evaluators: list(
    obj(
      {
        key: STR,
        first: STR,
        second: STR,
        scenarios: list(
          obj({
            id: STR,
            title: STR,
            setup: STR,
            category: { type: 'string', enum: ['core', 'everyday', 'edge'] },
          }),
        ),
      },
      ['key', 'first', 'scenarios'],
    ),
  ),
})
const RATED = obj({
  scenarios: list(
    obj({
      id: STR,
      measures: obj({
        minTaps: NUM,
        taps: NUM,
        allowance: NUM,
        extraHandoffs: NUM,
        extraDecisions: NUM,
        hesitations: list(STR),
        readLoad: STR,
        deadEnds: list(STR),
        wrongStateRisks: list(STR),
        extraConcepts: list(STR),
        restarts: NUM,
      }),
      ratings: obj({ simple: NUM, easy: NUM, flexible: NUM, complex: NUM }),
      notes: STR,
    }),
  ),
})

phase('Load')
const plan = await agent(
  `Read the JSON file ${scenariosFile}. Return its "evaluators" exactly as written: every persona pair with its key, first, second (if any) and every scenario (id, title, setup, category). Change, shorten and drop nothing. ${readOnly}`,
  { label: 'scenarios', phase: 'Load', schema: PLAN, model: 'sonnet', effort: 'medium' },
)
const pairs = (plan && plan.evaluators) || []
if (!pairs.length) fail(`no persona pairs in ${scenariosFile}`)
const info = Object.fromEntries(
  pairs.flatMap((p) => p.scenarios.map((s) => [s.id, { category: s.category, title: s.title }])),
)
const expected = Object.keys(info)
log(`${expected.length} scenarios in ${pairs.length} persona pairs; ${specs.length} version(s)`)

const byKey = Object.fromEntries(pairs.map((p) => [p.key, p]))
const chunk = (xs, n) => xs.flatMap((_, i) => (i % n === 0 ? [xs.slice(i, i + n)] : []))
const groups = (
  Array.isArray(args.groups)
    ? args.groups.map((g) => ({
        name: g.name,
        members: g.keys.map((k) => byKey[k]).filter(Boolean),
      }))
    : chunk(pairs, 2).map((members) => ({ name: members.map((m) => m.key).join(' + '), members }))
).filter((g) => g.members.length)
const grouped = new Set(groups.flatMap((g) => g.members.map((m) => m.key)))
const unrated = pairs.filter((p) => !grouped.has(p.key)).map((p) => p.key)
if (unrated.length) log(`not rated (in no group): ${unrated.join(', ')}`)

const scorePrompt = (spec, members) => `${context}

Score the flow specified in ${spec.path}. READ IT FULLY FIRST and judge it fresh (read no other version of it). Use the rubric in ${rubric} EXACTLY: record the measures per scenario, then derive each rating from them by the rubric's table; never round up by feel. Role-play, in character, the people of each pair below through their scenarios, reading the exact words of the spec; stay in each person's skin (age, comfort with apps, worries about money, personal data and being stuck). Where the spec is silent, count what each person would naturally try. People may simply write to each other instead of using a control: score the path each would naturally take.
${readOnly}

${members
  .map(
    (p) =>
      `PAIR ${p.key}. FIRST: ${p.first}${p.second ? `\nSECOND: ${p.second}` : ''}\n${p.scenarios.map((s) => `- ${s.id} [${s.category}] ${s.title}: ${s.setup}`).join('\n')}`,
  )
  .join('\n\n')}

Per scenario keep it short: the measures (hesitations and risks as quoted words, one entry each), the four ratings and a one-line note.`

phase('Score')
const jobs = specs.flatMap((spec) => groups.map((g) => ({ spec, g })))
const done = await parallel(
  jobs.map(({ spec, g }) => async () => ({
    tag: spec.tag,
    result: await agent(scorePrompt(spec, g.members), {
      label: `score ${spec.tag} · ${g.name}`,
      phase: 'Score',
      schema: RATED,
      ...rater,
    }),
  })),
)

const mean = (xs) => Math.round((xs.reduce((a, b) => a + b, 0) / Math.max(1, xs.length)) * 100) / 100
const headlineOf = (s) => mean([s.ratings.simple, s.ratings.easy, s.ratings.flexible])
const avg4 = (scs) => {
  const a = {
    simple: mean(scs.map((s) => s.ratings.simple)),
    easy: mean(scs.map((s) => s.ratings.easy)),
    flexible: mean(scs.map((s) => s.ratings.flexible)),
    complex: mean(scs.map((s) => s.ratings.complex)),
    n: scs.length,
  }
  return { ...a, headline: mean([a.simple, a.easy, a.flexible]) }
}
const sum = (scs, f) => scs.reduce((n, s) => n + f(s), 0)

const results = specs.map((spec) => {
  const seen = new Set()
  const scs = []
  for (const d of done.filter((x) => x && x.tag === spec.tag && x.result)) {
    for (const s of d.result.scenarios) {
      if (info[s.id] === undefined || seen.has(s.id)) continue // not in the set, or a repeat
      seen.add(s.id)
      scs.push(s)
    }
  }
  const of = (c) => avg4(scs.filter((s) => info[s.id].category === c))
  const split = { core: of('core'), everyday: of('everyday'), edge: of('edge'), all: avg4(scs) }
  const counts = {
    wrongStateRisks: sum(scs, (s) => s.measures.wrongStateRisks.length),
    scenariosWithRisk: scs.filter((s) => s.measures.wrongStateRisks.length).length,
    hesitations: sum(scs, (s) => s.measures.hesitations.length),
    deadEnds: sum(scs, (s) => s.measures.deadEnds.length),
    extraConcepts: sum(scs, (s) => s.measures.extraConcepts.length),
    excessTaps: sum(scs, (s) => Math.max(0, s.measures.taps - s.measures.minTaps - s.measures.allowance)),
  }
  // The five weakest scenarios: the owner's next decisions come from these.
  const weakest = [...scs]
    .sort((a, b) => headlineOf(a) - headlineOf(b))
    .slice(0, 5)
    .map((s) => ({
      id: s.id,
      title: info[s.id].title,
      headline: headlineOf(s),
      ratings: s.ratings,
      risks: s.measures.wrongStateRisks,
      deadEnds: s.measures.deadEnds,
      hesitations: s.measures.hesitations,
      note: s.notes,
    }))
  const missing = expected.filter((id) => !seen.has(id))
  const met = targets
    ? Object.fromEntries(
        ['core', 'everyday', 'edge']
          .filter((c) => typeof targets[c] === 'number')
          .map((c) => [c, split[c].headline >= targets[c]]),
      )
    : null
  log(
    `${spec.tag}: ${scs.length}/${expected.length} scenarios; core ${split.core.headline} · everyday ${split.everyday.headline} · edge ${split.edge.headline} · all ${split.all.headline}; risks ${counts.wrongStateRisks}` +
      (missing.length ? `; NOT SCORED: ${missing.join(' ')}` : ''),
  )
  return { tag: spec.tag, path: spec.path, split, counts, weakest, missing, met }
})

phase('Note')
const note = await agent(
  `${context}

${readOnly} The one exception: write ${noteFile} (create or overwrite that one file only), a short markdown note for the product owner that compares the versions scored on the same scenarios and rubric (${rubric}).
1. Verdict (3 or 4 sentences): which version is easiest and safest by the measures${targets ? `, and which targets are met (headline per set: ${json(targets)})` : ''}. Say in one sentence that the scores are AI-simulated role-play, not user evidence.
2. One table: a row per version; columns core, everyday, edge, all (headline, the mean of simple, easy and flexible), wrong-state risks (and the scenarios with one), hesitations, dead ends, extra concepts, excess taps. Below it, simple, easy, flexible and complex per set.${args.baseline ? ` Add the baseline rows from: ${args.baseline}` : ''}
3. What each version wins and loses (at most 3 bullets each), with the scenario ids.
4. The weakest scenarios of the recommended version: for each of the five, its id, why it scores low in a sentence, and the decision it asks of the owner, worded as a question with options. The owner decides these one at a time.
Version data (scenarios not scored are listed per version, so the table says so): ${json(results.map((r) => ({ tag: r.tag, spec: r.path, split: r.split, counts: r.counts, missing: r.missing, targetsMet: r.met })))}
Weakest scenarios per version: ${json(results.map((r) => ({ tag: r.tag, weakest: r.weakest })))}
Return a 6-line plain summary (the headlines per version, the recommended one) and the note's path.`,
  { label: 'note', phase: 'Note', ...rater },
)

return {
  note,
  results: results.map((r) => ({
    tag: r.tag,
    path: r.path,
    split: r.split,
    counts: r.counts,
    weakest: r.weakest.map((w) => ({ id: w.id, headline: w.headline })),
    missing: r.missing,
    met: r.met,
  })),
}
