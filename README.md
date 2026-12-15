<picture>
  <source media="(max-width: 640px)" srcset="assets/hero-mobile.svg">
  <img src="assets/hero.svg" alt="Sparkling Factory. You decide. Agents build. A lean dark software factory for Claude Code.">
</picture>

[![Claude Code plugin](assets/claude-code.svg)](#quick-start) [![Codex optional](assets/codex-optional.svg)](#your-skills-one-factory) [![MIT license](assets/license-mit.svg)](LICENSE) [![Release checks](https://github.com/sparklingneuronics/sparkling-factory/actions/workflows/release-checks.yml/badge.svg?branch=docs%2Fgraphical-launch)](https://github.com/sparklingneuronics/sparkling-factory/actions/workflows/release-checks.yml?query=branch%3Adocs%2Fgraphical-launch)

**Sparkling Factory is a dark software factory for one.** Try a clickable mock before you commit to building the app. Once you approve the work, agents build it in Claude Code and separate reviewers check it.

Leave the approved fixes to **Night Shift**. In the morning, see what you can try, what still needs checking and which decisions are yours.

[Try the demo](#try-the-demo) · [Install](#quick-start) · [Night Shift](#night-shift) · [Plugins and skills](#your-skills-one-factory) · [Guide](GUIDE.md)

## Try the demo

Friday evening. Lina booked table 08 for four at 19:30. You meant to release the table next to hers.

<details>
<summary><strong>Release table 08</strong> · Try the mistake here on GitHub</summary>

**Table 08 · Available**<br>
Lina’s booking has vanished. In the [booking trial](GUIDE.md#the-mock), the owner caught this in the mock and asked for a way back.

<details>
<summary><strong>Add Undo and try the same tap again</strong></summary>

**Table 08 · Available**<br>
This time you can bring the booking back.

<details>
<summary><strong>Undo release</strong></summary>

**Restored · Lina · 4 guests · 19:30**<br>
Now the builder knows what Undo must restore. A separate reviewer can reload the app and check all three details.

**The next morning** · The shift leaves one question for you. Can hosts take bookings by phone?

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

*Illustration based on the trial.* For the full eight-step walkthrough, [download the HTML](docs/index.html) with **Download raw file** and open it locally. Try both answers to the morning question and compare the next brief.

## Quick start

In Claude Code, run these lines separately to install the **Night Shift preview** from this branch. You need repository access, Git and Claude Code. [Requirements and other install options](REFERENCE.md#install)

```text
/plugin marketplace add sparklingneuronics/sparkling-factory#docs/graphical-launch
/plugin install sparkling-factory@sparkling-factory
```

Run `/sparkling-factory:setup` once per project, then `/sparkling-factory:start` at the start of each chat. An empty folder works. Setup shows you the proposed files first.

> Guests book on a phone. The host sees tonight’s tables on a laptop. Show me what happens if the host releases the wrong table. Stop after the mock.

Open the HTML mock and press **Next**. Tell Claude what feels wrong. Say **build it** when you're ready.

## The tests passed. Reviewers found four problems.

<picture>
  <source media="(max-width: 640px)" srcset="assets/review-mobile.svg">
  <img src="assets/review.svg" alt="In the booking trial a dropped connection erased an allergy note, the app promised an occupied table, cancellations disappeared without notice and the host saw no one waiting while guests were overdue.">
</picture>

[Read the original exchange](GUIDE.md#from-the-mock-to-a-build). A separate agent walks through the product as a user would. Changes involving money, data or privacy also get a blind review.

## Night Shift

> Start Night Shift on the approved booking fixes. Stop by 7 am. Start at most eight agents in total, two at once. Leave the merge for me.

<picture>
  <source media="(max-width: 640px)" srcset="assets/night-shift-mobile.svg">
  <img src="assets/night-shift.svg" alt="Example shift from approval through build, review and recheck. The booking trial ended at 05:37 with 213 tests passing, six decisions logged and zero merges overnight. Should hosts be able to enter phone bookings?">
</picture>

The times above illustrate a shift. In the [booking trial](GUIDE.md#night-shift), the report arrived at 05:37. The owner could try Undo for arrivals on `night-days`. Phone bookings still needed a decision.

The **Shift Plan** sets the limits. The **Decision Log** explains reversible choices. The **Morning Report** tells you what to try. Merges, pushes, real payments and customer messages wait. [See a complete example](examples/decision-log.md)

Keep Claude Code open and the computer awake. A permission prompt or usage limit can pause work. [How to resume](FAQ.md#what-if-a-shift-stops)

## How it stays lean

<picture>
  <source media="(max-width: 640px)" srcset="assets/workflow-mobile.svg">
  <img src="assets/two-modes.svg" alt="Decide with a mock, build on separate branches, check with separate reviewers, then approve the merge. Night Shift covers building and checking.">
</picture>

A wording fix can go straight to a builder. A risky change gets extra checks. You set the agent limits. Claude Code, Git worktrees and files in your project keep the work organised without a separate service.

[Operating principles](WAY-OF-WORKING.md) · [Complete workflow](REFERENCE.md#how-it-goes)

## Your skills. One factory.

<picture>
  <source media="(max-width: 640px)" srcset="assets/specialists-mobile.svg">
  <img src="assets/specialists.svg" alt="Example pairings. Frontend Design proposes two layouts, Webapp Testing reproduces a fault, Dispatch brings a Codex second opinion. You decide what ships.">
</picture>

> Use my frontend design skill to show two ways to undo a release. Keep the booking rules. Stop at the mock.

| Bring your own | Give it one job |
|---|---|
| [Dispatch](https://github.com/sparklingneuronics/sparkling-skills) + Codex | Get an independent answer to the same brief. Without Dispatch, a fresh Claude agent takes the second look. |
| [Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Compare two ways to offer Undo. |
| [Webapp Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) | Release, undo, reload and verify all three booking details. |
| [Superpowers](https://github.com/obra/superpowers) | Finish brainstorming there, then bring the spec here for review. |
| Your own skill | Supply a domain rule or check, such as a restaurant’s late-arrival policy. |

The second-opinion skill supports Dispatch. The other pairings are suggestions. [Compatibility and verification](COMPATIBILITY.md) · [Copy a sample request](examples/workflows/README.md)

<details>
<summary><strong>Add Dispatch for Codex second opinions</strong></summary>

```text
/plugin marketplace add sparklingneuronics/sparkling-skills
/plugin install dispatch@sparkling-skills
```

Install the Codex CLI, run `codex login` and ask **“Get a second opinion on this decision.”** Relevant context goes to OpenAI. [Watch the Dispatch example](https://github.com/sparklingneuronics/sparkling-skills#readme)

</details>

## Included skills

**Seven skills and four agents** come in [one plugin](.claude-plugin/plugin.json). After setup and start, describe what you want in your own words.

| You want to | Skill |
|---|---|
| Initialise a project or resume work | [Setup](skills/setup/SKILL.md) · [Start](skills/start/SKILL.md) |
| Make a product decision | [Decide](skills/decide/SKILL.md) |
| Try a flow before building | [Mock](skills/mock/SKILL.md) |
| Assign a build | [Brief](skills/brief/SKILL.md) |
| Compare independent answers | [Second opinion](skills/second-opinion/SKILL.md) |
| Continue approved work while away | [Night Shift](skills/night-shift/SKILL.md) |

[Walker](agents/walker.md) tries the app. [Blind reviewer](agents/blind-reviewer.md) checks consequential changes. [Debug](agents/debug.md) finds causes. [Ops](agents/ops.md) handles previews and integration. Builders use Claude Code’s general-purpose agent.

## Built with Sparkling Factory

- [Booking app trial](GUIDE.md) follows the owner’s conversation from the first mock to the morning handover.
- [Mobile marketplace](showcase/README.md) covers sustained work by one product owner. The application and logs are private. The owner reports project scale without a productivity benchmark.

## Before you delegate

Agents follow instructions within Claude Code permissions. Worktrees share repository resources. Protect important branches. Usage varies with scope and review depth. Project records can include documents you supply. Check what may be committed or shared with optional providers.

[FAQ](FAQ.md) · [Files and permissions](REFERENCE.md#what-lands-in-your-project) · [Contribute](CONTRIBUTING.md) · [Release checks](RELEASE.md) · [MIT license](LICENSE)

Independent project. Claude Code belongs to Anthropic and Codex to OpenAI.
