# Release artwork

[Sparkling Factory](../README.md) · [Guide](../GUIDE.md) · [Recipes](../examples/workflows/README.md) · [Reference](../REFERENCE.md) · [FAQ](../FAQ.md)

The original navy and cyan mark appears in [logo.svg](logo.svg). The dark banner uses a light version. Cyan indicates agent activity and amber indicates owner decisions. All SVGs are self-contained.

| File | Purpose |
|---|---|
| [Hero](hero.svg) and [phone version](hero-mobile.svg) | A 40-second loop follows six stages from the first conversation to an approved merge. |
| [Why Sparkling Factory](capabilities.svg) and [phone version](capabilities-mobile.svg) | Six capabilities and the contents of one plugin. |
| [Design conversation](guide-chat.svg) and [phone version](guide-chat-mobile.svg) | Illustration of the HOST-1 and UNDO-1 decisions. |
| [Two outcomes for table 9](guide-undo.svg) and [phone version](guide-undo-mobile.svg) | Paths C2 and C3 from the booking prototype. |
| [Five commitments](principles.svg) and [phone version](principles-mobile.svg) | Opening illustration for the 18 principles. |
| [Checkout handover](handover.svg) and [phone version](handover-mobile.svg) | Fictional example with two reversible choices, an unverified path and a decision for the owner. |
| [Review findings](review.svg) and [phone version](review-mobile.svg) | Four repairs from the [Night Shift record](../GUIDE.md#night-shift). |
| [Specialist skills](specialists.svg) and [phone version](specialists-mobile.svg) | Examples of optional specialist assignments. See [pairing notes](../COMPATIBILITY.md). |
| [Morning Report](night-shift.svg) and [phone version](night-shift-mobile.svg) | Recorded timings from the [booking project](../GUIDE.md#night-shift). |
| [Factory flow](factory-flow.svg) and [phone version](factory-flow-mobile.svg) | Feedback on the mock, the independent review loop, optional Night Shift and owner approval. |
| [Example shift](shift-timeline.svg) and [phone version](shift-timeline-mobile.svg) | Illustrative timeline for any project. The booking project results live in the guide. |
| [Workflow](two-modes.svg) and [phone version](workflow-mobile.svg) | Four consecutive stages. Night Shift builds, checks and prepares the merge. |
| [Claude Code](claude-code.svg), [optional Codex](codex-optional.svg) and [MIT](license-mit.svg) | Linked metadata labels in the README. These describe the package and its license. |
| [Project scale](project-scale.svg) and [phone version](project-scale-mobile.svg) | [Owner-reported figures](../showcase/README.md) |
| [Decision Log](decision-log.svg) | Fictional checkout choices |
| [Social source](social-preview.svg) and [PNG](social-preview.png) | 1200 × 630 repository preview |

## Hero animation

The desktop and phone SVGs keep six stages in view. Gold bubbles enter from the right when you speak. Claude replies from the left. In the delivery example, you try a clickable mock, approve the plan and watch agents build in parallel. A separate reviewer checks their work.

The two coral arrows show the return trips. A new question takes you from Try back to Mock. During an optional Night Shift, a reviewer sends an issue from Check back to Build. In the morning, you settle an open question in the Decision Log, try the update and approve the merge.

The README serves a still image on [desktop](hero-still.svg) and [phone](hero-still-mobile.svg) when readers request reduced motion. In the animated files, all motion is inside a CSS media query for `prefers-reduced-motion: no-preference`. Without animation support or with reduced motion enabled, the still shows the revised mock, your approval and the six stages. There is no JavaScript, external font or runtime dependency. The social preview uses a static composition at 1200 × 630.

## Other demos

The optional [capture tool](../tools/capture_mock.py) records a separate checkout example through a browser. The [booking recording](../RELEASE.md#browser-recording) captures the actual prototype. Run the capture tool only when updating the checkout demo.

[Check the documentation](../CONTRIBUTING.md#check-a-change) · [Verify the release](../RELEASE.md#repeatable-checks)
