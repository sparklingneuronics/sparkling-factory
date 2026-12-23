---
name: brief
description: Hand a job to an agent so that it can't go wrong quietly - the written brief, the model, the worktree, the report, the journal and the handover to a fresh agent. Use before starting any builder, for follow-up fixes, and when an agent has grown too full to go on.
---

# Brief a job

The agent knows only what the brief says. It hasn't read this chat.

**First, is there a go?** For anything bigger than a small fix the owner asked for, say what the app already has that does it, or part of it, and what would start (jobs, models, a rough time with the checks and fixes in it), and wait. AI run over many items: count them first, then name the model, the cost and a ceiling.

**Split the work** only where the parts don't need each other. Each file has one owner. If two jobs need the same file, they run one after the other. Heavy jobs on the owner's computer (the full set of tests, many browsers): look at the load first, and run up to two at once while there's room. Big local work, such as a video or an export, is asked first, with how many and how long.

**During Night Shift**, mark each handoff as Night Shift and include the approved scope and stopping limits. `ops` joins a feature's jobs and prepares merges as by day; if the owner keeps the branches separate, say so in its brief. The merge into the main branch and every push wait for the owner.

**A big feature of several jobs** has its own branch, `feature/<name>`, until the owner has approved the whole. `ops` makes it, the jobs start from it, and `ops` merges each one into it when it's checked, without a question to the owner. Each job's own branch stays until the feature is on the main branch. It reaches the main branch in one piece, with one merge question.

**A new approach for many things** (texts, pages, a style)? Brief one to four of them, show them, and only then the rest.

**No app yet?** (`AGENTS.md` says "nothing yet".) The first job creates it, alone. What it's built with is hard to change later, so ask the owner first, through `decide`. Then add to the brief: create the smallest app that starts, opens at the owner's address from `AGENTS.md` (not only on `localhost`), and shows the first thing from the goal, with one test; write the exact start, check and database commands into `AGENTS.md`, instead of "nothing yet"; put installed packages and build output into `.gitignore`. Both files belong to this job.

**Start it** with the Agent tool: the model and the effort for its difficulty (factory rule 11), both named every time, `isolation: "worktree"`, and this brief. Leave out what doesn't apply.

```text
# <code or short name>: <title>

Goal: <what people can do afterwards that they can't do now>
Read: <the decision codes, the plan page, the mock, the files to start from; for
  "like X", the files X is made of. Full paths for docs/factory/: what isn't committed
  yet is only in the main folder>
You own: <files and folders>. Anything else: stop and report.
Build: <steps, each with its behaviour and the exact words people will see>
Not in this job: <what stays as it is>
Must still work: <what the owner has approved around here>
Checks: the quick check from AGENTS.md, once, when you're done; the full set only if
  this brief says so. Open your screen once to see that it works: walking it is the
  walker's job. Send the output to a file outside the project and open it only for a
  failure you're fixing. A red test runs once more, alone; still red and not from your
  change? Say so, and `ops` compares it with the main branch. Report which checks ran and
  which didn't, counts and failing names, not logs.
Time: about <n> minutes. If it takes twice that, stop and report where you are.

How you work:
- You're in your own git worktree. Check with `git rev-parse --show-toplevel` that it
  isn't the main folder. Then run `git rebase <main branch, or the feature's branch>`,
  because a new worktree may start from an older state, and install what the project needs.
- Follow “A job’s settings” in AGENTS.md. If a profile is needed, use a test profile
  with external side effects disabled. Never read or copy private settings. If a required profile
  is missing, stop and report it. A job that needs a database makes its own with the
  command in AGENTS.md and drops it at the end. No such command? Stop and report.
- Look first for the part that already does it, or some of it, and extend that. Take the
  simplest design that works and can be extended. Add no filter, limit, step or
  extra nobody asked for: that, and what only a bigger scale needs, is a "later" line in
  your report, not code. "Like X" means X's own parts, never a look-alike:
  say which ones you reused.
- The server enforces every rule (limits, money, who may do what); the screen only mirrors it.
  A rule without a test that calls the server directly isn't done.
- No change to stored data and no new dependency that isn't named here.
- A screen: as soon as it opens, commit and tell the main chat how to open it (a message,
  if you have a tool for it, otherwise a line in the running log). Then go on building.
- Build first, test once at the end. Commit after each piece, so a cut-off leaves work behind,
  with the docs that describe it.
- Use the mock for look, order and behaviour: the chosen variant, and every path by its code.
  Its words and data are placeholders.
- If your change would remove or alter something that works today and isn't named
  here, stop and report before you commit.
- Change files with Edit and Write, an append too (no `tee`, `>>`, `sed -i`, heredoc into a
  file), keep commands short and plain, and follow `AGENTS.md` when one is refused. No merge, no push. Don't start or stop programs that aren't yours
  (use your own browser session, and close only that one), and don't print a password or
  a key.
- Keep one journal, `docs/factory/journal/<job>.md`, in your branch, in two parts.
  While you work it is a running log: at each milestone add a short line with
  the date and time, the branch, and the tip of your last commit, what you did, what is
  running or waiting (write "nothing" when nothing is running), what comes next, and what
  you decided.
  At the end add a short handover block: where things are, the exact commands, what
  was decided here, traps, what is open. Commit it with the work.
- Commit your work, rebase once more, then report.

Report, ten lines at most. First, where it differs from this brief or the mock. Then
status, branch and tip, checks, "Still works: …" and how you checked it, what you decided
yourself, what isn't real or wasn't checked, what needs a decision. Last line, See it:
<how to open it and what to tap>, or "nothing to see".
```

## When the report comes

**Before that, by day:** when a builder says that its screen opens, `ops` shows it, half-finished as it is, so that the owner can correct it early.

1. Read it against the goal, not against its tone. "Should work" means it wasn't checked. Before you call anything ready, tell the owner first where it differs from what they asked for or from the mock, then what was removed, what is only pretended, what wasn't checked and what was decided without them.
2. Have `ops` show the branch running. A new or changed screen or flow? The `walker` gets that address, the goal and the roles. Does it touch money, data or privacy? The `blind-reviewer`, with the branch, the spec and the risks. **Neither gets this report.** They can run at the same time. A small thing gets neither (factory rule 13): `ops` shows it and the owner looks.
3. Fixes go back to the same agent, with the findings word for word. A fix that adds something new is a question for the owner. If the job as a whole came back wrong, its fix goes one step up (factory rule 11), to a fresh agent, because a resumed one keeps its model and effort. After a review, a small fix goes to a fresh, cheaper agent that reads the journal and the diff, even if an Opus agent built the job; if it comes back wrong, one step up, never two. A fault that got past the checks is fixed with the test that would have caught it. The third fix in the same place isn't a fix: look at the whole area and bring one proposal.
4. Then the owner looks at it, at the same address. When they like it, `ops` prepares the merge (after a night it's prepared already). Only then comes the merge question, with ops' tip and files, a change to stored data if there is one, and one line that says which checks ran and which didn't, in this form: "Quick check: green. Full set: not run." If the project requires the full set, its own hook or CI enforces it. Several branches ready? `ops` joins them as one release, and one question names each, with its files:

> **MRG-4: merge "checkout on one page"?** Customers now fill in delivery and payment on one page, with the total on the button. Branch `one-page`, tip `3fa9c21`. 7 files, all in the checkout. Quick check: green. Full set: not run. Walked A1 to C2 of the mock, on a phone and a desktop. Blind review: nothing found. After the merge: nothing else to do.
>
> **(a) Merge (recommended).** The files are the ones expected and the quick check is green. It can't be undone without a new change.
>
> **(b) Not yet:** I look at it again first. Nothing changes until you've looked.
>
> **(c) Back to the builder,** with what's wrong.

A yes is written into `docs/factory/decisions.md` first, then goes to `ops` in the owner's exact words, together with the branch and the tip.

## A fresh agent takes over

Do this when an agent has become slow and expensive, repeats itself, or is gone. Routine agents (ops, checks, small fixes) are replaced early. An agent in the middle of an important feature is worth keeping longer.

Start a new agent **without** `isolation`, because the worktree is there already, with the rest of the brief and:

```text
You take over a job. Work only in <path of the worktree>, on branch <branch>.
Read the journal <path>, then `git diff <main branch, or the feature's branch>...HEAD`.
Your first line in the running log says that you took over, from which tip, and what you found open.
Done: <…>. Open: <…>. Decided, and not to be reopened: <codes>.
```
