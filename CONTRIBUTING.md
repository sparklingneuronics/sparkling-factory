# Contributing to Sparkling Factory

[Sparkling Factory](README.md) · [Guide](GUIDE.md) · [Recipes](examples/workflows/README.md) · [Reference](REFERENCE.md) · [FAQ](FAQ.md)

Keep the runtime lean. Start with a repeatable user problem and the smallest change that addresses it. Use fictional inputs and remove secrets, private logs and customer data.

## Share a workflow

Add a short example to [the collection](examples/workflows/README.md). Include prerequisites, a request someone can paste, the expected result, how to check it and what should wait for approval. Say whether you ran it or are proposing it. For skill combinations, record versions and any overlap with the factory.

<details>
<summary>Copy a recipe template</summary>

```markdown
## Task in the owner’s words

**Status** — Proposed or tested, with versions and date.
**Before you start** — Prerequisites and fictional inputs.

> Paste the exact request here.

**Expect** — What the owner can inspect.
**Check** — How to reproduce success or failure.
**Approval** — What waits for the owner.
```

</details>

## Check a change

From the repository root, use a development environment with Python 3.10+, Node 18+ and Git.

```sh
python -m pip install PyYAML
python tests/release.py
node tests/examples.mjs
```

These tools are only for contributors. Run the [live checks](RELEASE.md) for user-facing changes. In your pull request, describe the observed result, remaining limits and changed files. Include a small screenshot for visual changes.

[Check the artwork on both screen sizes](assets/README.md) · [Review the release checklist](RELEASE.md)
