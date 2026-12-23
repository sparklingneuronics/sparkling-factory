# Eight workflows to try

[Sparkling Factory](../../README.md) · [Guide](../../GUIDE.md) · [Specialists](../../COMPATIBILITY.md) · [Reference](../../REFERENCE.md) · [FAQ](../../FAQ.md)

Choose a task, copy the request into Claude Code and substitute your own project details. Each example assumes you have run [Setup and Start](../../README.md#quick-start). Use fictional data in a disposable project.

**Status** — These are proposed recipes. The [pairing checks](../../COMPATIBILITY.md#what-the-release-checks-cover) verify installation. They do not execute these requests.

| Goal | Start with | First result |
|---|---|---|
| Build a new app | [Delivery planning](#plan-deliveries) | Two routing choices |
| Redesign a flow | [Compare layouts](#compare-layouts-before-a-build) | Two clickable variants |
| Change stored data | [Database migration](#plan-a-database-migration) | A reversible plan |
| Diagnose an intermittent bug | [Offline drafts](#reproduce-a-lost-draft) | A reproduction and evidence |
| Work from a spec | [Document review](#turn-a-spec-into-decisions) | Conflicts and open decisions |
| Continue while away | [Night Shift](#leave-one-job-for-night-shift) | Prepared merge, checks and handover |
| Combine skills | [Design and testing](#check-the-difficult-path-independently) | A mock and independent check |
| Challenge an architecture | [Second opinion](#ask-two-readers-about-a-decision) | Two independent readings |

## Plan deliveries

**Before you start** — Use a new folder. No mapping service or live addresses are needed.

```text
Mock a delivery planner with three drivers and six fictional stops.
Compare shortest distance with keeping promised times.
Let me remove a driver and see which stops become late.
Ask me about overtime. Stop before implementation.
```

**Expect** — A clickable map or route list with both choices and a driver absence.

**Check** — Count all six stops after reassignment. Every stop must have a driver or appear on the unresolved list.

**Approval** — Pick the rule and approve the plan before building.

## Compare layouts before a build

**Before you start** — Use a reservation screen or the [booking project](https://github.com/sparklingneuronics/sparkling-factory-booking-example). Add [Frontend Design](../../COMPATIBILITY.md#install-a-specialist) if available.

```text
Use my design skill to compare two layouts for the host screen.
Keep the booking rules identical. Show me how to undo a mistaken
release of table 9. Compare paths C2 and C3. Stop at the mock.
```

**Expect** — Two variants using the same sample booking.

**Check** — In each variant, restore the original time, guest and party size. Compare how easily you find Undo on a phone.

**Approval** — Choose the layout before anyone edits the application.

## Plan a database migration

**Before you start** — Use a disposable copy of a schema with synthetic orders. Keep production credentials out of the project.

```text
Plan a change from one delivery address per order to multiple stops.
Read the schema only. Show how existing orders survive the change.
Include rollback, a verification query and an independent review.
Do not run a migration or change the database.
```

**Expect** — A plan explaining the data conversion, compatibility period, rollback and unresolved choices.

**Check** — Trace a current order, one with no address and one containing duplicate stops. Every old order ID should survive.

**Approval** — Approve a separate rehearsal on disposable data before considering a real migration.

## Reproduce a lost draft

**Before you start** — Supply a running local editor, its address and a browser tool. Use a throwaway draft.

```text
A draft sometimes disappears after I reconnect.
Reproduce it with one offline edit, then two edits in separate tabs.
Show where the text first diverges from what I typed.
Stop after diagnosis. Do not edit the code.
```

**Expect** — Steps, observed state and an explanation supported by evidence, or a clear account of what remains unknown.

**Check** — Repeat the same sequence with and without reconnecting. Check both the visible text and the saved draft.

**Approval** — Decide which edit wins before authorizing a fix.

## Turn a spec into decisions

**Before you start** — Choose a document you can copy into the repository. Review [document handling](../../REFERENCE.md#what-it-cant-do) before using any external reader.

```text
Read ./sample-brief.md against our existing decisions.
Separate new requirements from contradictions and quote the relevant headings.
Ask about the highest-impact conflict first. Stop before building.
```

**Expect** — A preserved source, an analysis and one question at a time.

**Check** — Follow a cited heading back to the original. Check that the existing decision remains intact until you change it.

**Approval** — Decide each conflict explicitly. Approve implementation separately.

## Leave one job for Night Shift

**Before you start** — First approve the Undo fix. Keep Claude Code open and the computer awake. Set an appropriate local cutoff. Sending this request starts unattended work.

```text
Start Night Shift on the approved Undo fix only.
Stop by 06:00 local time. At most four agents total, two at once.
Verify that the guest details return after reload.
Get the merge ready. Leave the merge into main, pushes and
product decisions for me.
```

**Expect** — A [shift record](../decision-log.md) with the branch, its prepared merge, the checks, reversible decisions and outstanding questions.

**Check** — Compare the branch with the agreed scope. Try Undo and reload. Check the ledger against both agent limits, and that `main` hasn’t moved.

**Approval** — Inspect the working result before approving a named merge.

## Check the difficult path independently

**Before you start** — Install [Frontend Design and Webapp Testing](../../COMPATIBILITY.md#install-a-specialist). Prepare a test booking and a local test URL. Send the second request only after approving and building a variant.

```text
Use frontend-design to show two ways to restore a booking.
Keep the same rules in both. Stop so I can choose a mock.
```

**Expect** — A design choice followed by an independent test of the implemented behaviour.

**Check** — On the running build, use this second request. A prototype alone cannot establish that data survives a reload.

```text
Use webapp-testing against the test URL I supplied.
Release the table, undo, then reload. Report the exact URL,
steps and observed booking details. Leave the code unchanged.
```

**Approval** — Review the evidence. Decide whether to send a fault back for correction.

## Ask two readers about a decision

**Before you start** — Use a project with an order service. [Dispatch and Codex](../../COMPATIBILITY.md) are optional. A fresh Claude agent can supply the other reading.

```text
Ask both whether order confirmations should run in the request
or through a queue. Consider retries, duplicate sends and recovery.
Use the same brief. Lead with the strongest disagreement.
Leave implementation and new services on hold.
```

**Expect** — Two independent readings and a joint note in `docs/factory/minds/`.

**Check** — Verify the readers are identified. Look for an explicit outcome if a worker retries after a message already went out.

**Approval** — Choose the design before introducing dependencies or services.

[Contribute a workflow](../../CONTRIBUTING.md) · [Follow the booking project](../../GUIDE.md) · [Compare skill pairings](../../COMPATIBILITY.md)
