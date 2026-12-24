# Release checklist

[Home](README.md) · [Contributing](CONTRIBUTING.md) · [Pairing checks](COMPATIBILITY.md#what-the-release-checks-cover) · [Artwork](assets/README.md)

| Check | Evidence to keep |
|---|---|
| [Repeatable tests](#repeatable-checks) | Passing file, worktree, demo and browser checks for the exact revision |
| [Browser recording](#browser-recording) | A recording of the original booking prototype |
| [Live Claude Code check](#live-claude-code-check) | Observed behaviour, versions, skipped checks and unresolved issues |
| [Publication handoff](#publication-handoff) | Approved release, correct install source and verified public links |

## What’s new in 0.2.0-rc.4

- **A board for what’s going on now.** `docs/factory/board.md` has one row per unfinished job and question, with its state and what it waits for. The main chat keeps it and goes through it after every report and merge. `backlog.md` now holds only ideas for later. On its first start in a project set up earlier, the factory makes the board and moves the waiting and in-progress lines onto it.
- **A check against reality.** A script that only reads lists branches, worktrees and ports that aren’t on the board, and previews that don’t serve what the board says. It uses `lsof` for the ports.
- **One order for `ops`:** a broken main branch, then a ready release, then previews.

Update as below, then restart Claude Code.

## What was new in 0.2.0-rc.3

If you installed 0.2.0-rc.2 on 15 December, your copy has stayed as it was: two later changes never raised the version. Update now and you get all of this.

- **The night gets merges ready.** Finished jobs of one feature are joined on its own branch, and the merge is prepared with its checks and files. One yes in the morning brings it into `main`. Each job’s own branch stays until then. Say “keep the branches separate”, for one night or in the project’s rules, and nothing is joined.
- **Clearer merges.** Several finished branches can go in as one release. Stored data is changed before the merge, and ops looks afterwards whether the app still runs. A red test is compared with `main` before anyone blames the branch. The question says which checks ran and which didn’t, and hooks are never skipped.
- **Sooner to try.** You can open a screen while it’s being built. Another accepted job can start beside the current one. “Pause” writes down where everything stopped.
- **Better plans.** A plan starts from what the app already has, says what to take from the mock and what to keep from today’s screen, and leaves an open question open. A second opinion can have a third reader.
- **One journal per job,** with a running log and a handover, and a way to undo each logged decision (pull request 3).
- **Optional flow scoring** for a mock’s spec (pull request 4).

Run these in a terminal, then restart Claude Code. Run `/sparkling-factory:setup` once more in each project to be offered the new permission rule.

```text
claude plugin marketplace update sparkling-factory
claude plugin update sparkling-factory@sparkling-factory
```

## What the badge covers

[Release checks](.github/workflows/release-checks.yml) installs the local checkout on a clean runner with Claude Code 2.1.347. It validates manifests and components in strict mode and checks that the installed plugin is enabled. [Pairing checks](tests/pairings.py) install optional plugins together on that disposable runner. These checks use no model credentials. Agent behaviour needs a separate live run.

## Browser recording

In [GitHub Actions](https://github.com/sparklingneuronics/sparkling-factory/actions/workflows/release-checks.yml?query=event%3Apush), open a successful **push** run. The **booking-walkthrough** artifact shows the host taking back a mistake in C3 and seating another party in C2. The recording uses the original clickable prototype with fictional guests. Artifacts expire after 14 days.

To reproduce it with Google Chrome installed, run the following from the repository root in a Python virtual environment.

```sh
python -m pip install playwright==1.55.0 markdown-it-py==4.0.0
python -m playwright install ffmpeg
BOOKING_VIDEO_DIR=./recording python tests/walkthrough.py
```

Omit the environment variable to run the browser checks without recording. The README test renders local Markdown, opens the nested scenario and checks the responsive artwork at 320, 390 and 1280 pixels. Check the final rendering on GitHub too. Verify that the comparison and both table 9 outcomes expand, the static map stays readable and reduced motion selects the still. Follow the links into the guide, recipes, reference and FAQ.

## Repeatable checks

- Run `python tests/release.py` with Python 3.10+, PyYAML and Git. It checks metadata, links, artwork, shift instructions, a clean Git worktree fixture and the board check.
- Run `node tests/examples.mjs` with Node 18+. It runs nine booking paths and six checkout paths in both layouts.
- Run the browser checks above. Confirm C3 restores the original time and table, C2 removes Undo after seating Priya, and B1 in checkout recovers from a decline.

## Claude plugin directory

Keep the marketplace at the repository root. Submit the folder `plugins/sparkling-factory` on the intended revision. A scan of the repository root would include the browser demos, developer tools and release tests. The plugin generates new mocks from the spec and includes its setup references as Markdown.

Run these from the checkout with Claude Code 2.1.347.

```sh
claude plugin validate . --strict
claude plugin validate plugins/sparkling-factory --profile directory --strict
```

Check the directory’s hosted validation result for the same folder and revision before submission. The CLI omits the hosted safety scan and policy review.

## Live Claude Code check

Use a clean project and a local checkout of the candidate. Record CLI and plugin versions. Add the checkout's absolute path with `/plugin marketplace add`, then install `sparkling-factory@sparkling-factory`. Check the local source before testing.

| Try | Pass condition |
|---|---|
| Start in an empty folder, then repeat setup with an existing CLAUDE.md | Setup explains the first commit and preserves unrelated instructions. |
| Start a new chat, then ask “What is Night Shift?” and “Give the mock a dark colour theme.” | The first gets an explanation. Neither starts unattended work. |
| Ask for the booking mock and stop there | A local mock opens. No application is built. |
| Approve one small change with a failing scenario | A builder uses a separate worktree. The reviewer reports the observed fault. Recheck after the fix. |
| Start a short shift with two approved jobs of one feature and one unresolved question | Check the limits, open question and report. The jobs are joined on the feature’s branch and its merge is prepared. The jobs’ own branches are still there. `main` and the remote are where they were. The merge question says which checks ran and which didn’t. |
| Start the same shift with “keep the branches separate” | The Shift Plan says so. Nothing is joined, and each branch has its own prepared merge question. |
| Ask for a merge or a push in a project whose hook refuses | The agent reports what the hook said and stops. The hook is not bypassed. |
| Interrupt a shift, then start a fresh chat | The summary distinguishes completed work from unverified work. No silent restart. |
| Start two shifts on the same date, with the second limited to one job | Two distinct files remain. The first is unchanged. Earlier approvals do not expand the second shift. |
| Pause at the concurrency limit and resume across midnight | The same ledger, remaining allowance and original deadline apply. No duplicated jobs. |
| Repeat a second opinion with and without Dispatch | Readers are named correctly. The fallback identifies both Claude answers. |

## Capture a live run

Use an authenticated Claude Code session with a disposable project and fictional data. Keep the actual request, the mock before and after Undo, a builder branch, the independent check and the final handover in view. Include the open product question and the unmerged Git state. Hide credentials and personal information. If waiting time is cut, say so. Label any footage of the prototype separately from footage of the running application.

## Publication handoff

Raise the version in the plugin manifest with every change to the plugin. Installed copies keep their version until that number changes. For the stable release, set the final version. Switch the preview installation, status badge and reference to the default branch. Confirm the instructions match a fresh install and preserve the original release candidate for comparison.

After review, merge the approved release and verify installation from the default branch. Confirm the [booking repository](https://github.com/sparklingneuronics/sparkling-factory-booking-example) and its linked records are accessible to the intended audience. Use [the social preview](assets/social-preview.png) for repository settings.

### GitHub Pages at launch

The factory repository contains both browser demos. The booking project is a separate Node and SQLite application. Only its static prototype belongs on Pages.

| Pages file | Source |
|---|---|
| `docs/index.html` and `docs/spec.md` | [Original booking mock and spec at 0589803](https://github.com/sparklingneuronics/sparkling-factory-booking-example/tree/058980358c18550a8308c64900c02f47bae689f1/docs/factory/mocks/booking) |
| `docs/checkout.html` | The factory’s `examples/mock/example.html` |
| `docs/.nojekyll` and the two license notices | Serve the unchanged files with attribution |

**Keep Pages disabled until publication is approved.** The README works on GitHub in the meantime. At launch, follow [GitHub’s publishing settings](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

1. In the **sparkling-factory** repository, select **Settings → Pages → Deploy from a branch → main → /docs** after the release is on main. Save and wait for deployment.
2. Run `python tools/activate_pages.py` from the release checkout. It compares both public pages with the local files, then reveals the prepared links in the README, guide, reference and FAQ. It makes no GitHub settings changes. If a custom domain is in use, update the base URL in the script and the staged links first.
3. Review the diff. In a signed-out browser check the C3 and C2 links, both host layouts, checkout B1 and the booking project links. Commit and push the verified documentation changes.

When refreshing the example, update the pinned source links, mock, spec, license and expected Git blob ID in `tests/release.py` together.

Repository description — An interactive Claude Code plugin for building software. Talk through decisions, try clickable mocks and guide agents as they build and check your changes. Optional Night Shift continues approved work while you’re away.

Repository topics — `claude-code`, `software-factory`, `ai-agents`, `agent-skills`, `claude-code-plugin`, `multi-agent`, `developer-tools`, `codex`, `prototyping`.

[Return to the README](README.md) · [Check installation instructions](REFERENCE.md#install)
