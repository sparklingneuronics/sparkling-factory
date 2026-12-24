# <Project>

<!-- sparkling-factory:start -->
## The project

- **What it is, and for whom:** <one sentence, with the roles>
- **Main branch:** <main>
- **Start it:** `<command>`, then open <an address the owner's own device can open>
- **Check it:** quick: `<command>` (the tests of what changed, types, style); full: `<command>`, once, before something big is merged
- **A job's own database:** `<command that makes one and points the job's settings at it>`, `<command that drops it>`
- **Listing the job databases** (for the board check): `<a command that only reads, one name per line>`, or none
- **A job’s settings:** <approved test profile or none needed>. Disable timers, outbound messages and real payments. If the safe profile is missing, stop and ask the owner to configure it.
- **How people use it:** <phone or desktop, size, browser>. **How an agent can use it:** <browser tool and test role>
- **Off limits without a yes:** <running servers, real data, folders>
- **A mistake really hurts in:** <money, people's data, privacy: the parts and folders>
- **After a merge:** <nothing, or push, deploy>. Stored data changes before the merge

## How we work

We use the Sparkling Factory plugin. The main chat starts every session with `/sparkling-factory:start`. Every agent follows these:

1. The owner decides. A question gets an answer, not a build.
2. A yes covers only what it names. Every merge into the main branch needs its own, and so does every push, except the push of a merge when "After a merge" above says to push.
3. Nobody works in the main folder: one worktree per job, and its own database if it needs one, never one that others use. The exception is `docs/factory/`, which holds the records.
4. Change files with the editing tools (Edit, Write), an append too, not with shell commands (no `tee`, `>>`, `sed -i`, heredoc into a file). Keep commands short and plain: no script written inline, no long chain. Never `git stash`, `reset --hard`, `clean`, a forced push, `--no-verify` or a command that deletes: a file a job removes goes with `git rm`. Only `ops` may join two or three git commands with `&&`, so they stop at the first failure, and clean up after a merge: `git worktree remove` of a clean worktree and `git branch -d`, never `-D`. Stop only programs you started, by process id. A command refused for its form (too long, chained, a script inline) is sent again plainly, split up, the same commands. A command refused for what it does is an answer: stop, report it, and never look for another way round.
5. Nothing that works today is removed or changed beyond the request without asking.
6. Evidence before a fix. "Should work" means it wasn't checked.
7. Who built it doesn't judge it.
8. Reports: ten lines at most, ending with **See it:** where to look and what to tap.
9. Passwords, keys and people's private data are never printed, sent to another service, or copied into a worktree.
10. Records: a job keeps one journal, `docs/factory/journal/<job>.md`, in its branch. While it works, it is a running log, a short dated line at each milestone. At the end, a short handover block. `ops` keeps its own, `ops.md`, a state page it rewrites (not a log, no handover) and writes before it stops, also after a refusal. A report in chat is ten lines; the details go into the journal.

<!-- sparkling-factory:end -->

## Our own rules

The owner's corrections, newest first, each as narrow as it was said. A new rule on the same subject replaces the old one. They win over the plugin's way of working.

| Date | Rule | Why |
|---|---|---|
