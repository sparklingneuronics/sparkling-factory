# Workflows to try

[Pairing guide](../../COMPATIBILITY.md) · [Contribute an example](../../CONTRIBUTING.md)

These are starter requests. Substitute the name of a skill you have installed. Use fictional data.

### Compare layouts before a build

> Use frontend-design for two versions of the host screen. Keep the same table numbers and booking rules. Show how I recover from releasing table 08 by mistake. Stop at the mock.

**Check** that both variants preserve the time, guest and party size after Undo. Choose a layout before asking for implementation.

### Check the difficult path independently

> Use webapp-testing against the test URL I supplied. Start with an existing booking. Release the table, undo, then reload. Report what you see at each step. Leave the code unchanged.

**Check** that the report includes the exact URL, steps and observed result after reload. A mock alone cannot prove persistence.

### Ask two readers about a decision

> Ask both whether the app should automatically give away a late guest’s table. Consider a host who forgot to record the arrival. Give me the strongest disagreement first.

**Check** the note in `docs/factory/minds/` for two independent answers and the identity of each reader. Agree on the rule before starting a build.

### Leave one job for Night Shift

> Start Night Shift on the approved Undo fix only. Stop by 06:00, with four agents total and two at once. Check that the guest details return. Leave the merge and any new product decisions for me.

**Check** the [handover format](../decision-log.md). Try Undo on the named branch. Look for actual checks, what remains unverified and the first decision due.
