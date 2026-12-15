# Journal example with fictional data

This is what `docs/factory/journal/one-page.md` could look like at the end of the [checkout job](decision-log.md). One file, in two parts: the log the builder wrote while working, and the handover block it added at the end.

## Running log

- 4 Mar 22:41 · `one-page` at `a1c4e07`. Started from `main`. Read the brief and the mock. Test mode for the payment service works.
- 4 Mar 23:20 · `one-page` at `5be9d12`. Address and delivery fields done, paths A1 and A2. The card step is next.
- 4 Mar 23:55 · `one-page` at `c90f3a8`. Card step done with the test card. The declined card (B1) keeps what Sam typed. Decided: the total goes on the pay button, as the owner said.
- 5 Mar 00:30 · `one-page` at `e27d6b1`. The page that says "Checking your payment" is in (B2). 38 checks pass. Nothing is running. Waiting for the walker and the blind reviewer.
- 5 Mar 01:20 · `one-page` at `f4182cd`. Two faults fixed, from the findings word for word: B1 lost the postcode, B2 offered a second payment after a reload. A test for each. Slip: a test order stayed in the test account, removed with its own button.

## Handover

**Where things are**

| What | Where |
|---|---|
| The checkout page | `src/checkout/page.ts` |
| Payment calls | `src/checkout/payment.ts` |
| The saved fields | `src/checkout/draft.ts` |
| Tests | `test/checkout.test.ts` |

**Commands**

- Start it: `npm run dev`, then open the address in `AGENTS.md`.
- Quick check: `npm test -- checkout`.
- The test card that gets declined is in the payment service's test-mode list.

**Decided here**

- Everything but the card is kept after a reload, until the browser is closed (CHK-3).
- "Checking your payment" appears after ten seconds (CHK-4). It is one number in `payment.ts`.

**Traps**

- The payment service answers late in test mode on Mondays. A slow test is not a failed one.
- Keep the order number in the page address. Without it a reload can start a second payment.

**Open**

- What happens to an order whose payment is never confirmed (CHK-5). Not built; it waits for the owner.
