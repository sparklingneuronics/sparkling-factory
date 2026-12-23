# From a busy Friday to a tested booking rule

[Home](README.md) · [Recipes](examples/workflows/README.md) · [Reference](REFERENCE.md) · [FAQ](FAQ.md)

A host has a queue at the door. A party is late. **Who gets the table if the host taps the wrong button?** Follow that question from the first prototype to the tests for a working app.

This is a walkthrough of the [restaurant booking repository](https://github.com/sparklingneuronics/sparkling-factory-booking-example). Its restaurant and guests are fictional. The decisions, prototype, build notes and test cases below come from [one revision](https://github.com/sparklingneuronics/sparkling-factory-booking-example/tree/058980358c18550a8308c64900c02f47bae689f1).

[Decide](#a-wish-becomes-questions) · [Mock](#the-mock) · [Build](#from-the-mock-to-a-build) · [Try](#a-bug-from-a-phone) · [Review](#night-shift) · [Merge](#the-merge)

## A wish becomes questions

The guest books on a phone. The host manages the room on a laptop. The first hard question was what to do when someone was late.

[Claude and Codex considered it separately](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/minds/2026-12-13-late-guests/joint.md). They agreed that automatically releasing a table could displace guests who were already sitting there. The host might simply have forgotten to mark them as arrived.

The owner chose **LATE-1**. Warn the host at 10 minutes, hold the table for 15 minutes and let the host decide what happens next. [Read the owner’s decisions](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/decisions.md).

## The mock

<picture>
  <source media="(max-width: 640px)" srcset="assets/guide-chat-mobile.svg">
  <img src="assets/guide-chat.svg" alt="The host needs a way to recover after tapping Give away. The owner approves Undo while the table is free.">
</picture>

*Illustration of HOST-1 and UNDO-1.* The owner compared a timeline with a list beside a room plan and chose the list. While trying path C2, they spotted how easy it would be to give away a table by mistake.

The [original feedback](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/decisions.md#host-1-which-screen-does-the-host-work-on) led to a new path, C3. Instead of making the host confirm every tap, it lets them recover until somebody else takes the table. The owner accepted that rule in **UNDO-1**.

[Try C3 on the host’s screen](https://sparklingneuronics.github.io/sparkling-factory/?path=C3&v=2) · [Compare C2](https://sparklingneuronics.github.io/sparkling-factory/?path=C2&step=2&v=2) · [Switch to the timeline](https://sparklingneuronics.github.io/sparkling-factory/?path=C3&v=1)

<picture>
  <source media="(max-width: 640px)" srcset="assets/guide-undo-mobile.svg">
  <img src="assets/guide-undo.svg" alt="C2 seats Priya’s party at table 9. C3 restores Daniel’s original booking while the table is free.">
</picture>

| Try a path | What to watch for |
|---|---|
| **C3** · Give away → Undo | Daniel keeps table 9, his 20:00 booking for four and the original lateness. |
| **C2** · Give away → Seat at table 9 | Priya’s party has the table. Daniel can take table 10 later. |
| **D2** · Move Maya | A warning appears before the host breaks a promise of a window seat. |

[Try the two outcomes here on GitHub](README.md#try-the-demo) · [See all nine paths](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/mocks/booking/spec.md#paths)

## From the mock to a build

The [build plan](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/plans/booking.md) turns Undo into a rule the app has to enforce. Giving away a table marks the booking as released and keeps its details. Before restoring it, the app must check that the table is still free.

The plan also separates the work. The shared booking rules and database come first. The guest and host screens can then be built in parallel. The [guest journal](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/journal/booking-guest.md) and [host journal](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/journal/booking-host.md) show what each builder handled.

**The prototype and the app differ in useful ways.** In the mock, tables empty themselves. In the working app, the host marks **They’ve left**. That prevents a new booking time from making an occupied table look empty.

## A bug from a phone

The owner booked a table, closed the page and reopened the app. The booking was saved, but the only way back was its link.

**BACK-1** changed the design. The same browser now remembers the link and shows the booking on the start page. Open a different browser and the link won’t be there. That distinction became part of the wording the guest sees.

[Decision](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/decisions.md#back-1-does-a-guest-find-their-booking-again-after-closing-the-page) · [Implementation notes](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/journal/booking-again.md) · [Return-visit tests](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/test/booking-again.test.ts)

## Night Shift

The owner asked for fixes and a comparison with the mock. The shift had a 07:00 cutoff, a maximum of eight agents and at most two running at once. The merge stayed with the owner.

<picture>
  <source media="(max-width: 640px)" srcset="assets/night-shift-mobile.svg">
  <img src="assets/night-shift.svg" alt="On 14 December the shift started work at 01:21, paused during a usage limit and finished at 05:37. The handover recorded 213 passing tests, six decisions and no overnight merge.">
</picture>

A code reviewer caught a case where undoing **Arrived** after the scheduled end could free a table while guests still sat there. The walker found a different problem. Once someone else had the table, the host couldn’t see why Undo was gone. The fix added an explanation to the open booking.

<picture>
  <source media="(max-width: 640px)" srcset="assets/review-mobile.svg">
  <img src="assets/review.svg" alt="The shift added a backup before data upgrades, kept occupied tables reserved, stopped notices covering the day selector and explained when Undo expired.">
</picture>

[Read the last two fixes](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/journal/night-days.md#the-last-two-repairs-from-the-try-out) · [Inspect the test for the explanation](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/test/host-screens.test.ts#L232-L240)

The [shift log](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/nights/2026-12-14.md) records a usage interruption and six decisions. One extended Undo to **Arrived**, **They’ve left** and **No**. Another made the next seven days visible to the host without allowing edits. At 05:37 the eighth agent had finished. The shift stopped without merging.

## The merge

**213 tests passed on the candidate branch.** The last repairs had only been checked by their builder. A real iPhone and Safari still needed testing. With those limits recorded in [MRG-5](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/decisions.md#mrg-5-merge-the-nights-work-into-main), the owner approved the merge and ran it by hand. Today a shift goes one step further: it also prepares the merge, so that the morning starts with trying the result and one yes.

One question remained for the owner. If a guest calls, should the host be able to enter or cancel a booking for them? **PHONE-1** is listed in the [project backlog](https://github.com/sparklingneuronics/sparkling-factory-booking-example/blob/058980358c18550a8308c64900c02f47bae689f1/docs/factory/backlog.md#waits-for-the-owner), alongside the work needed before real guests could use the app.

[Inspect the example project](https://github.com/sparklingneuronics/sparkling-factory-booking-example) · [Try the factory in your project](README.md#quick-start) · [Choose a workflow](examples/workflows/README.md)
