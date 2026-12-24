<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 640px)" srcset="assets/hero-still-mobile.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-still.svg">
  <source media="(max-width: 640px)" srcset="assets/hero-mobile.svg">
  <img src="assets/hero.svg" alt="Sparkling Factory. You decide. Agents build. Your AI software team inside Claude Code. Decide, mock, build, check, try and merge. Your feedback can take a working app back to a mock. Reviewers send bugs back to the builders. After an optional Night Shift, you review the Decision Log, try the update and approve the merge.">
</picture>

[![Claude Code plugin](assets/claude-code.svg)](#quick-start) [![Codex optional](assets/codex-optional.svg)](#your-skills-one-factory) [![MIT license](assets/license-mit.svg)](LICENSE) [![Release checks](https://github.com/sparklingneuronics/sparkling-factory/actions/workflows/release-checks.yml/badge.svg?branch=main)](https://github.com/sparklingneuronics/sparkling-factory/actions/workflows/release-checks.yml?query=branch%3Amain)

**Sparkling Factory is a lean, interactive AI software factory for Claude Code.** You decide how your product should work. Claude turns those decisions into briefs, coordinates builders and reviewers, and brings the running software back for you to try.

[Install](#quick-start) · [Why Sparkling Factory?](#why-sparkling-factory) · [How it works](#inside-the-factory) · [Try the live mock](https://sparklingneuronics.github.io/sparkling-factory/?path=C3&v=2) · [The story behind it](#try-the-demo) · [Plugins and skills](#your-skills-one-factory) · [Recipes](examples/workflows/README.md) · [Documentation](#documentation)

## Why Sparkling Factory?

**Keep the product decisions. Hand off the coordination.** Describe a new app, change an existing one or bring a bug you can reproduce. Work through one decision at a time in the same conversation.

<picture>
  <source media="(max-width: 640px)" srcset="assets/capabilities-mobile.svg">
  <img src="assets/capabilities.svg" alt="Claude challenges assumptions and offers second opinions. Try clickable mocks before committing to a design. Separate reviewers check new flows. Choose when to start Night Shift, add your own skills and keep project decisions in Git. Seven skills and four agents ship in one plugin.">
</picture>

Start with **Claude Code and Git**. There’s no separate orchestration service to run. Add a browser tool for screen checks and [specialist skills](#your-skills-one-factory) when you need them.

## How it’s different

In the [restaurant booking project](https://github.com/sparklingneuronics/sparkling-factory-booking-example), the owner spotted a risk in a mock. What if a busy host gave away the wrong table? The team added **Undo**. Later, a reviewer tried the working app after another party took the table. Undo had disappeared, and the host couldn’t tell why.

The [job journal](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/journal/night-days.md#the-last-two-repairs-from-the-try-out) records the fix. A [regression test](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/test/host-screens.test.ts#L232-L240) now checks the explanation. You can trace one product decision from a prototype to a check that protects it.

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
| Step away | Define scope, stopping rules and handover. | Optional Night Shift works within your limits, prepares the merge and hands over in the morning. |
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

Run these two commands separately in Claude Code to install the **Sparkling Factory preview** from `main`. You’ll need Git. [Requirements and other install options](REFERENCE.md#install)

```text
/plugin marketplace add sparklingneuronics/sparkling-factory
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
| Set up a project or resume work | [Setup](plugins/sparkling-factory/skills/setup/SKILL.md) · [Start](plugins/sparkling-factory/skills/start/SKILL.md) |
| Make a product decision | [Decide](plugins/sparkling-factory/skills/decide/SKILL.md) |
| Try a flow before building | [Mock](plugins/sparkling-factory/skills/mock/SKILL.md) |
| Assign a build | [Brief](plugins/sparkling-factory/skills/brief/SKILL.md) |
| Compare independent answers | [Second opinion](plugins/sparkling-factory/skills/second-opinion/SKILL.md) |
| Continue approved work and get it ready to merge | [Night Shift](plugins/sparkling-factory/skills/night-shift/SKILL.md) |

[Walker](plugins/sparkling-factory/agents/walker.md) tries the app. [Blind reviewer](plugins/sparkling-factory/agents/blind-reviewer.md) checks consequential changes. [Debug](plugins/sparkling-factory/agents/debug.md) finds causes. [Ops](plugins/sparkling-factory/agents/ops.md) handles previews and integration. Builders use Claude Code’s general-purpose agent.

## Night Shift

**Night Shift is optional.** Normally you stay in the conversation, try changes and steer the next step. If you want agents to keep working while you’re away, explicitly start a shift and tell Claude which approved jobs to continue.

> Start Night Shift on the approved route reassignment only. Test what happens when two deliveries overlap. Stop by 7 am. Use at most four agents in total, two at once. Leave overtime decisions and the merge for me.

<picture>
  <source media="(max-width: 640px)" srcset="assets/shift-timeline-mobile.svg">
  <img src="assets/shift-timeline.svg" alt="Illustrative shift. You approve the work, agents build it, a reviewer finds a fault, a fresh reviewer checks the fix and the factory leaves a report.">
</picture>

The **Shift Plan** records your limits. The **Decision Log** explains reversible choices. The **Morning Report** tells you which branch to try, what passed, what remains unverified and what needs your decision.

**In the morning, one yes is enough.** During the night the finished jobs of a feature are joined on its own branch and the merge is prepared, with its checks and the list of files. Try the result and say yes. Each job’s own branch stays until then, so you can go back to one. Want them apart from the start? Say **“keep the branches separate”**, for one night or as a line in your project’s rules. Until then `main` stays as you left it. Pushes, real payments and customer messages wait too.

Keep Claude Code open and the computer awake. A permission prompt or usage limit can pause work. [See a sample handover](examples/decision-log.md) · [How to resume](FAQ.md#what-if-a-shift-stops)

## Try the demo

**It’s 20:15. Daniel’s party of four is 15 minutes late.** You meant to hold table 9, but you tapped **Give away**. Can you get it back?

[Try Give away → Undo](https://sparklingneuronics.github.io/sparkling-factory/?path=C3&v=2) · [Seat another party first](https://sparklingneuronics.github.io/sparkling-factory/?path=C2&step=2&v=2)

<picture>
  <source media="(max-width: 640px)" srcset="assets/guide-undo-mobile.svg">
  <img src="assets/guide-undo.svg" alt="In C2, Priya’s party takes table 9 and Undo disappears. In C3, Undo restores Daniel’s booking for four at 20:00.">
</picture>

<details>
<summary><strong>Undo immediately</strong> · C3</summary>

**Table 9 is Daniel’s again.** The original time and party size are intact. He’s still 15 minutes late. At 20:18, he arrives and the host can mark him **Arrived**.

</details>

<details>
<summary><strong>Seat Priya’s party first</strong> · C2</summary>

**Priya keeps table 9.** Undo is gone. Daniel turns up at 20:34 and the host finds table 10 for him. Nobody has to move.

</details>

These are two of nine paths in the [original prototype spec](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/mocks/booking/spec.md#paths). The restaurant and guests are fictional. The [application, tests and decision history](https://github.com/sparklingneuronics/sparkling-factory-booking-example) are from the project built with Sparkling Factory.

[Follow this decision through the factory](GUIDE.md) · [Read the Night Shift log](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/nights/2026-12-14.md) · [See what remains open](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/backlog.md)

## Built with Sparkling Factory

- [Mobile marketplace](showcase/README.md) shows how one owner used the factory over a longer project. The owner reports the figures. The source and logs are private.
- [Restaurant booking app](https://github.com/sparklingneuronics/sparkling-factory-booking-example) includes the [design decisions](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/decisions.md), [build plan](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/plans/booking.md), tests and [overnight handover](GUIDE.md#night-shift).

## Before you delegate

Agents follow instructions within Claude Code permissions. Worktrees share repository resources. Protect important branches. Usage varies with scope and review depth. Project records can include documents you supply. Check what may be committed or shared with optional providers.

## Documentation

| I want to… | Start here |
|---|---|
| Follow a project from the first question to a merge | [Illustrated guide](GUIDE.md) · [Eight recipes](examples/workflows/README.md) |
| Understand the decisions behind the workflow | [19 principles](WAY-OF-WORKING.md) · [Morning handover](examples/decision-log.md) |
| Install, extend or troubleshoot | [Reference](REFERENCE.md) · [Skill pairings](COMPATIBILITY.md) · [FAQ](FAQ.md) |
| Contribute or verify a release | [Contributing](CONTRIBUTING.md) · [Release checks](RELEASE.md) · [MIT license](LICENSE) |

Independent project. Claude Code belongs to Anthropic and Codex to OpenAI.
