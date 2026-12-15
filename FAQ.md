# First run and troubleshooting

[Start here](README.md#quick-start) · [Full reference](REFERENCE.md)

## Can I try it without installing anything?

Start with [Release table 08](README.md#try-the-demo) right in the README. Expand **Undo release** and try both answers about phone bookings. For the full walkthrough, open [the booking walkthrough](docs/index.html) on GitHub, click **Download raw file**, then open the downloaded HTML in a browser. Try releasing table 08 twice. The revised mock lets you restore the original reservation. Choose **Build and review together** to stay in the conversation. Go back and choose **Preview Night Shift** to compare the optional handover. The separate [checkout mock](skills/mock/example.html) has six paths, two layouts and a phone view. Both use fictional data.

## Is this right for a small fix?

Ask for the correction directly. A small wording change can go straight to a builder. A one-off script may not need a factory at all. The workflow is most useful when you revisit decisions, coordinate related changes or need another set of eyes.

## Why is setup missing?

Run `claude --version` and check the [requirements](REFERENCE.md#install). Confirm the marketplace and the plugin were both installed. Restart Claude Code in the intended project folder. Run `/sparkling-factory:setup` once and `/sparkling-factory:start` in each new chat. For the preview, check the [marketplace source](REFERENCE.md#install) and confirm Night Shift appears in the installed skills.

## Why did the builder or walker stop?

A worktree needs an initial commit. Review the files setup proposes before committing. For UI checks the walker also needs a running app, its address and a working browser tool. Resolve the specific permission or missing prerequisite, then ask for the failed check again. A skipped check is still open.

## What if a shift stops?

Keep the computer awake and the session open. Read the outstanding prompt before granting a permission. If the session is still open, ask “What finished, what paused, and is the shift still within its limits?” If it closed, run `/sparkling-factory:start`. Compare the latest file under `docs/factory/nights/` with the branches. Give a fresh go for remaining jobs if the previous shift ended. A stopped process cannot write its own report. The backlog links to the shift file. A second shift on the same day gets a separate file such as `2026-12-15-02.md`. Continuing a paused shift keeps its original limits.

## How do I keep a shift small?

> Work on BK-2 only. Stop by 23:00. Start at most three agents in total, one at a time. Leave the merge to me.

The shift reserves a final agent for checks. A job already running may finish after the cutoff. Usage depends on the work. “Dark mode” still works as a conversational request for unattended work. Use “dark colour theme” for appearance.

## What leaves my computer?

Claude Code uses its configured provider. Optional Dispatch can send project context to OpenAI. Project records may include copies of source documents. Use approved test data and check the proposed changes before committing. [Read the limitations](REFERENCE.md#what-it-cant-do).

## How do I leave?

Keep any decisions, mocks and reports you want. Review the [setup footprint](REFERENCE.md#what-lands-in-your-project) and remove only the additions made for this project. Preserve unrelated settings and existing instructions.
