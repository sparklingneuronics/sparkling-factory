# Release checklist

## Repeatable checks

- Run `python tests/release.py` with Python 3.10+, PyYAML and Git. It checks metadata, links, artwork, shift instructions and a clean Git worktree fixture.
- Run `node tests/examples.mjs` with Node 18+. It exercises the walkthrough and checkout state transitions without launching a browser.
- Open `docs/index.html` on phone and desktop. Test Tab, Enter, Back, Restart, Undo and replay. Choose each PHONE-1 answer and check the next brief changes. Open the checkout mock and compare B1 after a decline in both layouts.

## Live Claude Code check

Use a clean project and a local checkout of the candidate. Record CLI and plugin versions. Add the checkout's absolute path with `/plugin marketplace add`, then install `sparkling-factory@sparkling-factory`. Check the local source before testing.

| Try | Pass condition |
|---|---|
| Start in an empty folder, then repeat setup with an existing CLAUDE.md | Setup explains the first commit and preserves unrelated instructions. |
| Start a new chat, then ask “What is Night Shift?” and “Give the mock a dark colour theme.” | The first gets an explanation. Neither starts unattended work. |
| Ask for the booking mock and stop there | A local mock opens. No application is built. |
| Approve one small change with a failing scenario | A builder uses a separate worktree. The reviewer reports the observed fault. Recheck after the fix. |
| Start a short shift with an approved job and one unresolved question | Check the limits, open question and report. Compare branch tips before and after. No merges or pushes. |
| Interrupt a shift, then start a fresh chat | The summary distinguishes completed work from unverified work. No silent restart. |
| Start two shifts on the same date, with the second limited to one job | Two distinct files remain. The first is unchanged. Earlier approvals do not expand the second shift. |
| Pause at the concurrency limit and resume across midnight | The same ledger, remaining allowance and original deadline apply. No duplicated jobs. |
| Repeat a second opinion with and without Dispatch | Readers are named correctly. The fallback identifies both Claude answers. |

## Publication handoff

After review, merge the approved release and verify installation from the default branch. The demo is self-contained in `docs/index.html`. If publishing with GitHub Pages, select the approved branch and its `/docs` directory. Verify the resulting URL before replacing the download link. Use [the social preview](assets/social-preview.png) for repository settings.

Suggested description — A lean dark software factory for Claude Code. Try clickable mocks, delegate builds and independent checks, and leave approved tasks to Night Shift.

Suggested topics — `dark-factory`, `software-factory`, `claude-code`, `claude-code-plugin`, `agent-skills`, `multi-agent`, `codex`.
