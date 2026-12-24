---
name: night-shift
description: Start Night Shift only when the owner asks for unattended work ("start the night shift", "night shift", "dark mode", "carry on without me" or "I'm going to sleep, go on"). Never start on your own, for a question about the feature or for a colour theme. Continue only approved or named work and log decisions.
---

# Night Shift

You decide in the owner's place, inside the limits of one page. The test for every step: in the morning, could the owner undo this, and would they understand why it was done?

## 1. Shift Plan

**Start when explicitly asked to work unattended.** The owner's words are the go, and they may be gone already. Use the local start date for `docs/factory/nights/<date>.md`. For another shift on that date, use the next unused suffix (`-02.md`, `-03.md`, …). Never overwrite a prior shift. Keep the same path across midnight. Record it on the board with the start time and time zone. Show the plan in one message and begin. If an answer still comes, it changes the page.

**Filter the work before starting.** If the owner restricts this shift to specific jobs, those are the entire list, even if other jobs were previously approved. Otherwise use approved or explicitly assigned work. A mention, a question or a request to preview the plan does not authorise execution. Respect exclusions and existing holds. If nothing qualifies, say so and start no agents.

```markdown
# Night Shift — <date>

## Shift Plan

**Started** <local date, time and time zone>

**The owner:** "<the owner's words>"

**Goes on:** <jobs or decisions by name, in order, all approved or named by the owner>

**Waits for the owner:** the merge into `main` · every push · money · anything that can't be undone · anything that reaches real people (e-mail, posts, releases) · new services and accounts · removing something that works · questions of taste · <project's own>

**Branches:** <the jobs of one feature are joined on its own branch, the usual way; say "keep the branches separate" to switch it off | kept separate, as the owner said or `AGENTS.md` says>

**Limit:** at most <n> agents in all, the last two of the <n> held back, one for checking the last fixes and one for `ops`, which gets the merges ready; <n> at once; models up to <…>

**End:** <local date, time and time zone>, or when nothing on the list can go on
```

**Say these two things with it.** The session has to stay open and the computer awake; a usage limit can stop the work: in an open interactive session signed in with a Claude subscription, Claude Code waits for the reset and continues by itself (at most three times in a row, and it still asks for permissions); otherwise work may stop at the limit until you're back. And a permission question stops the work until morning, so name the commands that are likely to ask.

Keep a short running ledger on the same page. For each launch record time, task, agent, branch if known and status. Update it with the result and evidence. Count all launches including retries, reviewers and ops toward the total. Count unfinished agents against concurrency. A free slot never resets the total.

## 2. Through the night

- **The same road as by day:** briefs, worktrees, walker, blind reviewer. Nobody looks over your shoulder, so nothing gets skipped. Mark each handoff, also to `ops`, as Night Shift. Jobs of one feature that don't need each other run side by side, each on its own branch. A job that needs another one starts from that one's branch.
- **Before each new job,** check the time (`date`), the count and the page. At or beyond the cutoff or total limit, start nothing new. If only concurrency is full, wait for a result. Keep the last two launches, for verification and for `ops`. If the remaining allowance cannot cover the required checks, defer the job and explain why. Let running jobs finish.
- **When an agent reports,** update the board and do the next thing on the list. Don't wait in a loop.
- **Sweep before you start, and on an hourly timer** if the session has one: at night nothing else may wake you. A timer is for the night only, and stops when the shift ends.
- **A question comes up:**
  - Already decided, or in the rules? Follow that.
  - Can be undone, and fits the page? Take what the owner would most likely choose, the simplest if you can't tell, and log it.
  - On the waiting list, or you're unsure which kind it is? Write it down as a question with your recommendation, and go on with something else.
- **Something decided turns out to be impossible?** Stop that job. Don't decide it again in the owner's place.
- **The same thing fails twice?** Leave it for the morning, with what you know.
- **Finished and checked?** `ops` joins the jobs of one feature on that feature's own branch and prepares its merge into `main`: up to date with `main`, checks, files compared. Each job's own branch stays, so the owner can go back to one. **If the owner says "keep the branches separate", for tonight or in `AGENTS.md`, nothing is joined:** `ops` prepares each job's branch by itself, each with its own merge question. Jobs of different features are never joined. One start of `ops` can do it for all of them. Write the merge question on this page, as in `brief`, with the tip and the line on the checks. Then it waits: at night `main` doesn't move and nothing is pushed. No launch left for `ops`? The report says that the merge isn't prepared.

## 3. Decision Log

Write under `## Decision Log` on the same page as each decision happens. An index first, then one section per decision, as in `decide`:

| Code | Question | Decision | Who | Undo |
|---|---|---|---|---|

**Undo** is how to take the decision back, in a few words. **Background**, **Options** with their cost, **Decided** with the reason. A bare answer without reasons is useless in the morning. See the [sample shift](decision-log.md).

## 4. Morning Report

End the shift when the owner returns, the cutoff or agent limit is reached, or no approved job can continue. Start nothing new. Write **Ended** with the time and reason. Mark the matching board row DONE and link the report. List any work still running as unverified. If interrupted, reconcile the page with Git on return before reporting. Never infer completion from an elapsed deadline. Write `## Morning Report` above the Decision Log on the same page and show it to the owner in at most ten lines:

1. What's ready to try, the branch, one concrete action to check it, which checks actually passed or were skipped, and whether its merge is prepared.
2. What you decided for them, by code, the most doubtful one first.
3. What failed or was left out, plainly.
4. How many agents ran, and how long.
5. **The first question only.** The others follow one at a time. A prepared merge is asked once the owner has looked; their yes then goes the usual way, through `brief` and `ops`.

If the owner changes one of your decisions, that's normal. Log it, and if it'll come up again, make it a rule.
