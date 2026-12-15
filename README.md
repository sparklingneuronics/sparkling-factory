<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 640px)" srcset="assets/hero-still-mobile.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-still.svg">
  <source media="(max-width: 640px)" srcset="assets/hero-mobile.svg">
  <img src="assets/hero.svg" alt="Sparkling Factory. You decide. Agents build. Your AI software team inside Claude Code. Decide, mock, build, check, try and merge. Your feedback can take a working app back to a mock. Reviewers send bugs back to the builders. After an optional Night Shift, you review the Decision Log, try the update and approve the merge.">
</picture>

[![Claude Code plugin](assets/claude-code.svg)](#quick-start) [![Codex optional](assets/codex-optional.svg)](#your-skills-one-factory) [![MIT license](assets/license-mit.svg)](LICENSE) [![Release checks](https://github.com/sparklingneuronics/sparkling-factory/actions/workflows/release-checks.yml/badge.svg?branch=docs%2Fgraphical-launch)](https://github.com/sparklingneuronics/sparkling-factory/actions/workflows/release-checks.yml?query=branch%3Adocs%2Fgraphical-launch)

**Sparkling Factory is a lean, interactive AI software factory for Claude Code.** You decide how your product should work. Claude turns those decisions into briefs, coordinates builders and reviewers, and brings the running software back for you to try.

[Install](#quick-start) · [Why Sparkling Factory?](#why-sparkling-factory) · [How it works](#inside-the-factory) · [Try the demo](#try-the-demo) · [Plugins and skills](#your-skills-one-factory) · [Recipes](examples/workflows/README.md) · [Documentation](#documentation)

## Why Sparkling Factory?

**Keep the product decisions. Hand off the coordination.** Describe a new app, change an existing one or bring a bug you can reproduce. Work through one decision at a time in the same conversation.

<picture>
  <source media="(max-width: 640px)" srcset="assets/capabilities-mobile.svg">
  <img src="assets/capabilities.svg" alt="Claude challenges assumptions and offers second opinions. Try clickable mocks before committing to a design. Separate reviewers check new flows. Choose when to start Night Shift, add your own skills and keep project decisions in Git. Seven skills and four agents ship in one plugin.">
</picture>

Start with **Claude Code and Git**. There’s no separate orchestration service to run. Add a browser tool for screen checks and [specialist skills](#your-skills-one-factory) when you need them.

## How it’s different

In the [booking trial](GUIDE.md#from-the-mock-to-a-build), the tests passed. A separate review still caught **four problems**, including a lost allergy note after a connection dropped. The factory assigns that review when a new screen is ready, without waiting for you to ask.

<details>
<summary><strong>Compare direct prompting with Sparkling Factory</strong></summary>

You can ask for the same steps in an ordinary chat. The difference is which steps you have to remember and coordinate yourself.

| Task | With direct prompting | With Sparkling Factory |
|---|---|---|
| Decide what to build | Choose how to frame the discussion. | Claude challenges assumptions, researches consequential choices and logs your answers. |
| Validate a design | Request a prototype and specify what to try. | Try a clickable mock for a new flow, roles or layout choice. |
| Split the work | Assign tasks and coordinate file changes. | Builders get written briefs and separate Git worktrees. Independent jobs can run together. |
| Check the result | Specify who checks what and how to retry. | A separate reviewer tries new flows. A small wording fix can use the builder’s own checks. |
| Resume a project | Bring the next chat up to date. | `/sparkling-factory:start` reads decisions and open work from your repository. |
| Step away | Define scope, stopping rules and handover. | Optional Night Shift records limits, decisions and a morning handover. |
| Add a specialist | Coordinate the handoff yourself. | Give a design, testing or research skill a specific task within the approved plan. |
| Merge | Set your own approval process. | Try the result and approve the named merge separately. |

</details>

<details>
<summary>When does the full workflow help?</summary>

| What you ask for | What happens next |
|---|---|
| **New app** · “Build a podcast planner.” | Try scheduling an episode on a clickable calendar. Ask Claude to change how rescheduling works. |
| **New feature** · “Let people try our app without an account.” | Try a guest button on the welcome screen. Check the layout on your phone before approving the build. |
| **Bug fix** · “My draft disappears when I go offline.” | One agent investigates. A separate reviewer tries going offline and reconnecting after the fix. |

For a one-off script, a direct request may be enough. Small corrections can skip the mock.

</details>

## Inside the factory

<picture>
  <source media="(max-width: 640px)" srcset="assets/factory-flow-mobile.svg">
  <img src="assets/factory-flow.svg" alt="Decide with Claude and try a clickable mock. Your feedback can take you from the working app back to a revised mock. Once you approve the plan, agents build and independent reviewers check their work. Bugs go back for a fix and another check. Optional Night Shift can continue approved work while you’re away. Try the working app, then request changes or approve the merge.">
</picture>

Follow the **coral arrows** when something needs to change. You can return to a mock after trying the app. A reviewer can send a bug back for a fix and another check.

**Approving the plan starts the build.** You can stay in the conversation or start [Night Shift](#night-shift) for approved jobs. Either way, you try the working app and can ask for more changes. Merging into `main` takes a separate yes.

[Full workflow](REFERENCE.md#how-it-goes) · [Factory principles](WAY-OF-WORKING.md) · [Project files](REFERENCE.md#what-lands-in-your-project)

## Quick start

To install the **Sparkling Factory preview**, run these lines separately in Claude Code. You need Git and access to this repository. [Requirements and other install options](REFERENCE.md#install)

```text
/plugin marketplace add sparklingneuronics/sparkling-factory#docs/graphical-launch
/plugin install sparkling-factory@sparkling-factory
```

Run `/sparkling-factory:setup` once per project, then `/sparkling-factory:start` at the start of each chat. An empty folder works. Setup shows you the proposed files first.

**Try the delivery planner from the animation.** In an empty folder, start with this request.

> Mock a delivery planner with three drivers and six stops. Use fictional data. Let me try the routes before we build anything.

Here’s one way the conversation could go.

> **Claude** — The shortest route makes two deliveries late. Should we prioritise distance or promised times?
>
> **You** — Promised times. Show me which stops are late.
>
> **Claude** — Try the revised map. Each late stop shows how many minutes behind it is.
>
> **You** — That works. Show me the build plan.

Once you approve the plan, agents can build and check the app. Try it, then ask **“What if a driver calls in sick?”** to take the new problem back to a mock.

[Try the full delivery recipe](examples/workflows/README.md#plan-deliveries) · [Start with an existing project](examples/workflows/README.md#reproduce-a-lost-draft)

## Your skills. One factory.

<picture>
  <source media="(max-width: 640px)" srcset="assets/specialists-mobile.svg">
  <img src="assets/specialists.svg" alt="Example pairings. Frontend Design proposes two layouts, Webapp Testing reproduces a fault, Dispatch brings a Codex second opinion. You decide what ships.">
</picture>

> Use my frontend design skill to compare a map with a timeline. Show the same six stops in each. Make late deliveries easy to spot. Stop at the prototype.

| Bring your own | Give it one job |
|---|---|
| [Dispatch](https://github.com/sparklingneuronics/sparkling-skills) + Codex | Get an independent answer to the same brief. Without Dispatch, a fresh Claude agent takes the second look. |
| [Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Compare two layouts for the same task. |
| [Webapp Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) | Reproduce a bug in the browser and report the exact steps. |
| [Superpowers](https://github.com/obra/superpowers) | Finish brainstorming there, then bring the spec here for review. |
| Your own skill | Check the work against your design system or business rules. |

Dispatch is optional. The [pairing checks](COMPATIBILITY.md#what-the-release-checks-cover) verify that the plugins install together. Live delegation still needs testing. [Install a specialist](COMPATIBILITY.md#install-a-specialist) · [Try a pairing](examples/workflows/README.md)

<details>
<summary><strong>Add Dispatch for Codex second opinions</strong></summary>

```text
/plugin marketplace add sparklingneuronics/sparkling-skills
/plugin install dispatch@sparkling-skills
```

Install the Codex CLI, run `codex login` and ask **“Get a second opinion on this decision.”** Relevant context goes to OpenAI. [Watch the Dispatch example](https://github.com/sparklingneuronics/sparkling-skills#readme)

</details>

### Included skills

Run Setup and Start yourself. Claude selects the other skills as you work.

| You want to | Skill |
|---|---|
| Set up a project or resume work | [Setup](skills/setup/SKILL.md) · [Start](skills/start/SKILL.md) |
| Make a product decision | [Decide](skills/decide/SKILL.md) |
| Try a flow before building | [Mock](skills/mock/SKILL.md) |
| Assign a build | [Brief](skills/brief/SKILL.md) |
| Compare independent answers | [Second opinion](skills/second-opinion/SKILL.md) |
| Continue approved work while away | [Night Shift](skills/night-shift/SKILL.md) |

[Walker](agents/walker.md) tries the app. [Blind reviewer](agents/blind-reviewer.md) checks consequential changes. [Debug](agents/debug.md) finds causes. [Ops](agents/ops.md) handles previews and integration. Builders use Claude Code’s general-purpose agent.

## Night Shift

**Night Shift is optional.** Normally you stay in the conversation, try changes and steer the next step. If you want agents to keep working while you’re away, explicitly start a shift and tell Claude which approved jobs to continue.

> Start Night Shift on the approved route reassignment only. Test what happens when two deliveries overlap. Stop by 7 am. Use at most four agents in total, two at once. Leave overtime decisions and the merge for me.

<picture>
  <source media="(max-width: 640px)" srcset="assets/shift-timeline-mobile.svg">
  <img src="assets/shift-timeline.svg" alt="Illustrative shift. You approve the work, agents build it, a reviewer finds a fault, a fresh reviewer checks the fix and the factory leaves a report.">
</picture>

The **Shift Plan** records your limits. The **Decision Log** explains reversible choices. The **Morning Report** tells you which branch to try, what passed, what remains unverified and what needs your decision. Merges, pushes, real payments and customer messages wait.

Keep Claude Code open and the computer awake. A permission prompt or usage limit can pause work. [See a sample handover](examples/decision-log.md) · [How to resume](FAQ.md#what-if-a-shift-stops)

## Try the demo

**Example project · Restaurant app.** In this simulation, try the host’s screen, ask for a change and see how your feedback becomes a test.

Friday evening. Lina booked table 08 for four at 19:30. You meant to release the table next to hers.

<details>
<summary><strong>Release table 08</strong> · Try the mistake here on GitHub</summary>

**Table 08 · Available**<br>
Lina’s booking has vanished. The owner spots the missing Undo button while the app is still a prototype.

<details>
<summary><strong>Add Undo and try the same tap again</strong></summary>

**Table 08 · Available**<br>
This time you can bring the booking back.

<details>
<summary><strong>Undo release</strong></summary>

**Restored · Lina · 4 guests · 19:30**<br>
Now the builder knows what Undo must restore. A separate reviewer can reload the app and check all three details.

**Your next decision** · Can hosts take bookings by phone?

<details>
<summary>Allow phone bookings</summary>

**Next mock** · A guest books the last table online while the host takes a call. Show the host that the table is gone before they confirm it.

</details>

<details>
<summary>Keep online bookings only</summary>

**Next check** · Confirm the host can manage existing bookings without a phone entry form. No new screen to build.

</details>

</details>
</details>
</details>

![Illustrated example of the host losing a booking, requesting Undo, restoring the reservation and leaving approved fixes for Night Shift.](assets/booking.gif)

*Illustration based on the trial.* [Full interactive walkthrough](FAQ.md#can-i-try-it-without-installing-anything) · [Browser recording](RELEASE.md#browser-recording)

<details>
<summary><strong>The tests passed. Reviewers still found four problems in this app.</strong></summary>

<picture>
  <source media="(max-width: 640px)" srcset="assets/review-mobile.svg">
  <img src="assets/review.svg" alt="In the booking trial a dropped connection erased an allergy note, the app promised an occupied table, cancellations disappeared without notice and the host saw no one waiting while guests were overdue.">
</picture>

[Read the original exchange](GUIDE.md#from-the-mock-to-a-build) · [See the morning report](GUIDE.md#night-shift)

</details>

## Built with Sparkling Factory

- [Mobile marketplace](showcase/README.md) shows how one owner used the factory over a longer project. The owner reports the figures. The source and logs are private.
- [Booking app trial](GUIDE.md) follows one project from the first conversation to an overnight handover.

## Before you delegate

Agents follow instructions within Claude Code permissions. Worktrees share repository resources. Protect important branches. Usage varies with scope and review depth. Project records can include documents you supply. Check what may be committed or shared with optional providers.

## Documentation

| I want to… | Start here |
|---|---|
| Follow a project from the first question to a merge | [Illustrated guide](GUIDE.md) · [Eight recipes](examples/workflows/README.md) |
| Understand the decisions behind the workflow | [18 principles](WAY-OF-WORKING.md) · [Morning handover](examples/decision-log.md) |
| Install, extend or troubleshoot | [Reference](REFERENCE.md) · [Skill pairings](COMPATIBILITY.md) · [FAQ](FAQ.md) |
| Contribute or verify a release | [Contributing](CONTRIBUTING.md) · [Release checks](RELEASE.md) · [MIT license](LICENSE) |

Independent project. Claude Code belongs to Anthropic and Codex to OpenAI.
