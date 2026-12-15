<picture>
  <source media="(max-width: 640px)" srcset="assets/hero-mobile.svg">
  <img src="assets/hero.svg" alt="Sparkling Factory. You decide. Agents build. A lean dark software factory for Claude Code.">
</picture>

[![Claude Code plugin](assets/claude-code.svg)](#quick-start) [![Codex optional](assets/codex-optional.svg)](#bring-your-own-skills) [![MIT license](assets/license-mit.svg)](LICENSE)

**Sparkling Factory** is a Claude Code plugin for solo product builders. Try a clickable mock before agents write code. Leave approved work to **Night Shift** and come back to a branch you can test, a record of what changed and the decisions that still need you.

It runs inside Claude Code with Git and project files. Bring the skills you already use. You decide what reaches your main branch.

[Quick start](#quick-start) · [Night Shift](#night-shift) · [Included skills](#included-skills) · [Plugins and skills](#bring-your-own-skills) · [Guide](GUIDE.md)

## Quick start

In Claude Code, add the marketplace and install the plugin.

```text
/plugin marketplace add sparklingneuronics/sparkling-factory
/plugin install sparkling-factory@sparkling-factory
```

Then run `/sparkling-factory:setup` once per project and `/sparkling-factory:start` at the start of each chat. Setup shows the proposed files before writing them. You can start with an empty folder.

> Guests book on a phone. The host sees tonight's tables on a laptop. Show me what happens if the host releases the wrong table. Stop after the mock.

Open the HTML mock, press **Next**, and tell Claude what feels wrong. Say **build it** when you're ready.

You need Claude Code 2.1.292 or later, Git and a browser tool to check screens. [Full prerequisites](REFERENCE.md#install) · [Test this launch branch from a local checkout](REFERENCE.md#install). The marketplace commands install from the default branch.

## Catch the wrong idea before you build it

A host taps **Give away** on a busy Friday and releases the wrong table. How do they get the booking back? In the booking app trial, the owner caught that gap in the mock. The next version had **Undo** before the first build.

![Illustrated walkthrough. A host releases a table accidentally, requests Undo, restores the booking and leaves approved fixes for Night Shift.](assets/booking.gif)

*Illustrated walkthrough based on the booking trial.* [Download the interactive HTML](docs/index.html) using GitHub's **Download raw file** button and open it in a browser. Release table 08, try Undo, then decide whether hosts can take bookings by phone. Use **Back** to compare the next brief. Both endings are illustrative. [Read the original trial](GUIDE.md#the-mock).

## Night Shift

> Start the night shift. Finish the approved booking fixes. Stop by 7 am, run at most two agents at once and leave the merge for me.

The **Shift Plan** lists the jobs, limits and stopping point. Agents work in separate branches and check the results. The **Decision Log** records reversible choices, alternatives and reasons. Merges, pushes, real payments, messages to customers and questions of taste wait.

<picture>
  <source media="(max-width: 640px)" srcset="assets/night-shift-mobile.svg">
  <img src="assets/night-shift.svg" alt="Morning Report from the booking trial at 05:37. 213 tests passed, six decisions were logged, nothing merged. Should hosts be able to enter phone bookings?">
</picture>

[That morning](GUIDE.md#night-shift), the owner could try Undo for arrivals, mark tables free after guests left and review upcoming evenings. The report led straight to a product decision. [See the complete report format](examples/decision-log.md) in a fictional checkout example.

Keep Claude Code open and the computer awake. A permission prompt or usage limit can pause a shift. Agent limits control concurrency and total starts. [How to resume](FAQ.md#what-if-a-shift-stops).

## How it works

<picture>
  <source media="(max-width: 640px)" srcset="assets/workflow-mobile.svg">
  <img src="assets/two-modes.svg" alt="Decide and try a mock, then build in separate branches, then check with separate reviewers, then approve the merge. Night Shift covers building and checking.">
</picture>

A builder works in its own Git worktree. A separate agent tries the product as a user would. Changes involving money, data or privacy get a blind review. Small fixes take a shorter route.

**Why check after the tests pass?** In the [booking trial](GUIDE.md#from-the-mock-to-a-build), reviewers found four problems while the tests were green. One dropped connection lost an allergy note. Another screen promised a table that was already occupied.

<details>
<summary><strong>Six principles behind the factory</strong></summary>

1. Challenge the idea while it is easy to change.
2. Try the important interactions before implementation.
3. Give each builder a clear job and a separate workspace.
4. Have someone else check the result.
5. Keep decisions and reasons in the project for the next chat.
6. Let the owner decide what reaches the main branch.

[Read the 18 operating rules](WAY-OF-WORKING.md) · [See the complete workflow](REFERENCE.md#how-it-goes)
</details>

## Included skills

One plugin installs **seven skills and four agents**. After setup and start, the conversation picks the appropriate skill.

| What you want to do | Included skills |
|---|---|
| Set up a project or pick up the next chat | [Setup](skills/setup/SKILL.md) · [Start](skills/start/SKILL.md) |
| Work through a product decision | [Decide](skills/decide/SKILL.md) |
| Try an interaction before building | [Mock](skills/mock/SKILL.md) |
| Give a builder a clear job | [Brief](skills/brief/SKILL.md) |
| Ask two independent readers | [Second opinion](skills/second-opinion/SKILL.md) |
| Continue approved work while you're away | [Night Shift](skills/night-shift/SKILL.md) |

The **[Walker](agents/walker.md)** tries the app, **[Blind reviewer](agents/blind-reviewer.md)** checks consequential changes, **[Debug](agents/debug.md)** finds causes, and **[Ops](agents/ops.md)** handles previews and integration. Builders use Claude Code's general-purpose agent in their own worktrees.

[What each request produces](REFERENCE.md#what-you-say-and-what-runs) · [Plugin manifest](.claude-plugin/plugin.json)

## Bring your own skills

Give a specialist one job. The factory keeps track of the brief, review and handover without a separate orchestration service. Claude Code runs the factory. Codex joins through the optional Dispatch plugin.

| Plugin or skill | Where it fits |
|---|---|
| **[Dispatch](https://github.com/sparklingneuronics/sparkling-skills)** · Optional plugin | The factory's second-opinion skill can send the same brief to Claude and Codex independently. Without Dispatch, a fresh Claude agent takes the second look. |
| **[Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design)** · Specialist skill | Layout and visual design for a specific mock or builder task. |
| **[Webapp Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing)** · Specialist skill | Browser checks of a running test application. |

The specialist pairings above have been reviewed at the instruction level. [Compatibility notes](COMPATIBILITY.md) describe what still needs a live check, including the planning overlap with Superpowers.

<details>
<summary><strong>Add Dispatch for Codex second opinions</strong></summary>

```text
/plugin marketplace add sparklingneuronics/sparkling-skills
/plugin install dispatch@sparkling-skills
```

Install the Codex CLI and sign in with `codex login`. Ask **“Get a second opinion on this decision.”** Relevant project context goes to OpenAI. [See Dispatch's recorded example](https://github.com/sparklingneuronics/sparkling-skills#readme).

</details>

> Use my frontend design skill on the host screen. Keep the approved booking rules. Show me two layouts before building.

[More pairing examples](examples/workflows/README.md) · [Try six checkout scenarios](skills/mock/example.html)

## Built with Sparkling Factory

| Project | What you can inspect |
|---|---|
| **Booking app trial** | [The shortened conversation](GUIDE.md), including four faults reviewers caught after the tests passed, and the overnight handover. |
| **Mobile marketplace** | [The case study](showcase/README.md) describes sustained development by one product owner, including project-reported run and code counts. The application and source logs are private. |

The trial guide is a narrative account. The marketplace figures come from the owner's accounting. Neither is a controlled comparison of productivity. See the [case study's counting notes](showcase/README.md#product-development).

## Before you delegate

The factory relies on model instructions and Claude Code permissions. Git worktrees share repository resources. Permission patterns cover common commands and can miss others. Protect important branches on your Git host. Usage varies with scope, models and review depth.

Optional Codex sends relevant files to OpenAI. Project records can include copies of documents you supply and can be committed. Check what may be shared before adding sensitive material.

[FAQ and troubleshooting](FAQ.md) · [Files, permissions and removal](REFERENCE.md#what-lands-in-your-project) · [Contribute a workflow](CONTRIBUTING.md) · [MIT license](LICENSE)

Independent project. Claude Code belongs to Anthropic and Codex to OpenAI.
