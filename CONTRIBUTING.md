# Contributing to Sparkling Factory

Keep the runtime lean. Start with a repeatable user problem and the smallest change that addresses it. Use fictional inputs and remove secrets, private logs and customer data.

## Share a workflow

Add a short example to [the collection](examples/workflows/README.md). Include prerequisites, a request someone can paste, the expected result, how to check it and what should wait for approval. Say whether you ran it or are proposing it. For skill combinations, record versions and any overlap with the factory.

## Check a change

Run `python -m pip install PyYAML` in a development environment, then `python tests/release.py` and `node tests/examples.mjs` from the repository root. These tools are only for contributors. Run the [live checks](RELEASE.md) for user-facing changes. In your pull request, describe the observed result, remaining limits and changed files. Include a small screenshot for visual changes.
