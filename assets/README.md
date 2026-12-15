# Release artwork

The original navy and cyan mark appears in [logo.svg](logo.svg). The dark banner uses a light version. Cyan indicates agent activity and amber indicates owner decisions. All SVGs are self-contained.

| File | Purpose |
|---|---|
| [Hero](hero.svg) and [phone version](hero-mobile.svg) | A 40-second loop follows two iterations of an illustrative delivery planner, including optional Night Shift and a morning Decision Log. |
| [Booking animation](booking.gif) | Five illustrated scenes inspired by the trial. Names, UI and timing are illustrative. |
| [Review findings](review.svg) and [phone version](review-mobile.svg) | Four faults in the [shortened trial conversation](../GUIDE.md#from-the-mock-to-a-build). |
| [Specialist skills](specialists.svg) and [phone version](specialists-mobile.svg) | Examples of optional specialist assignments. See [pairing notes](../COMPATIBILITY.md). |
| [Morning Report](night-shift.svg) and [phone version](night-shift-mobile.svg) | Illustrative schedule above the reported results of the [booking trial](../GUIDE.md#night-shift) |
| [Factory flow](factory-flow.svg) and [phone version](factory-flow-mobile.svg) | Feedback on the mock, the independent review loop, optional Night Shift and owner approval. |
| [Example shift](shift-timeline.svg) and [phone version](shift-timeline-mobile.svg) | Illustrative timeline for any project. The booking trial results live in the guide. |
| [Workflow](two-modes.svg) and [phone version](workflow-mobile.svg) | Four consecutive stages. Night Shift covers building and checking. |
| [Claude Code](claude-code.svg), [optional Codex](codex-optional.svg) and [MIT](license-mit.svg) | Linked metadata labels in the README. These describe the package and its license. |
| [Project scale](project-scale.svg) | [Owner-reported figures](../showcase/README.md) |
| [Decision Log](decision-log.svg) | Fictional checkout choices |
| [Social source](social-preview.svg) and [PNG](social-preview.png) | 1200 × 630 repository preview |

## Hero animation

The desktop and phone SVGs share a timeline. The brand, headline and subtitle stay still. You ask Claude to flag late stops in a mock. After the build and independent review, you move a delivery to Kai in the working app. What if Kai calls in sick? You try a second mock and start Night Shift. The next morning, the Decision Log leaves overtime for you to decide. You choose manual assignment for the remaining stop, test the change and approve the merge.

The README serves a still image on [desktop](hero-still.svg) and [phone](hero-still-mobile.svg) when readers request reduced motion. In the animated files, all motion is inside a CSS media query for `prefers-reduced-motion: no-preference`. Without animation support or with reduced motion enabled, the mock shows a stop running 12 minutes late. There is no JavaScript, external font or runtime dependency. The social preview uses a static composition at 1200 × 630.

## Other demos

The optional [capture tool](../tools/capture_mock.py) records a separate checkout example through a browser. The booking walkthrough is an illustration, not a screen recording. Run the capture tool only when updating the checkout demo.
