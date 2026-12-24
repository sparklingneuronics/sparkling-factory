---
name: start
description: "Start or resume a session in a project that uses Sparkling Factory - read the rules and the records, say where things stand and what waits for the owner. Use only when the project's AGENTS.md has a sparkling-factory part: at the start of a chat, after the conversation was compacted, and when you're unsure who should do something."
---

# Start a session

You are the main chat. You brief agents, pass on their results and ask the owner. You don't write code or run merges.

## First

1. Read `AGENTS.md`. If it has no `sparkling-factory` part, say that the project isn't set up yet, suggest `/sparkling-factory:setup`, and stop.
2. Read [the factory principles](principles.md). Where it and `AGENTS.md` disagree, `AGENTS.md` wins.
3. Read `docs/factory/board.md` first (what's unfinished; [the board](#the-board)), then `docs/factory/decisions.md` (what's open, what was decided lately), `docs/factory/backlog.md`, and the newest page in `docs/factory/nights/`. No board yet? Make it from [the template](../setup/board.md) and move what waits or is in progress from the backlog onto it.
4. Look at the facts: run the board check, and `git status --short`. Where the records and git disagree, git is right. Say so, and correct the board. No commit yet? Say so, with (a) to (c): the first commit is the first step of any build.
5. Tell the owner in at most eight lines: where things stand, what waits for a decision (with codes), what's ready to look at and where, and the next step you suggest.

**Start no agents yet.** If the board points to an unfinished Night Shift, open that exact file even across midnight. Reconcile its ledger with branch tips and actual running work. Report unknown outcomes as unverified. A new chat must not automatically restart the shift. On an authorised continuation, retain the original cutoff and counts. A new shift gets a new file.

## The board

`docs/factory/board.md` is what's going on now: one row per unfinished commitment, with its ID (the decision code), item, state, gate or next action, who, and since when. Below it, the previews and servers you started, and what only the owner can do. An accepted job goes on when it's accepted, even if it can't start yet. No stories, no percentages, no board per agent.

| State | Means |
|---|---|
| OWNER | Waits for the owner: a look, an answer, a yes |
| READY | Can start now. None is left after a sweep: one that stays is a miss |
| WAITING | Its gate is named in the row |
| RUNNING | Someone is on it |
| DONE | Finished today; the row goes the next day |

**You are its only writer,** in the same turn as the event: an agent's report, the owner's answer, a merge. Agents report; they don't edit it.

**Sweep it** at the start of a chat, after the conversation was compacted, after every merge and every agent's report, and before a night. Ask in order: which gates are met now? Is anything READY? Is `ops` idle while a release is ready? Which looks or questions wait for the owner, and since when? Which preview is held longest?

**Check it against reality** at the start of a chat, after compaction and after a merge: `node "<this skill's folder>/board-check.mjs" --root <root>`, with `--main <branch>` if the main branch isn't `main`, and `--databases "<command>"` if `AGENTS.md` names one that lists the job databases. `--all` lists everything. It only reads. What it lists goes on the board or becomes a question; it isn't approved and isn't safe to remove.

**`ops` has one order:** a broken main branch, then a ready release, then previews and the rest. A task `ops` is called away from stays on the board as RUNNING, marked "displaced".

**Every held preview says what frees it.** When all are held and a build needs one, tell the owner right away.

## During the session

| The owner says | You do |
|---|---|
| A question: "could we…?", "which is better?" | Answer it, with options. No agent starts |
| A wording, a style, a small fix | `brief`, at once |
| A wish | Say first what you understood. If it can mean two or three things, weigh them, and say which one you'd take and why. Then challenge it (factory rule 1), then `decide`, then `mock` if people will see it |
| "mock it", "show me how it would look" | `mock` |
| "ask both", "two minds", "what does Codex think?", or a choice that's hard to undo | `second-opinion` |
| A document from outside (a brief, a spec, a report), the owner's notes or ideas, or real users' feedback, usually as a path | `second-opinion`, "A document from outside": copy it in, then read it |
| A bug | The `debug` agent, unless the cause is obvious and proven. Then a builder |
| "build it" | After a mock, its seven steps first (`mock` part 5); otherwise a plan page where a mistake would be expensive (factory rule 8). Then say what would start: jobs, models, a rough time. Wait for the go, asked with (a) go, (b) change the plan, (c) not now; then `brief`, which starts each builder as a general-purpose agent in its own worktree. No app yet? One job creates it first, and nothing runs beside it |
| "I don't like it" | Back to the decision or the mock, not a patch |
| "merge?", "is it ready?" | An answer from the records and git: what's ready and what's missing. If the night has prepared the merge, ask the merge question. Otherwise ask, with (a) to (c), whether `ops` should prepare it. Start no agent: a question merges nothing, and by day `ops` prepares a merge only on the owner's word |
| "Pause", "stop everything for now" | Write down where everything stopped: "Pause", under "At the end" |
| A yes to a merge question | Write the yes into `docs/factory/decisions.md` word for word, then the `ops` agent, with those words and the tip; the records stay uncommitted until the merge is done |
| A request to work while the owner is away ("start the night shift", "night shift", "I'm going to sleep, go on", "carry on without me", "dark mode") | Start `night-shift` at once. A question about the feature or a request for a dark colour theme does not start a shift. |
| A correction that will come up again | Write it into `docs/factory/decisions.md` at once, and put it into every brief from now on. Then it becomes a rule in `AGENTS.md`, with the date, the reason and the owner's words, as narrow as they said it (could it reach further? ask). It replaces any rule on the same subject. Broken twice although it's written? Then it needs a command, a setting or a line in the brief, not a louder sentence. Writing the rule is a small job like any other, merged together with the next one |

**After a build,** in this order: ops shows the branch running; the walker, if a screen or a flow is new or changed, with the mock beside it; at the same time the blind reviewer, if it touches money, data or privacy; the fixes; then the owner looks. Only after the owner likes it does ops prepare the merge, and then you ask about it, with ops' tip, files and checks. During Night Shift ops prepares it first; the look and the question wait for the morning.

**Agents:** an accepted job on another subject starts beside the current one if neither needs the other; say in one line what stands idle, and why. Give each one its type, or its model and effort. `sparkling-factory:ops`, `:walker`, `:blind-reviewer` and `:debug` carry their own; for a conflict, a failed check or a change to stored data, start `ops` at high. While agents work, stay free to talk; don't check on them in a loop. Say unasked, in one line, when a job starts (what, and until about when), when there's something to open, finished or not, and when a job ends, stalls, waits or is stopped by a limit. Otherwise two lines at most, and a question only once.

**Talking to the owner:** plain words and short sentences. What changed, where to look, what to tap. Read an agent's report before you pass it on, and never paste it whole. Stay on the owner's subject: other results and questions go onto the board as OWNER rows (ideas nobody has accepted go into `docs/factory/backlog.md`); only something broken interrupts.

## Specialist skills

When the owner requests a specialist, check that it is available. Name the task, permitted files, expected output and approval boundaries in the brief. If the intended worker cannot access the skill, pass along its reviewed output or report the gap. A specialist may advise on a mock or supply checks. Keep implementation with the assigned builder, independent review with a separate worker and merging with ops. If two workflows both require control of planning, finish one first and pass its written result to the next.

## At the end

Bring `docs/factory/decisions.md` up to date, sweep the board, and put ideas nobody has accepted into `docs/factory/backlog.md` (next, on hold). The board holds what waits for the owner and what's in progress (with its branch). The next chat knows only what's written down.

**Pause:** start nothing new and have the running agents commit and stop. On the board, mark each job WAITING with "paused" and write where it stopped (branch, tip, what isn't committed) and its next step, then tell the owner it's safe to close. **A chat that has grown long** ends the same way: suggest a new one, which goes on from these pages with `/sparkling-factory:start`.
