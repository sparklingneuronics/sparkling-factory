# The Sparkling Factory Principles

[Sparkling Factory](README.md) · [Guide](GUIDE.md) · [Recipes](examples/workflows/README.md) · [Reference](REFERENCE.md) · [FAQ](FAQ.md)

**You own the product decisions.** The factory records them, assigns work and checks the result. These 19 rules grew out of real projects. The examples explain the mistakes that prompted them.

<picture>
  <source media="(max-width: 640px)" srcset="assets/principles-mobile.svg">
  <img src="assets/principles.svg" alt="Five commitments. The owner decides. Prototype new flows. Check work independently. Limit autonomous work to approved jobs. Keep the project history in the repository.">
</picture>

[Decide · 1–5](#deciding) · [Mock · 6–8](#before-code) · [Build · 9–12](#building) · [Check and merge · 13–16](#checking) · [Continue · 17–19](#going-on)

## Who does what

| Who | Does | Never |
|---|---|---|
| **You** | Decide, tap the mock, look at the result, say yes to a merge | |
| **The main chat** | Writes briefs, passes on results, asks you | Writes code or merges |
| **A builder** | One job, in its own worktree, from a written brief | Merges, or judges its own work |
| **The reviewers** | `walker` uses it, `blind-reviewer` reads it, `debug` finds causes | Fix what they find |
| **The ops agent** | Shows you branches, merges, cleans up. One at a time | Merges into `main` without your yes |
| **Codex**, if you have it | Answers the same brief, apart | Changes your files |

## Deciding

**1. Challenge the idea first.** Before building a wish, say what it solves, what it costs, what the app already has that does it or part of it, and whether something simpler would do. *We nearly added a second confirmation for a risk that was already covered.* A bug or a clear correction needs no debate.

**2. Research, don't guess.** When a choice shapes the product, look at how others solved it, with sources, and say what you couldn't verify. *Looking at a dozen apps, we found two clear families of menu, and that settled ours.*

**3. Two minds.** For a choice that's hard to undo, two readers answer the same brief independently. Use Claude and Codex when Dispatch is available, or two separate Claude readers. A third can join if you have one. Record who answered and where they disagree. *Codex saw that an icon broke our own rule. Claude caught Codex on a wrong default.* Skill: `second-opinion`.

**4. One decision at a time.** Each has a code, a concrete scenario, and options with their cost, each on its own line. The recommended one comes first, as (a), marked "(recommended)", with its reason. "CHK-2 (a)" is a full answer, and it's logged in your words. *Four questions in one message got no answers at all.* Skill: `decide`.

**5. A yes covers only what it names.** Don't stretch it to the next option or the next merge. A question isn't a yes either: "could we…?" gets an answer, not an agent. Nothing that works today is removed or changed beyond the request without asking. *A whole panel once vanished because a job "tidied up".*

## Before code

**6. Try a mock before building a new flow.** Use one to compare layouts or see how two roles interact. A simple wording or styling change can go straight to a builder. *We showed three menus on one switch. After tapping them the owner drew a fourth, and that one was built.* Skill: `mock`.

**7. Try it on a few.** Do one to four real examples and show them before doing forty. *Twelve texts were once written in a style nobody had approved.*

**8. A plan page for the important parts.** When a mistake would be expensive (how data is stored, who may see what, money), one page with a diagram comes before the build, and you read it. It says what changes, what could go wrong and how to undo it. The page goes into `docs/factory/plans/`. After a mock, the seven steps in the skill `mock` (this page is one of them) lead to the build, short for a small change. A "go" on the page isn't a yes to every decision on it: the one that matters most is asked by itself.

## Building

**9. The main chat briefs, passes on and asks.** Code and logs stay out of it, so it stays readable and lasts longer. Before anything big it says what would start, with which models and roughly how long, and waits for a go. Reports are ten lines at most and end with **See it:** where to look and what to tap. Skill: `brief`.

**10. One worktree per job, one owner per file.** Jobs run side by side only when neither needs the other. Nobody works in the main folder, because whatever runs from there breaks. The exception is `docs/factory/`, which holds the records. A big feature has its own branch: its jobs are merged into that one, at night too, and it reaches `main` in one piece, after your yes. Each job's own branch stays until then, so you can go back to one. *A branch switch in the main folder once took down the running app.*

**11. Match the model to the difficulty.** A job that comes back wrong goes one step up, never two.

| Work | Model and effort |
|---|---|
| One file, a wording, a routine merge | Sonnet, medium |
| Several files with a clear spec, reading, tests, finding a bug's cause | Sonnet, high |
| A plan, a spec | Opus, medium; a hard one high |
| A screen's logic, the fix of a bug with an unclear cause, a mock | Opus, high |
| Data, money, sign-in, anything with several things happening at once | Opus, xhigh |

**12. A journal, then a fresh agent.** A long job keeps one short journal in its branch: a running log while it works (a dated line at each milestone), then a handover block at the end with where things are, the exact commands, what was decided, traps and what's open. (`ops` is the exception: its journal is a state page it rewrites.) When an agent has grown slow and expensive, a new one reads the journal and the diff and goes on. *Half of one week's spending was small follow-ups sent to agents that were already full.*

## Checking

**13. Separate reviewers.** A builder never serves as the independent reviewer of its own work. A new or changed screen or flow gets the walker. A wording, a style or a small fix gets the builder's checks only, unless data or a main flow changes. Checks fit the change: the quick check for each job, the full set once, before something big is merged. The merge question says which ran and which didn't. A project that requires the full set enforces it itself, in a pre-push hook or as a required check in CI, and the factory never goes around a hook. The blind reviewer is for money, data and privacy only, because it's slow and thorough. *The tests were green, and the walker found that the fix never worked on the real page.*

**14. Find the cause before the fix.** Measure where it happens. No evidence means a small diagnostic comes first, not a fix. *Two fixes built on theories failed. One measurement on the phone showed the cause.*

**15. You accept the working result.** Tests say it runs. You say whether it's right, and you look at it running before you get a merge question. *A correct fix turned out to be very annoying, and went back.*

**16. One ops agent merges, with your yes.** Ops prepares the merge first, then the question names the branch, what changes for users, the files it touches and the checks, as ops found them. Several finished branches can go in as one release, with one question. Stored data is changed first, then comes the merge, then ops looks whether the app still runs. The yes is written down, in your words, before the merge, and the records are committed after it. The yes is for that merge only. It covers later repairs in the files you were asked about, in tests and in docs; any other file is asked again. It also covers pushing that merge if the project's `AGENTS.md` says so ("After a merge"), and any other push needs its own yes. Every command names its folder, and a chain of commands stops at the first failure. *One command failed, the next ones ran in the wrong folder, and three branches were merged without a yes.*

## Going on

**17. Night Shift is optional.** When you start a shift, agents can continue only the work you approved or named. They also get it ready to go in: the finished jobs of one feature are joined on its own branch, and the merge into `main` is prepared, so one yes in the morning is enough. Say "keep the branches separate" and each job waits on its own, with its own question. The main chat logs each decision. What you've decided stays decided. The merge into `main`, every push, money, anything that can't be undone and questions of taste wait for you. Skill: `night-shift`.

**18. The repository is the memory.** When you correct something that will come up again, it's written down at once, goes into every brief from then on, and becomes a rule in `AGENTS.md`, with the date and the reason, as narrow as you said it, replacing any older rule on the same subject. A rule broken twice needs a command or a setting, not a louder sentence. And a rule isn't a wall: a good idea that breaks one comes to you with the rule named. A correction that stays in a chat is gone tomorrow. *Before this, every new chat had to be taught again.*

**19. One board says what's going on now.** `docs/factory/board.md` has one row per unfinished commitment: waiting for you, ready to start, waiting for something named, running, or done today. Only the main chat writes it, in the same turn as the event. It goes through the board at the start of a chat, after the conversation was compacted, after every merge and every agent's report, and before a night. Nothing stays "ready": it starts, or the row says what it waits for. A check that only reads compares the board with the branches, worktrees and ports that are really there, and nothing it lists counts as approved. The journals say what happened. The board says what's left. *Finished work once sat unnoticed while the agent that ships it had nothing to do.*

## Only our taste

These came from one person's habits. Change them freely in your `AGENTS.md`:

- The main chat doesn't make even a one-line fix. Codex disagreed with this one, with good reason: for tiny changes it costs more than it saves.
- One question at a time, even for small ones.
- Reports of ten lines, and the exact models above.
- Looking at everything on a phone.

**No screens in your project?** Mock the output you expect, such as the text a command prints, the e-mail, the answer an API gives. The walker then runs the commands.

## Words used here

- **Owner:** you, the person who decides.
- **Main chat:** the conversation you type in; it briefs agents and asks you, and does no building.
- **Ops:** the agent that does merges, pushes, previews and clean-up, one at a time.
- **Walker:** the agent that uses the finished change the way its users would, in a browser tool (such as agent-browser or Playwright) or by running commands.
- **Worktree:** a second copy of your project folder on its own branch, made by git. Each job has its own files. Worktrees still share Git resources.
- **Brief:** the written task an agent gets. It knows nothing else.
- **Blast radius:** the list of files a merge would change, compared with what the job was supposed to touch.

[See how a decision gets recorded](examples/decision-log.md#decision-log) · [Follow the booking project](GUIDE.md) · [Adapt the setup](REFERENCE.md#what-lands-in-your-project)
