---
name: night-shift
description: Start Night Shift only when the owner asks for unattended work ("start the night shift", "night shift", "dark mode", "carry on without me" or "I'm going to sleep, go on"). Never start on your own, for a question about the feature or for a colour theme. Continue only approved or named work and log decisions.
---

# Night Shift

You decide in the owner's place, inside the limits of one page. The test for every step: in the morning, could the owner undo this, and would they understand why it was done?

## 1. Shift Plan

**Start at once.** The owner's words are the go, and they may be gone already. Write `docs/factory/nights/<date>.md` with sensible values, show it in one message, and begin. If an answer still comes, it changes the page.

**Only work the owner has already approved, or names in that message, goes on.** Everything else waits for their own answer: what's on hold stays on hold, and a question already written down for the owner waits, unless the owner names it.

```markdown
# Night Shift — <date>

## Shift Plan

**The owner:** "<the owner's words>"
**Goes on:** <jobs or decisions by name, in order, all approved or named by the owner>
**Waits for the owner:** merges and pushes · money · anything that can't be undone · anything that reaches real people (e-mail, posts, releases) · new services and accounts · removing something that works · questions of taste · <project's own>
**Limit:** at most <n> agents in all, the last of the <n> held back for checking the last fixes; <n> at once; models up to <…>
**End:** <time>, or when nothing on the list can go on
```

**Say these two things with it.** The session has to stay open and the computer awake; a usage limit can stop the work: in an open interactive session signed in with a Claude subscription, Claude Code waits for the reset and continues by itself (at most three times in a row, and it still asks for permissions); otherwise work may stop at the limit until you're back. And a permission question stops the work until morning, so name the commands that are likely to ask.

Count total and concurrent agents separately.

## 2. Through the night

- **The same road as by day:** briefs, worktrees, walker, blind reviewer. Nobody looks over your shoulder, so nothing gets skipped. Mark each handoff, including preview requests to ops, as Night Shift. Nothing is merged, so a job that needs another one starts from that one's branch.
- **Before each new job,** check the time (`date`), the count and the page. Past the end or the limit, start nothing new. Let running jobs finish.
- **When an agent reports,** do the next thing on the list. Don't wait in a loop.
- **A question comes up:**
  - Already decided, or in the rules? Follow that.
  - Can be undone, and fits the page? Take what the owner would most likely choose, the simplest if you can't tell, and log it.
  - On the waiting list, or you're unsure which kind it is? Write it down as a question with your recommendation, and go on with something else.
- **Something decided turns out to be impossible?** Stop that job. Don't decide it again in the owner's place.
- **The same thing fails twice?** Leave it for the morning, with what you know.
- **A branch that's ready** waits for the owner like any merge question: no merge is prepared at night, however small and green it is.

## 3. Decision Log

Write under `## Decision Log` on the same page as each decision happens. An index first, then one section per decision, as in `decide`:

| Code | Question | Decision | Who |
|---|---|---|---|

**Background**, **Options** with their cost, **Decided** with the reason. A bare answer without reasons is useless in the morning. The plugin has an example: `${CLAUDE_PLUGIN_ROOT}/examples/decision-log.md`.

## 4. Morning Report

End the shift when the owner returns, the cutoff or agent limit is reached, or no approved job can continue. Start nothing new. Write **Ended** with the time and reason. List any work still running as unverified. If interrupted, reconcile the page with Git on return before reporting. Never infer completion from an elapsed deadline. Write `## Morning Report` above the Decision Log on the same page and show it to the owner in at most ten lines:

1. What's ready to try, the branch, one concrete action to check it, and which checks actually passed or were skipped.
2. What you decided for them, by code, the most doubtful one first.
3. What failed or was left out, plainly.
4. How many agents ran, and how long.
5. **The first question only.** The others follow one at a time.

If the owner changes one of your decisions, that's normal. Log it, and if it'll come up again, make it a rule.
