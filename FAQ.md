# First run and troubleshooting

[Home](README.md) · [Install](README.md#quick-start) · [Guide](GUIDE.md) · [Reference](REFERENCE.md)

| Symptom | First thing to check |
|---|---|
| Setup is missing | [Plugin installation and project folder](#getting-started) |
| The builder stopped | [Initial commit and permissions](#getting-started) |
| A screen check didn’t run | [Test URL and browser tool](#getting-started) |
| A shift paused | [Session, limits and last entry](#what-if-a-shift-stops) |
| Unsure what gets shared | [Provider and project records](#files-and-privacy) |

## Can I try it without installing anything?

[Try the table 9 decision here on GitHub](README.md#try-the-demo) or use the live prototypes below. Choose whether to undo a mistake immediately or seat another party first. [The guide](GUIDE.md#the-mock) connects both outcomes to the owner’s decisions and the implementation.

[Open the booking mock](https://sparklingneuronics.github.io/sparkling-factory/?path=C3&v=2) · [Open the checkout mock](https://sparklingneuronics.github.io/sparkling-factory/checkout.html?path=B1)

The booking prototype has nine paths and two host layouts. The separate checkout example has six paths and two layouts. Both use fictional data. The [full booking app](https://github.com/sparklingneuronics/sparkling-factory-booking-example#run-it) runs locally with Node and SQLite.

## Getting started

<details>
<summary><strong>Is this right for a small fix?</strong></summary>

Ask for the correction directly. A small wording change can go straight to a builder. A one-off script may not need a factory at all. The workflow is most useful when you revisit decisions, coordinate related changes or need another set of eyes.

</details>

<details>
<summary><strong>Why is setup missing?</strong></summary>

Run `claude --version` and check the [requirements](REFERENCE.md#install). Confirm the marketplace and the plugin were both installed. Restart Claude Code in the intended project folder. Run `/sparkling-factory:setup` once and `/sparkling-factory:start` in each new chat. If you upgraded from an earlier preview, check the [marketplace source](REFERENCE.md#install) and confirm Night Shift appears in the installed skills.

</details>

<details>
<summary><strong>Why did the builder or walker stop?</strong></summary>

A worktree needs an initial commit. Review the files setup proposes before committing. For UI checks the walker also needs a running app, its address and a working browser tool. Resolve the specific permission or missing prerequisite, then ask for the failed check again. A skipped check is still open.

</details>

## What if a shift stops?

1. **If the session is open**, read the outstanding prompt before granting a permission. Ask “What finished, what paused, and is the shift still within its limits?”
2. **If it closed**, run `/sparkling-factory:start`. Check the board (`docs/factory/board.md`), the latest file under `docs/factory/nights/` and the branches. A stopped process cannot write its own report.
3. **Check the remaining allowance.** Continuing a paused shift keeps the original limits. If it ended, approve the remaining work afresh. A second shift on the same day gets a new file, such as `2026-12-15-02.md`.

Keep the computer awake and the session open. [Compare a sample handover](examples/decision-log.md).

<details>
<summary><strong>How do I keep a shift small?</strong></summary>

> Work on BK-2 only. Stop by 23:00. Start at most three agents in total, one at a time. Leave the merge to me.

The shift reserves a final agent for checks. A job already running may finish after the cutoff. Usage depends on the work. “Dark mode” still works as a conversational request for unattended work. Use “dark colour theme” for appearance.

</details>

## Files and privacy

<details>
<summary><strong>What leaves my computer?</strong></summary>

Claude Code uses its configured provider. Optional Dispatch can send project context to OpenAI. Project records may include copies of source documents. Use approved test data and check the proposed changes before committing. [Read the limitations](REFERENCE.md#what-it-cant-do).

</details>

## How do I leave?

Keep any decisions, mocks and reports you want. Review the [setup footprint](REFERENCE.md#what-lands-in-your-project) and remove only the additions made for this project. Preserve unrelated settings and existing instructions. Remove the plugin through `/plugin`.

[Return to Quick start](README.md#quick-start) · [Check a pairing](COMPATIBILITY.md#check-a-combination-locally)
