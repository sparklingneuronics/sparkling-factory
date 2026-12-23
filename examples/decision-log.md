# Night Shift — 4 March 2027

[Home](../README.md) · [Night Shift](../README.md#night-shift) · [Recipes](workflows/README.md) · [Resume a shift](../FAQ.md#what-if-a-shift-stops)

**Fictional checkout example.** This is what `docs/factory/nights/2027-03-04.md` could look like the next morning. Start with the [Morning Report](#morning-report), inspect the [Decision Log](#decision-log), then compare the results with the [Shift Plan](#shift-plan).

<picture>
  <source media="(max-width: 640px)" srcset="../assets/handover-mobile.svg">
  <img src="../assets/handover.svg" alt="Nine agent starts, two merges prepared, none done. Two checkout faults passed independent rechecks. The receipt date has a regression test only. Review two reversible choices and decide how to handle an unconfirmed payment.">
</picture>

## Shift Plan

**Started** 4 March 2027 at 22:40 UTC.

**The owner:** "off to bed. build the checkout like in the mock and fix the receipt date. I'll look tomorrow"

**Goes on:** build CHK-2 (the checkout on one page, variant 1 of the mock, all paths from A1 to C2), with the payment service's test mode · the receipt that shows the wrong day, reported on Monday: find out why, and fix it

**Waits for the owner:** the merge into `main` · every push · money, so no real payments · anything that can't be undone · messages to real customers · new services · removing something that works · questions of taste

**Branches:** the jobs of one feature are joined on its own branch; these two are different features, so each stays on its own

**Limit:** at most 10 agents in all, 2 at once, models up to Opus xhigh

**End:** 5 March 2027 at 07:00 UTC, or when nothing on the list can go on

<details>
<summary>Agent ledger · 9 starts, 2 at once at most</summary>

| Start UTC | Finish UTC | Job | Branch | Result |
|---|---|---|---|---|
| 22:40 | 00:30 | Checkout builder | one-page | 38 checks passed |
| 00:35 | 00:49 | Walker | one-page | B1 lost the postcode after a decline |
| 00:35 | 00:52 | Blind reviewer | one-page | B2 offered a second payment after reload |
| 00:55 | 01:20 | Checkout builder | one-page | Both faults fixed |
| 01:21 | 01:38 | Fresh walker | one-page | A1 to C2 passed on phone and desktop |
| 01:21 | 01:39 | Fresh blind reviewer | one-page | No further findings |
| 02:00 | 02:25 | Debug | receipt-day | Reproduced the wrong date on a late order |
| 02:30 | 03:10 | Receipt builder | receipt-day | Regression test passed for a 23:30 order |
| 03:12 | 03:25 | Ops | both | Both merges prepared: rebased, files as expected |

</details>

**Ended** 5 March 2027 at 03:25 UTC, nothing left that could go on. 9 agents, about four and three-quarter hours.

## Morning Report

1. **Ready to look at:** the checkout, branch `one-page`. Put two mugs in the cart, tap "Checkout" and pay with the test card that gets declined: path B1 of the mock.
2. **Ready too:** the receipt, branch `receipt-day`. You only see it on an order made after 23:00.
3. **Checks:** 38 initial checks passed. Fresh reviewers verified the B1 and B2 fixes. The receipt regression test passed. No separate receipt walkthrough ran. Both merges are prepared, MRG-1 and MRG-2, and `main` hasn't moved.
4. **Decided for you:** Review CHK-4 first, then CHK-3.
5. **Not done:** orders whose payment is never confirmed. See CHK-5.
6. **First question:** CHK-5. What should happen if the payment service never confirms an order?

## Decision Log

| Code | Question | Decision | Who | Undo |
|---|---|---|---|---|
| CHK-2 | The checkout on one page, or step by step? | (a) One page, with the total on the pay button | Owner, before the night | Not merged: leave branch `one-page` unmerged |
| CHK-3 | What stays when somebody reloads the page halfway? | (a) Everything but the card | Main chat | One setting: clear the saved fields on reload |
| CHK-4 | When does "Checking your payment" appear? | (a) After ten seconds | Main chat | Change one number |
| CHK-5 | What happens to an order whose payment is never confirmed? | Waits: it's about money | Open | Nothing was done |
| MRG-1 | Merge the checkout, `one-page`? | Prepared, asked once you've tried it | Open | Nothing was done |
| MRG-2 | Merge the receipt date, `receipt-day`? | Prepared, asked once you've tried it | Open | Nothing was done |
| RCP-1 | Why does the receipt show the wrong day? | Cause found, fixed on a branch | Main chat | Not merged: leave branch `receipt-day` unmerged |

### CHK-3: what stays when somebody reloads the page halfway?
**Background.** In the mock what Sam typed stays after a declined card (B1). It says nothing about a reload.
**Options.** (a) Everything but the card stays, until the browser is closed (recommended). Cost: on a shared computer the next person could see an address. (b) Nothing stays. Cost: everybody who reloads types it all again.
**Decided: (a), by the main chat.** It fits what you liked in the mock, and it's easy to undo.

### CHK-4: when does "Checking your payment" appear?
**Background.** Most payments are confirmed in about two seconds. The mock shows the page only when it takes longer (B2), but its ten seconds were a placeholder.
**Options.** (a) After ten seconds (recommended). Cost: until then there's only "Paying" on the button. (b) At once. Cost: everybody sees a page that sounds like a problem.
**Decided: (a), by the main chat,** as in the mock. **Least sure:** ten seconds can feel long. Five is a change of one number.

### CHK-5: what happens to an order whose payment is never confirmed?
**Background.** In the mock the answer always comes, if late (B2). The payment service says that, rarely, it doesn't.
**Options.** (a) The order waits, and you get a list every morning (recommended, until you know how often it happens). Cost: you look at it by hand. (b) After a day the order is cancelled, and the customer gets a message. Cost: if the money arrives later, somebody has to send it back.
**Not decided.** It's about money and reaches real people, so it waits for you.

### MRG-1: merge "checkout on one page"?
**Prepared.** Branch `one-page`, tip `3fa9c21`. 7 files, all in the checkout. Quick check: green. Full set: not run. Walked A1 to C2 of the mock, on a phone and a desktop. Blind review: nothing open.
**Options.** (a) Merge (recommended, once CHK-5 is answered). Cost: it can't be undone without a new change. (b) Not yet. (c) Back to the builder, with what's wrong.
**Not decided.** `main` waits for your yes. MRG-2 is written the same way.

### RCP-1: why does the receipt show the wrong day?
**Background.** You reported it on Monday. `debug` made it happen with an order at 23:30.
**Cause, with evidence.** The server works in another time zone, where it's already the next day, and the receipt takes its date from there.
**Done.** One line changed, and one test that fails without it. No question for you, apart from the merge.

[Try a bounded shift](workflows/README.md#leave-one-job-for-night-shift) · [Inspect a recorded shift](../GUIDE.md#night-shift)
