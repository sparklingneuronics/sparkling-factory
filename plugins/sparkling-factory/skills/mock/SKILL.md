---
name: mock
description: Make a clickable mock of a flow before any code is written - one HTML file that looks like the real app, on a phone and on a desktop, with named paths to walk step by step and a switch between variants. Use for a new flow, a flow with two roles, a choice between layouts, when the owner says "mock it" or "show me how it would look", and to change an existing mock.
---

# A clickable mock

The owner taps through the idea before it costs anything. People agree to words and then mean different things; nobody misreads a screen they've just tapped.

**Worth it** for a new flow, two roles, or a choice between layouts. **Not** for one button, an animation or a wording.

## What the owner sees

The app fills the screen. Over it floats one small dark window, **Mock controls**, which isn't part of the app:

- **The path:** one story with a code and a name, such as "B1 · The card is declined, and another one works". A tap on it opens the list of all paths, grouped by case. Picking the open one again starts it over.
- **The step:** "Step 3 of 6", who you are, and one sentence that says what to do now. The last step is the end of the story, and Next then offers the next path.
- **Previous and Next.** Next does what the sentence says and shows the right person. Tapping the marked button in the app does the same. Whoever taps something else is "off the path", and one press leads back.
- **Quieter, behind "change":** variant, person, light or dark, and on a wide screen phone or desktop. A change of variant keeps the moment, so the owner compares the same thing in both. What has only one choice, such as one person, isn't there.

The window can be dragged, and folded to a pill with the path, the step and Next. It steps aside by itself when it would cover the button to tap. The address in the browser follows every choice, so a copied link opens the same moment.

Create a self-contained prototype from the approved spec. For example, a checkout path might start with a full basket, decline the first payment, retain the delivery address and show a receipt after the second payment succeeds.

## 1. Before you build it

1. **Is there a mock of this already?** Look in `docs/factory/mocks/`. Then change that file. Never start again from zero: the owner would have to learn it anew. For a new version of the whole idea, copy it into a folder of its own (`<topic>/v2/`) and change the copy, so the old one stays to compare.
2. **Write half a page,** `docs/factory/mocks/<topic>/spec.md`: who uses it and what for, the screens, the decisions so far (codes), the paths, and the variants.
   - **Variants:** two or three that differ in how it works, not in colour. If the app already has this screen, "Today" is one of them.
   - **Paths:** three to eight, grouped by case: it goes well, what goes wrong, the other person, the edge (an answer that comes late, an empty list). Only groups and paths that can really happen in this flow. Each group has a letter and a plain title, each path the letter and a number, and the ordinary path is A1.
   - **A code never changes.** A new path gets the next number in its group, and the code of a path you take out isn't used again. "B1 looks wrong" has to mean the same thing tomorrow.
   - **Phone, desktop or both,** for each person: what they really use. On a desktop, show side by side what a phone shows one after the other.
3. **Get the app's look:** colours, type, corners and spacing from its code, and a screenshot of the nearest screen. If there's no app yet, ask for one screenshot of something the owner likes.
4. Say that you'd build it with one agent, and wait for a go, unless the owner has just asked for it.

## Score the spec first (optional)

Role-play readers score the spec's words against a rubric before the mock exists. The look doesn't change the taps, and a wrong state costs one sentence to fix now and a screen later.

**Worth it** for a flow with two people, or with states that change (asked, agreed, sent, taken back). **Not** for one person on one screen, a choice between layouts or a small change. It starts one Opus agent per group of persona pairs per version, so say what would start and wait for a go.

**The scores are AI role-play, not user evidence.** Raters share one model's blind spots. They show where a spec is weakest and whether a new version is better than the last. Only the owner tapping the mock, or real users, show that people find it easy.

1. **Write the scenario set once,** from the goal and before reading the spec, never to suit it: `docs/factory/mocks/<topic>/scenarios.json`, from the [template](flow-scoring/scenarios.json). It has **persona pairs** (the person who starts and the one who answers: age, comfort with the app, what worries them), and under each pair scenarios in three categories: **core** (the ordinary path), **everyday** (a change of mind, an answer that comes late) and **edge** (a slip, two people at once, coming back a week later). Ids are never reused. A scenario added later means every version is scored again.
2. **Optional: a `second-opinion`** on the set and the spec: which scenario is missing, what does the spec get wrong?
3. **Score,** with Claude Code's Workflow tool, [`flow-scoring/score.js`](flow-scoring/score.js) in this skill's folder (its header lists the arguments) and the [rubric](flow-scoring/rubric.md). Name the targets for core, everyday and edge before the run. Put every version to compare in **one run**: across runs, part of a gap is the raters. The only file it writes is one note: the headlines against the targets, wrong-state risks, excess taps and the weakest scenarios. No Workflow tool? [Without it](https://github.com/sparklingneuronics/sparkling-factory/blob/main/COMPATIBILITY.md#flow-scoring), ask a fresh agent per group to follow the rubric.
4. **The weakest scenarios become decisions,** one at a time through `decide`, each named by its id and its title. Change the spec as the owner answers.
5. **Rescore the next rev on the same set,** together with the one before it, so that the note compares like with like. Then build the mock from the better spec.

## 2. The brief for the builder

One agent, Opus at high effort, no worktree: the mock is a record, not app code. Give it the full paths and the Mock controls requirements above.

```text
Build a clickable mock of <flow>.
Spec: <path>/spec.md. The app's look: <files with the colours, the screenshot>.
For a new mock, write <path>/index.html with Write. For an existing mock, use Edit
and keep its look and controls. Build the floating Mock controls described in the brief.

- Keep app screens, state, actions, path definitions and the controls separate.
  Start each path from known data. Replaying its actions to the chosen step must give
  the same result whether opened from a link or reached by tapping Next.
- Keep path, step, variant, theme and view in the address, for example
  ?path=B1&step=3&v=2&t=dark&view=phone. Check that reloading restores that moment.
- Give each person their device. On a wide screen the view follows the person.
- It should look like the real app at first sight: its colours, type, shapes and its
  usual places for things. It's one file, with no network and no libraries. Put small
  pictures inside it.
- Use one set of screens for phone and desktop with CSS container queries at 800px.
- Every button you can see does something. If it leads out of this flow, disable it.
- Variants have numbers (1, 2), because the letters belong to the paths. All of them have
  the same paths, the same people and the same starting point,
  so that the owner compares the idea and not the data.
- Use invented people and data, with realistic lengths, and one very long name. Times and
  numbers agree on every screen: work them out from the same state, don't write them twice.
- Paths keep the codes and groups of the spec. A path's name is a small story: who, and
  what happens ("Sam asks for a day off: Lee says no"). Not "Error case".
- If a path starts deep in the app, set its initial state there. Nobody should walk through
  the same beginning six times.
- A step is [who, what, words]. The words are one or two short sentences for somebody who
  sees this for the first time: what's going on, then what to tap, with the button's
  exact name. With nothing to tap: "Press Next", and what will happen.
- What happens outside the app (a message arrives, a day passes) is an action without a
  button. Only a step calls it.
- Put the button a step needs where it can be seen without scrolling past what the
  words talk about.
- Test Previous, off-path recovery, variant changes and links to intermediate steps.

Check it in a browser (your own named session, closed alone; never `agent-browser close
--all`), sound off, at one phone and one desktop width, light only. First A1 in every
variant, by Next and by tapping; then send your first report and stop, so the owner can
tap while the main chat sends you on. After that, every path in every variant: Next to the end, Previous back, a change of path and
variant in the middle, the window dragged and folded. For a change to a mock, only the
paths you changed. No errors in the console, nothing cut off, nothing scrolls sideways.

Report, ten lines at most: the variants, the paths by code and name, what to tap first,
what it can't show. See it: <path>/index.html
```

**No screens in this project?** Mock what people do see: the command and its output, the e-mail, the answer of the API, in the same file, with the same variants and paths.

## 3. Show it

- **On the computer:** open the file. "change" has the switch between desktop and phone.
- **On a phone,** offer this: the computer serves only that folder in the home network, and the phone, on the same Wi-Fi, opens it in its browser. Say that anyone on that Wi-Fi can open it too. With a yes: `python3 -m http.server 8123 --directory <path>`, in the background, then `http://<the computer's address>:8123` (on a Mac, `ipconfig getifaddr en0` prints the address). If the computer asks whether Python may accept connections, the owner has to allow it. Stop it later by its process id.
- **Don't just send the file.** On an iPhone, Files, Mail and Messages show only a preview that doesn't run it; the page then says so itself. On Android it depends on the version and the app.
- Say three things: what to tap first, what to judge, and what isn't decided yet. A link opens a path or one moment in it: `index.html?path=B1`, `index.html?path=B1&step=4&v=2`.

Then be quiet. Let the owner tap.

## 4. After that

- **"That's not what I meant"** is the mock doing its job. Change the same file, only what was named, and show it again. If the owner draws a variant of their own, it goes on the switch beside the others.
- **When it's right,** ask the question through `decide`: which variant, and what's left out. Write the answer into the spec, then go on at once with part 5: the plan page first, with the open choices settled before the go, never after it. In questions, the decision log, briefs and reports, name a path by its code and name ("B1, the card is declined").

## 5. From the mock to the app

Seven steps, always in this order. For a small change they're short, never skipped (below).

1. **A yes to the mock isn't a go.** It's a yes to the idea. Building needs its own go, in step 6.
2. **An opinion first:** put today's screen and the mock side by side, say which is better where, and why, and propose the best of both. The mock isn't a target to match. **What's taken over from it:** the look, built from the app's own parts; the order; the behaviour. **Never taken over:** words, names, numbers, titles, sample data and the floating window: they're placeholders. Say so in the builder's brief: a mock's title once ended up as a real label. Can't tell which it is? Ask the owner in one line.
3. **Where every function went:** what today's screens can do, each with its place in the mock. A function without a place is a question for the owner, never a silent removal. So is every change in how something behaves, screen by screen. Then what the mock doesn't show: loading, errors, empty lists, people who aren't signed in, the other screen size.
4. **The important parts** (how data is stored, who may see what, money): the architecture, with a diagram, for the owner to read before anything is built (factory rule 8), and a second look through `second-opinion`. The go question says in one line what that look changed.
5. **The plan page,** `docs/factory/plans/<topic>.md`, with steps 2 and 3 in it: what the app already has that does it, or part of it; what differs from the mock and why, what's left out, and the jobs, few and large, each with what the owner can do after it, its files, its paths of the mock and when there's first something to open. Where page and mock disagree, the page counts.
6. **The owner decides** what's still open, one question at a time through `decide`, then says go.
7. **At the end** the walker goes through every path, mock beside app, at the same size. Each difference is fixed or listed for the owner, before the merge question.

**A small change** (one screen, a few functions) takes the same steps, short: steps 2, 3 and 5 are a few lines each on one page; step 4 is one line ("no stored data, rights or money touched"), unless it does touch them; step 6 can be a single go; step 7 walks the paths that changed.
