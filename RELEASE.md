# Release checklist

[Home](README.md) · [Contributing](CONTRIBUTING.md) · [Pairing checks](COMPATIBILITY.md#what-the-release-checks-cover) · [Artwork](assets/README.md)

| Check | Evidence to keep |
|---|---|
| [Repeatable tests](#repeatable-checks) | Passing file, worktree, demo and browser checks for the exact revision |
| [Browser recording](#browser-recording) | A replay of the simulation, labelled as such |
| [Live Claude Code check](#live-claude-code-check) | Observed behaviour, versions, skipped checks and unresolved issues |
| [Publication handoff](#publication-handoff) | Approved release, correct install source and verified public links |

## What the badge covers

[Release checks](.github/workflows/release-checks.yml) installs the local checkout on a clean runner with Claude Code 2.1.347. It validates manifests and components in strict mode and checks that the installed plugin is enabled. [Pairing checks](tests/pairings.py) install optional plugins together on that disposable runner. These checks use no model credentials. Agent behaviour needs a separate live run.

## Browser recording

In [GitHub Actions](https://github.com/sparklingneuronics/sparkling-factory/actions/workflows/release-checks.yml?query=event%3Apush), open a successful **push** run and download **booking-walkthrough** from Artifacts. Each recording lasts about a minute and is retained for 14 days. It shows Chrome running the HTML simulation, including Undo, interactive review, optional Night Shift and both answers to PHONE-1.

To reproduce it with Google Chrome installed, run the following from the repository root in a Python virtual environment.

```sh
python -m pip install playwright==1.55.0 markdown-it-py==4.0.0
python -m playwright install ffmpeg
BOOKING_VIDEO_DIR=./recording python tests/walkthrough.py
```

Omit the environment variable to run the browser checks without recording. The README test renders local Markdown, opens the nested scenario and checks the responsive artwork at 320, 390 and 1280 pixels. Check the final rendering on GitHub too. Verify that the comparison and demo expand, the static map stays readable and reduced motion selects the still. Follow the links into the guide, recipes, reference and FAQ.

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

## Capture a live run

Use an authenticated Claude Code session with a disposable project and fictional data. Keep the actual request, the mock before and after Undo, a builder branch, the independent check and the final handover in view. Include the open product question and the unmerged Git state. Hide credentials and personal information. If waiting time is cut, say so. Keep the simulation clearly labelled alongside the recording.

## Publication handoff

For the stable release, set the final version in the plugin manifest. Switch the preview installation, status badge, reference and demo footer to the default branch. Confirm the instructions match a fresh install and preserve the original release candidate for comparison.

After review, merge the approved release and verify installation from the default branch. The demo is self-contained in `docs/index.html`. If publishing with GitHub Pages, select the approved branch and its `/docs` directory. Verify the resulting URL before replacing the download link. Use [the social preview](assets/social-preview.png) for repository settings.

Repository description — An interactive Claude Code plugin for building software. Talk through decisions, try clickable mocks and guide agents as they build and check your changes. Optional Night Shift continues approved work while you’re away.

Repository topics — `claude-code`, `software-factory`, `ai-agents`, `agent-skills`, `claude-code-plugin`, `multi-agent`, `developer-tools`, `codex`, `prototyping`.

[Return to the README](README.md) · [Check installation instructions](REFERENCE.md#install)
