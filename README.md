<picture>
  <source media="(max-width: 640px)" srcset="assets/hero-mobile.svg">
  <img src="assets/hero.svg" alt="Sparkling Factory. You decide. Agents build. Your AI software team inside Claude Code.">
</picture>

[![Claude Code plugin](assets/claude-code.svg)](#quick-start) [![Codex optional](assets/codex-optional.svg)](#your-skills-one-factory) [![MIT license](assets/license-mit.svg)](LICENSE) [![Release checks](https://github.com/sparklingneuronics/sparkling-factory/actions/workflows/release-checks.yml/badge.svg?branch=docs%2Fgraphical-launch)](https://github.com/sparklingneuronics/sparkling-factory/actions/workflows/release-checks.yml?query=branch%3Adocs%2Fgraphical-launch)

**Sparkling Factory is a lightweight Claude Code plugin that coordinates a team of AI agents for you.** Use it to build a new app from an idea or improve software you already have.

Describe a feature in plain language. Claude helps you decide how it should work and makes a clickable prototype. Once you approve the plan, agents build it and separate reviewers check it. **You try the result and decide what ships.**

[Inside the factory](#inside-the-factory) · [Install](#quick-start) · [Night Shift](#night-shift) · [Plugins and skills](#your-skills-one-factory) · [Try the demo](#try-the-demo)

## Why Sparkling Factory?

When you’re building a product on your own, you can make the decisions without managing every agent. The factory keeps track of what you agreed, who is working on it and what still needs checking.

| What you ask for | How the factory helps |
|---|---|
| **New app** · “Build a podcast planner.” | You try creating and scheduling an episode in a prototype before anyone builds the app. |
| **New feature** · “Add an export button to our dashboard.” | Claude checks the project rules, clarifies what to export and gives a builder a separate workspace. |
| **Bug fix** · “My draft disappears when I go offline.” | One agent finds the cause. Another checks that the fixed app keeps the draft after you reconnect. |

## Inside the factory

<picture>
  <source media="(max-width: 640px)" srcset="assets/factory-flow-mobile.svg">
  <img src="assets/factory-flow.svg" alt="You describe an idea in Claude Code. Your skills and project notes inform decisions. You try the prototype and approve the plan. Builders and separate reviewers repeat fixes and checks, optionally on Night Shift. You try the result and decide whether to merge.">
</picture>

A reviewer can send a fault back for a fix and another check. Builders can work in parallel in separate Git worktrees. **Night Shift** can keep that loop running while you’re away. Merges into your main branch wait for your approval.

**How it stays lean**

- Small fixes can skip the prototype. You set the agent limits.
- Decisions, briefs and open questions stay in readable files for the next chat.
- The factory runs inside Claude Code. Codex and specialist skills are optional.

[Full workflow](REFERENCE.md#how-it-goes) · [Operating principles](WAY-OF-WORKING.md) · [Project files](REFERENCE.md#what-lands-in-your-project)

## Quick start

To install the **Sparkling Factory preview**, run these lines separately in Claude Code. You need Git and access to this repository. [Requirements and other install options](REFERENCE.md#install)

```text
/plugin marketplace add sparklingneuronics/sparkling-factory#docs/graphical-launch
/plugin install sparkling-factory@sparkling-factory
```

Run `/sparkling-factory:setup` once per project, then `/sparkling-factory:start` at the start of each chat. An empty folder works. Setup shows you the proposed files first.

For example, here’s how you might add a feature to an existing app.

> **You** — Add an export button to the reports page.
>
> **Claude** — When someone filters the report, should the export include every row or just the filtered results?
>
> **You** — Just the filtered results. Show me the screen first.
>
> **Claude** — Here’s a clickable prototype. Try changing the filter before exporting.
>
> **You** — Build it. Have someone else check the exported file. Leave the merge to me.

## Night Shift

A *dark software factory* can keep working without someone watching each step. With Night Shift, you choose the jobs, the agent limits and the stopping point.

> Start Night Shift on the approved fixes. Stop by 7 am. Start at most eight agents in total, two at once. Leave the merge for me.

<picture>
  <source media="(max-width: 640px)" srcset="assets/shift-timeline-mobile.svg">
  <img src="assets/shift-timeline.svg" alt="Illustrative shift. You approve the work, agents build it, a reviewer finds a fault, a fresh reviewer checks the fix and the factory leaves a report.">
</picture>

The **Shift Plan** records your limits. The **Decision Log** explains reversible choices. The **Morning Report** tells you which branch to try, what passed, what remains unverified and what needs your decision. Merges, pushes, real payments and customer messages wait.

Keep Claude Code open and the computer awake. A permission prompt or usage limit can pause work. [See a sample handover](examples/decision-log.md) · [How to resume](FAQ.md#what-if-a-shift-stops)

## Your skills. One factory.

<picture>
  <source media="(max-width: 640px)" srcset="assets/specialists-mobile.svg">
  <img src="assets/specialists.svg" alt="Example pairings. Frontend Design proposes two layouts, Webapp Testing reproduces a fault, Dispatch brings a Codex second opinion. You decide what ships.">
</picture>

> Use my frontend design skill to show two layouts for the dashboard. Keep the existing filters. Stop at the prototype.

| Bring your own | Give it one job |
|---|---|
| [Dispatch](https://github.com/sparklingneuronics/sparkling-skills) + Codex | Get an independent answer to the same brief. Without Dispatch, a fresh Claude agent takes the second look. |
| [Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Compare two layouts for the same task. |
| [Webapp Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) | Reproduce a bug in the browser and report the exact steps. |
| [Superpowers](https://github.com/obra/superpowers) | Finish brainstorming there, then bring the spec here for review. |
| Your own skill | Check the work against your design system or business rules. |

The second-opinion skill supports Dispatch. [All four plugins installed together](COMPATIBILITY.md#what-the-release-checks-cover). Live workflows still need checking. [Copy a sample request](examples/workflows/README.md)

<details>
<summary><strong>Add Dispatch for Codex second opinions</strong></summary>

```text
/plugin marketplace add sparklingneuronics/sparkling-skills
/plugin install dispatch@sparkling-skills
```

Install the Codex CLI, run `codex login` and ask **“Get a second opinion on this decision.”** Relevant context goes to OpenAI. [Watch the Dispatch example](https://github.com/sparklingneuronics/sparkling-skills#readme)

</details>

## Included skills

**Seven skills and four agents** come in [one plugin](.claude-plugin/plugin.json). Claude selects them as you work.

| You want to | Skill |
|---|---|
| Set up a project or resume work | [Setup](skills/setup/SKILL.md) · [Start](skills/start/SKILL.md) |
| Make a product decision | [Decide](skills/decide/SKILL.md) |
| Try a flow before building | [Mock](skills/mock/SKILL.md) |
| Assign a build | [Brief](skills/brief/SKILL.md) |
| Compare independent answers | [Second opinion](skills/second-opinion/SKILL.md) |
| Continue approved work while away | [Night Shift](skills/night-shift/SKILL.md) |

[Walker](agents/walker.md) tries the app. [Blind reviewer](agents/blind-reviewer.md) checks consequential changes. [Debug](agents/debug.md) finds causes. [Ops](agents/ops.md) handles previews and integration. Builders use Claude Code’s general-purpose agent.

## Try the demo

**From a prototype to a test.** In this short simulation you’re reviewing a restaurant app. Try a mistake, ask for a change and see what the reviewer should check.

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

**The next morning** · Night Shift leaves a product decision for you. Can hosts take bookings by phone?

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

[FAQ](FAQ.md) · [Files and permissions](REFERENCE.md#what-lands-in-your-project) · [Contribute](CONTRIBUTING.md) · [Release checks](RELEASE.md) · [MIT license](LICENSE)

Independent project. Claude Code belongs to Anthropic and Codex to OpenAI.
