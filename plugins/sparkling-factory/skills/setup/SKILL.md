---
name: setup
description: Set up Sparkling Factory in a project, once - looks at the project, asks up to four questions and adds AGENTS.md, CLAUDE.md and docs/factory/ without overwriting anything.
disable-model-invocation: true
---

# Set up a project

Do this yourself, in the main chat. It's the only time you write files in the main folder outside `docs/factory/`.

## 1. Look before you ask

Find out, without changing anything: the main branch; whether git has a commit and a remote; how the project is started and checked (`README`, `package.json`, `Makefile` and the like); what `AGENTS.md`, `CLAUDE.md` and `.gitignore` already say; whether `dispatch:codex` is in this session's skill list (look there, never in the user's folders).

**No git, or no commit yet?** Say plainly that a first commit is needed: agents build in git worktrees, and a worktree starts from a commit. Offer to make it (`git init` first, if there's no git). Show which files would go in, and leave out anything that looks like a password or a key. In an empty folder, the files from this setup are the first commit (part 4).

**No remote?** That's fine, say what it means: nothing is pushed, and worktrees start from the local main branch.

## 2. Ask four things

One at a time, each with your own guess, so that "yes" is a full answer. Skip what the files already say clearly, but show it at the end.

1. **What is it, and who uses it?** One sentence, with the roles ("customers, and the person who packs their orders").
2. **How is it started, and how is it checked?** The exact commands. A quick check (the tests of what changed, types, style) and the full set. "Nothing yet" is an answer: then write "nothing yet, the first build fills this in" on both lines of `AGENTS.md`, and leave no `<command>` behind. If there's a database, ask for the commands that give one job its own and drop it again, and one that only lists them, for the board check ("nothing yet": a job that needs one stops and asks); without a database, write "none".
3. **What's off limits, and where would a mistake really hurt?** Running servers, real data, folders; and the parts that touch money, people's data or privacy. Which timers, messages, payments or other actions could reach real people? Record the name of a safe test profile for jobs, or state that none is needed. Leave credentials to the owner. Never inspect or copy private configuration, even on repeat setup.
4. **Where do you look at results?** Phone, desktop or terminal, and the address that device can open (`localhost` is only this computer); and how an agent can use the app there (a browser tool, a test account).

## 3. Show the list, then write

List every file you'd add or change, and wait for a yes. Then:

| File | What to do |
|---|---|
| `AGENTS.md` | From [the project rules template](project-rules.md), filled in. If the project has one, add only the part between the two `sparkling-factory` marks, at the end. When setup runs again, replace only what is between the marks and leave "Our own rules" below them alone. Point out any rule that says the opposite, and ask which one wins |
| `CLAUDE.md` | If it doesn't exist: one line, `@AGENTS.md`. If it exists without that line, add the line. Claude Code reads `AGENTS.md` by itself only when there's no `CLAUDE.md` |
| `docs/factory/decisions.md` | From [the decisions template](decisions.md) |
| `docs/factory/board.md` | From [the board template](board.md) |
| `docs/factory/backlog.md` | Two empty headings: next, on hold (ideas nobody has accepted yet) |
| `.gitignore` | Add `.claude/worktrees/` if it's missing |
| `.claude/settings.json` | The guards, below |

### The guards

After the owner approves the exact changes, add the [proposed permission rules](guards.md) to the project's `.claude/settings.json`: Claude Code then asks the person before a `git merge` written the usual way or with `-C <root>`, and before every push, and refuses a forced push, a skipped hook (`--no-verify`), `git stash`, `git reset --hard`, `git clean`, `pkill` and `killall`. The plugin manifest has no field for permission rules, so setup copies them.

- **`<root>`** in the rules is the full path of the main folder: write that path in its place. Merges into a feature branch, in its own worktree, then go without a question, as `ops` says.
- **Keep what's there.** Read the file first. Add each rule to the matching list (`ask`, `deny`) only if it isn't in it already, and touch nothing else: not other keys, not other rules, not the order. If the file is missing, create it. Write it with the Write tool, nothing else. If it isn't valid JSON, stop and ask for a correction without displaying its contents. If Claude Code refuses the write (it does in print mode), say so and give the lines to paste; never write them another way.
- **Show the result** as the lines added, with the list in the plan before you write. Say afterwards, in one sentence, that these rules were added and to which file.
- **Running setup again** adds only what is missing, and never removes a rule the project added or changed. One exception: the merge lines an earlier setup wrote, in exactly this form, `"Bash(git -* merge)"` and `"Bash(git -* merge *)"`, are replaced by the `git -C <root> merge *` line. List what was replaced, and touch nothing else.
- **If the project wants a merge's push without a question,** it removes the `git push` lines in `ask`; the force-push lines stay.

**Never overwrite a file.** If one is in the way, show the difference and ask.

## 4. Commit and close

Offer to commit these files, because agents' worktrees start from commits. If it's the first commit and the owner says no, say that decisions and mocks work, but nothing can be built until it's there. Then say, in at most six lines: what was added; whether Codex is there (if not, see the optional pairing in the plugin’s README, and a second Claude agent stands in); which guards were actually added and which still need attention; and the next step, `/sparkling-factory:start`.
