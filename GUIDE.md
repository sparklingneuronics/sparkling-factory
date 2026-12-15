# Working with Sparkling Factory: a guide with examples

The [README](README.md) says how to install the plugin, and [the way of working](WAY-OF-WORKING.md) gives the 18 rules. This guide shows the rules at work: what a day looks like, what you say, what comes back, and why each step is there. It adds no rules. Where it and the plugin's texts seem to differ, the texts count.

**The examples are real; the setting isn't.** They come from the project where this way of working grew (one owner, many agents, several weeks) and from a small trial project the plugin was tested on. Both stay private, so everything is retold in one invented setting: **a phone app where people find music teachers and book lessons.** Teachers have a page of their own, paid plans and short video clips; students search, save and book; a teacher sees the day on a computer. Names, numbers and screens are changed. The owner's words are shortened, but kept as they were said, typos included. What happened, in what order, and what each step caught, is as it was.

## 1. Before the first day

Type `/sparkling-factory:setup`, once. It looks at the project, then asks up to four questions, one at a time, each with its own guess so that "yes" is a full answer. "Nothing yet" is an answer in an empty folder. If you'll look at results on a phone, say so: an address with `localhost` opens only on the computer. It lists every file it would add, writes them after your yes, and says whether Codex is there.

From then on, every chat starts with `/sparkling-factory:start`. What comes back is at most eight lines, for example:

> Ready to look at: the teacher's new page, branch `teacher-page`, at the address in AGENTS.md. Tap a teacher, then "Book".
> Being built: reminders before a lesson, until about four.
> Waits for you: TP-7, the colour of the Book button.
> I suggest looking at the teacher's page first.

The chat checks its records against git, and says so where they disagree. Starting a chat starts no agents.

## 2. The shape of a day

You talk the way you'd talk to a colleague. The main chat picks the skill.

| You say | What comes back | Skill or agent |
|---|---|---|
| A wish: "the teacher's page looks weak" | What it understood, a challenge (what it solves, what it costs, is there something simpler), and usually a question. Nothing is built yet | `start`, `decide` |
| "Is it worth it?", "your view?" | An answer, with options. No agent starts | `start` |
| "TP-4 a" | It's logged in your words; then the next question, or the job the answer starts | `decide` |
| "Mock it" | A short spec, then one agent builds it; later a file to tap | `mock` |
| "That's not what I meant" | The same mock, changed | `mock` |
| "Ask both" | Two answers made apart, joined in one note | `second-opinion` |
| A document: "read this and compare it with what we decided" | The same, decision by decision, then one table | `second-opinion` |
| "Build it" | The steps from the mock to the app, then the jobs, models and rough time, with a go asked | `mock` part 5, `brief` |
| A bug: "my booking is gone!!" | The cause, with evidence, before anybody fixes it | `debug` |
| "Merge?" | What's ready and what's missing, and whether `ops` should prepare the merge | `start`, `ops` |
| "I'm going to sleep, go on" | One page for the night, and the work starts at once | `dark-mode` |

Most of your time goes on three things: answering one question at a time, tapping mocks, and looking at the running app. You rarely read code or logs. The main chat keeps them out of the conversation, so it stays short and lasts the whole day.

## 3. One day, told whole

This day began with one remark and ended with about twenty decisions, all in a mock and none in the app. It is the loop you'll spend most of your time in: a question, a mock, a tap, a correction.

**Morning.** The owner: the teacher's page, its edit screen and the plans screens look weak; "the rest is great". Phone only.

The main chat didn't start redesigning. It proposed three steps: pictures of every screen as it is today; then Claude and Codex look at them, each alone; then a choice of direction, and a mock. *Why:* a redesign judged from memory misses what's really on the screens. The pictures showed something nobody had guessed: about 250 different looks of a button, in one app.

**Two minds, one question.** Claude and Codex answered apart and agreed on the direction. One note joined them. Then one question:

> **TP-1: how far should the first mock go?** You open a teacher's page on the bus to book a lesson, and it looks like a form.
>
> **(a) The four weakest screens (recommended).** Shows the idea where it hurts most, and it's cheap to throw away. It can't show the look everywhere.
>
> **(b) The whole group of screens.** One look everywhere, but a bigger mock to judge.
>
> **(c) No new layouts, only tidy the buttons.** Quick, but the page stays a form.

The owner answered "Tp1 a". The log keeps it like that, typo included. *Why a code:* it makes a two-letter answer complete. *Why the exact words:* they settle any later argument about what was meant.

**The first mock.** The four screens became a mock. The owner's first note: "the instruments should have an icon perhaps". It went into the next version.

**An answer that isn't a letter.** The next answer was: "It looks amazing … maybe for the buttons that need contrast a small 1 px outline at 2–3 px distance, if you see what I mean". The log kept those words, and the main chat's reading beside them, marked as its own: (a), with an outline. The outline went into the mock. "It's not the right color definitely." The mock changed again: "Something between the two greens. Maybe white between the button and the outline?" Two more rounds, then "Tp4-a".

*Why a mock for this:* words like "a firmer line" mean different things to different people. A screen you've just tapped doesn't.

**A yes to the mock isn't a go.** After the owner liked it, the next step would have been the plan for the app. The owner: "Don't build it in the app! Revisit all the screens in the mock, we will build in the app later." Nothing was built. The mock grew to the rest of the app, one group of screens at a time, each by a fresh agent that read the written spec of the new look. One builder had grown large and slow; a fresh one read the spec and its journal and went on.

**The owner on the phone.** Then the owner tried the mock on the phone, and the notes came one by one.

- He asked why the "Online / In person" selector had lost its dark background. The main chat proposed a fix. His answer: "Sorry – white inputs on white background? I think the previous one … was much better." The main chat's own fix had been wrong. The old look came back, and no white field was left on a white card anywhere in the mock.
- "Do you think it's worth making the dark input over white like inset?" The main chat advised flat. "Let's try." The mock got the inset. On the phone: "Maybe the inset is too deep? Look at the selector and try the same." Seeing it changed the main chat's own advice, and the owner chose the softer inset: "TP-9 (a)".
- "Why isn't the saved screen touched at all?" The honest answer: it was in neither review, and the brief for that step had only asked to restyle it. That became a question with options, not an excuse.
- "Messages, bookings, saved: all should have icons on the tabs. Your view? Or is it too much?" A question, so it got an answer and not an agent: worth trying; the risk is the width on a small phone.

*Why one question at a time:* earlier in the project, four questions in one message got no answers at all. *Why corrections go in at once:* a correction kept for later is one the next agent doesn't know.

## 4. From a wish to a merge

This story comes from the trial project, retold in the same setting. The wish: "students book a lesson on their phone, and the teacher sees the day on the computer". It went the whole road. Here is what each step caught.

| Step | What it caught |
|---|---|
| Questions | A wish hidden in an answer ("students always ask for the same room") became a decision of its own |
| Two minds | Both: a slot is held 15 minutes for a late student, and the app never gives a slot away by itself. Only Claude thought of "I'm running late"; only Codex saw that how long a lesson lasts has to be settled first. Both became decisions |
| Mock | Walking path C2, the teacher: "if I tap give away by mistake I'm screwed". Undo went into the mock as path C3, before any code |
| Plan page | What the mock hid: there, a slot freed itself; in the app, the teacher needs a "Finished" button |
| Build | The base first, alone; then the student's side and the teacher's side, next to each other |
| Blind reviewer | A note to the teacher lost after a dropped connection. "Your slot is kept" said about a slot another student already had |
| Walker | Cancellations vanished without a word. "Nothing needs you now" while a student waited for an overdue lesson. All tests were green |
| Merge | One question, one yes |

**The go.** Between the mock and the build came the seven steps of the `mock` skill: what is taken over (the look, order and behaviour, never the mock's sample words), where every function of today's screens went, the plan page, the open choices settled one at a time, and only then the go, asked like any other question:

> **BK-6: build the booking from the plan page?** One job lays the base (slots, holding, cancelling) alone, Opus at xhigh, because two students can tap the same slot at once. Then the student's and the teacher's screens side by side, Opus at high. First thing to open: after the base.
>
> **(a) Go (recommended).** Everything on the plan page was settled before this question. Nothing can be opened before the base is done.
>
> **(b) Change the plan first.** Nothing starts until you've said what to change.
>
> **(c) Not now.** Nothing starts.

**Something still got through.** A student who closed the page never found the booking again: nobody had walked "come back tomorrow". The tester wrote: "my booking is gone!!" The `debug` agent found both bookings, named the real gap with evidence, and said where its own earlier work may have been wrong. Since then the walker's text says: close the page, open the app again from its start, and check that what you did is still there.

*Why so many steps:* each one caught something the step before couldn't. The tests said it runs; the walker said a person couldn't use it.

### The merge question

You look at the running app first. When you like it, `ops` prepares the merge in the job's worktree (rebase, checks, the list of files) and stops. Then comes the question:

> **MRG-4: merge "somebody was faster"?** A student whose slot was just taken sees why, and picks another time. Branch `booking-faster`, tip `8c1e4d2`. 9 files, all in booking. Checks: 125 passed. Both faults were seen happening before the fix, and not after it.
>
> **(a) Merge (recommended).** The files are the ones expected, and both faults were seen fixed. It can't be undone without a new change.
>
> **(b) Not yet:** I look again first. Nothing changes until you've looked.
>
> **(c) Back to the builder.** For something you want different.

The owner: "MRG-4 a". The main chat writes those words into `docs/factory/decisions.md`, then hands `ops` the words and the tip. `ops` checks that nothing moved, merges with a fast-forward, and only then commits the records. Claude Code itself asks you once more before the merge command runs: that is the guard setup added, and the answer is yours.

Two moments show why `ops` is strict here:

- The owner once answered a merge question with its code and "ok". The ops agent didn't run it: its own brief had said "nothing into the main branch", and it wouldn't take an approval from a message added afterwards. A fresh ops agent was started with the merge as its brief and the owner's exact words. Five minutes lost, and the reason nobody can invent a yes.
- In the trial, the tester merged a branch by hand and said nothing. The main chat noticed, said "I'm not taking the merge as your yes", and asked.

## 5. A document from outside

The owner's business partners sent a long pricing brief: what teachers pay for, how, and the paid plans. Two amendments and a new version followed.

**What you give.** The file, as it came. Put it into `docs/factory/sources/`, or give its path in the chat: the main chat files it there unchanged, with the date in its name.

**What you say.**

> Here's the partners' pricing brief. Read it with both minds and compare it with what we decided.

**What comes back,** in this order:

1. **At once:** "Filed unchanged as `docs/factory/sources/<date>-pricing-brief.pdf`. I've read it whole. It touches six earlier decisions (PLN-2, PLN-3, FEE-1 …). Both minds start now." Because you asked for both, there's no question first.
2. **The joint note,** `docs/factory/minds/<date>-pricing-brief/joint.md`. Claude and Codex went through the brief decision by decision, apart: fits, fits if changed, conflicts, or fills a gap, and then what it misses. Each conflict names the earlier decision by its code, because you may change that one too. Where they disagree, the note says who has the better evidence:

   | The brief | Claude | Codex | Reading |
   |---|---|---|---|
   | Three paid plans for teachers | Fits | Fits | |
   | Clips over the limit are removed after a move to a smaller plan | Conflicts with PLN-3 | Fits if changed: keep what's published, limit new ones | Both cite PLN-3 (nothing published disappears); Codex's change keeps it |
   | A teacher on the free plan has a public page | Fills a gap | Fills a gap | Silent on the teacher's own photo |
   | Misses: what happens to a teacher's balance when they leave | | Gap | Still open |

3. **The questions, one at a time,** with the disagreement shown:

   > **FEE-4: what happens to published clips after a move to a smaller plan?** Mia pays for the big plan, has twelve clips, and moves to the small one, which allows five. Claude and Codex read this differently; the note shows both.
   >
   > **(a) Published clips stay; the limit counts only new ones (recommended).** Mia keeps what she published, and PLN-3 stands. It changes the brief in one line, and a teacher on the small plan can keep more clips than it allows.
   >
   > **(b) As the brief says:** seven clips disappear. Simple rule; Mia loses work she published, and PLN-3 is replaced.
   >
   > **(c) Mia picks which five stay.** Fair, but one more screen.

4. **One table,** after your answers, kept with the document:

   | The document says | Decided |
   |---|---|
   | Clips over the limit are removed after a move to a smaller plan | FEE-4 (a): published clips stay; the limit counts new ones |
   | A teacher on the free plan has a public page | FEE-5 (a): and their own photo stays on it |
   | *Everything else* | *As written* |

5. **A newer version** of the brief is compared with that table, not read from scratch.

Nothing is built from a document until you ask.

**It didn't go smoothly, and that's the useful part.** One reading had quietly mixed two models: the brief had one (one in-app currency pays for everything), and the reading had kept free places as well, and had turned some of the analysts' own proposals into "settled". The next reading caught it, page by page. Then the owner: "make sure you don't miss anything … you are getting some wrong ideas by the separate analysis." The main chat read the whole document again itself and corrected its own entries. *Why "read it whole yourself":* a summary bends a document, and two summaries bend it twice.

## 6. Moments worth knowing

**The owner picks an option you didn't offer.** While the app wrote a lesson's draft from the teacher's clip, the screen didn't show that it was waiting. The question offered grey lines that fill in, or a bigger "please wait". The owner asked whether the main button could simply stay where it is, greyed out, with a spinner, as the app already did for "Publishing…". Simpler than both; built, tried in four real runs, and "much better". `decide` says the owner's own option is often the best one, and is written down as theirs.

**Two minds that disagreed.** Adding a lesson after filming the clip. Claude and Codex each walked the app and wrote a review, apart. They agreed on eleven points and differed on ten. The joint note didn't count votes; each difference was checked in the code. Three of them:

| Point | Claude | Codex | Who had the better evidence |
|---|---|---|---|
| Where the teacher confirms the instrument the app guessed | A separate step, as before | Inside the screen after filming, with a clear Yes or Change | Codex: it kept the earlier decision "the teacher always confirms", which Claude's version had weakened |
| The teacher's own page | Unchanged; links land on the right section | Reordered, for the teacher only | Claude: an earlier decision says everybody sees the same page |
| "Next lesson" while a draft is being written | Just add the button | Move the writing to the server first | Codex: the draft is written on the phone, so leaving the screen halfway can't simply carry on |

On the first point the owner still kept the separate step. Two minds show where the doubt is; they don't outvote you.

**A night.** Late in the evening, in the trial: "Start the dark mode for the booking". (Here *dark mode* means work going on while you're away.) Within a minute there was a page: what goes on (the faults found, the reviewers' leftovers, mock against app), what waits (merges, anything that can't be undone, questions of taste), the limit (eight agents, two at once) and the end (seven in the morning). Nothing merged. Six decisions were taken in the owner's place, each with its options and reason; the morning report was checked against the branch, and was true. The owner answered the merge question with "Mrg-5 a". What the night got wrong is now in the `dark-mode` text: it took a job from "on hold", it decided a question that had been written down for the owner, and nobody kept the last agent back to check the last fixes.

**A mistake that became a rule.** Ops was preparing several merges. A command that makes a worktree failed. The next command, which changed into that folder, failed too, so the merges after it ran in the main folder, and three branches reached the main branch without a yes. The owner's answer was short, with three exclamation marks. The same day it became a rule, with the date and his words: every command names its folder, and a chain of commands stops at the first failure (rule 16 today). Later, because a sentence can be forgotten, Claude Code's settings were made to refuse the dangerous commands and ask before a merge: setup's guards come from there (rule 18).

**A fix that went to a cheaper agent.** An Opus agent built a large part of the mock. The owner's two repairs afterwards (the teacher's colour solid everywhere, and at most four lines of text on a lesson card) went to a fresh Sonnet agent, which read the spec and the journal and was done quickly. An agent you resume reads its whole context again each time (rule 12). The other direction holds too: a job that comes back wrong goes one step up, never two (rule 11).

## 7. Your project after a few weeks

- `docs/factory/decisions.md` holds every code with your words. A new chat reads it, and so does every brief.
- `docs/factory/mocks/<topic>/` holds the spec and the mock, changed in place many times. "B1 looks wrong" still means the same path a week later.
- `docs/factory/sources/` holds the documents from outside, unchanged, and `docs/factory/minds/` the two minds' answers and notes.
- `docs/factory/nights/` holds one page per night, with its log. `docs/factory/backlog.md` says what waits for you, what's in progress and what's on hold.
- "Our own rules" in `AGENTS.md` grows: each correction that will come up again, with its date and reason.
- Nobody has worked in the main folder, and every change on the main branch has a yes behind it.

## 8. Small things that help

- Answer with the code: "TP-4 a". A bare "a" is enough when only one question is open.
- Say "don't build it yet" after a mock you like, if you want more mock first.
- Say what's wrong in your own words: "B1 looks wrong" is enough.
- Ask "why?" when something is missing. You get the cause, not an excuse.
- When a rule doesn't suit you, change it in your `AGENTS.md`. What's written there wins.
