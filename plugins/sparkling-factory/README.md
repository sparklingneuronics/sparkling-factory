# Sparkling Factory

Plan a change in Claude Code, try it in a clickable mock, and review the result before merging. The plugin includes seven skills and four agents. You need Git and a project with an initial commit for worktree builds.

## Getting started

In Claude Code, run the following command.

```text
/plugin install sparkling-factory --marketplace sparklingneuronics/sparkling-factory
```

Run `/sparkling-factory:setup` once per project. Review the proposed project rules and permission changes before approving them.

Run `/sparkling-factory:start` at the start of each chat. Try asking “Show me two ways a customer could recover from a declined payment.” Use fictional data. A mock approval covers the design only. Building, merging and pushing are separate decisions.

## Optional features

Night Shift continues only approved work within the limits you set. It joins the finished jobs of a feature on its own branch, prepares the merge and records what still needs your review. `main` and every push wait for your yes.

For independent review, two Claude readers work by default when Dispatch is unavailable. The [optional Dispatch pairing](https://github.com/sparklingneuronics/sparkling-factory/blob/main/COMPATIBILITY.md#install-a-specialist) can share project context with OpenAI. Check what may leave the project before using it.

[Guide](https://github.com/sparklingneuronics/sparkling-factory/blob/main/GUIDE.md) · [MIT license](LICENSE)
