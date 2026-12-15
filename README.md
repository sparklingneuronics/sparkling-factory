<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 640px)" srcset="assets/hero-still-mobile.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-still.svg">
  <source media="(max-width: 640px)" srcset="assets/hero-mobile.svg">
  <img src="assets/hero.svg" alt="Sparkling Factory. You decide. Agents build. Your AI software team inside Claude Code. In this example, you refine a delivery planner with Claude. Agents build and check it. You try a second mock for driver absences and start Night Shift. In the morning, you review the Decision Log, decline overtime, try the update and approve the merge.">
</picture>

[![Claude Code plugin](assets/claude-code.svg)](#quick-start) [![Codex optional](assets/codex-optional.svg)](#your-skills-one-factory) [![MIT license](assets/license-mit.svg)](LICENSE) [![Release checks](https://github.com/sparklingneuronics/sparkling-factory/actions/workflows/release-checks.yml/badge.svg?branch=docs%2Fgraphical-launch)](https://github.com/sparklingneuronics/sparkling-factory/actions/workflows/release-checks.yml?query=branch%3Adocs%2Fgraphical-launch)

**Sparkling Factory is an interactive Claude Code plugin for people building software on their own.** Start a new app or improve an existing one. You work with Claude in one conversation, from the first product decision to the final review.

Describe what you want. Claude asks one question at a time and makes a **clickable mock** you can try in a browser. Ask for changes, try the revision and approve the plan when you’re ready. Agents write the code and independent reviewers check it. **You try the working software and decide whether to merge.**

[How it works](#inside-the-factory) · [Install](#quick-start) · [Try the demo](#try-the-demo) · [Plugins and skills](#your-skills-one-factory) · [Optional Night Shift](#night-shift)

## Why Sparkling Factory?

You guide the product without managing each agent. Sparkling Factory keeps track of what you agreed, assigns each job and brings the result back for you to try.

| What you ask for | What happens next |
|---|---|
| **New app** · “Build a podcast planner.” | Try scheduling an episode on a clickable calendar. Ask Claude to change how rescheduling works. |
| **New feature** · “Let people try our app without an account.” | Try a guest button on the welcome screen. Check the layout on your phone before approving the build. |
| **Bug fix** · “My draft disappears when I go offline.” | One agent investigates. A separate reviewer tries going offline and reconnecting after the fix. |

## Inside the factory

<picture>
  <source media="(max-width: 640px)" srcset="assets/factory-flow-mobile.svg">
  <img src="assets/factory-flow.svg" alt="Decide with Claude and try a clickable mock. Your feedback shapes the next revision. Once you approve the plan, agents build and independent reviewers check their work. Bugs go back for a fix and another check. Optional Night Shift can continue approved work while you’re away. Try the working app, then request changes or approve the merge.">
</picture>

The **coral arrows** show two ways the work can go back. In the delivery planner above, you ask what happens when a driver calls in sick. Claude shows you a revised mock that reassigns stops. Later, a reviewer spots two deliveries scheduled at the same time and sends the problem back for a fix and another check.

**Approving the plan starts the build.** You can stay in the conversation or start [Night Shift](#night-shift) for approved jobs. Either way, you try the working app and can ask for more changes. Merging into `main` takes a separate yes.

**How it stays lean**

- Small fixes can skip the mock. Parallel jobs use separate Git worktrees. You set the agent limits.
- Decisions, briefs and open questions stay in readable files for the next chat.
- Claude Code runs the workflow without a separate service. Codex and specialist skills are optional.

[Full workflow](REFERENCE.md#how-it-goes) · [Operating principles](WAY-OF-WORKING.md) · [Project files](REFERENCE.md#what-lands-in-your-project)

## Quick start

To install the **Sparkling Factory preview**, run these lines separately in Claude Code. You need Git and access to this repository. [Requirements and other install options](REFERENCE.md#install)

```text
/plugin marketplace add sparklingneuronics/sparkling-factory#docs/graphical-launch
/plugin install sparkling-factory@sparkling-factory
```

Run `/sparkling-factory:setup` once per project, then `/sparkling-factory:start` at the start of each chat. An empty folder works. Setup shows you the proposed files first.

Here’s how the guest access example might sound.

> **You** — Add a “Try as guest” button to our welcome screen. Can I try it first?
>
> **Claude** — Phone or desktop?
>
> **You** — Show me both.
>
> **Claude** — Here’s a clickable mock. Try entering as a guest.
>
> **You** — I almost missed the button. Make it stand out.
>
> **Claude** — I’ve made it solid blue on both screens. Try it again.
>
> **You** — Looks good. Build it and have another agent check both layouts.

## Your skills. One factory.

<picture>
  <source media="(max-width: 640px)" srcset="assets/specialists-mobile.svg">
  <img src="assets/specialists.svg" alt="Example pairings. Frontend Design proposes two layouts, Webapp Testing reproduces a fault, Dispatch brings a Codex second opinion. You decide what ships.">
</picture>

> Use my frontend design skill to show two layouts for the welcome screen. Keep sign-in easy to find. Stop at the prototype.

| Bring your own | Give it one job |
|---|---|
| [Dispatch](https://github.com/sparklingneuronics/sparkling-skills) + Codex | Get an independent answer to the same brief. Without Dispatch, a fresh Claude agent takes the second look. |
| [Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Compare two layouts for the same task. |
| [Webapp Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) | Reproduce a bug in the browser and report the exact steps. |
| [Superpowers](https://github.com/obra/superpowers) | Finish brainstorming there, then bring the spec here for review. |
| Your own skill | Check the work against your design system or business rules. |

Dispatch is optional. We [verified installation together](COMPATIBILITY.md#what-the-release-checks-cover). The sample workflows still need live testing. [Try a pairing](examples/workflows/README.md)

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

## Night Shift

**Night Shift is optional.** Normally you stay in the conversation, try changes and steer the next step. If you want agents to keep working while you’re away, explicitly start a shift and tell Claude which approved jobs to continue.

> Start Night Shift on the approved button fix only. Check that it fits on narrow phones. Stop by 7 am. Use at most four agents in total, two at once. Leave the merge for me.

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

[FAQ](FAQ.md) · [Files and permissions](REFERENCE.md#what-lands-in-your-project) · [Contribute](CONTRIBUTING.md) · [Release checks](RELEASE.md) · [MIT license](LICENSE)

Independent project. Claude Code belongs to Anthropic and Codex to OpenAI.
