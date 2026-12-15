# Sparkling Factory

![Sparkling Factory — You decide, agents build. Talk when you want. Let it work when you don't.](assets/hero.svg)

A Claude Code plugin for one person building a product. Talk in your own words. Claude challenges ideas, asks one question at a time, shows you clickable mocks, and sends agents to build and check the work.

When you leave, the factory can keep working on agreed features, make reversible decisions on your behalf and record why. When you return, you try the software and review the decisions. Merges into your main branch wait for your yes.

**No workflows to memorize. No agents to manage. No extra orchestration service.**

[Quick start](#quick-start) · [A real project](showcase/README.md) · [Follow the booking app chat](GUIDE.md) · [How it works](REFERENCE.md)

## Just talk

**You:** guests book a table on their phone, the host sees the evening on a laptop\
**Claude:** BK-1: booked at once, or does the host say yes? (a) At once for small groups, bigger ones wait for the host (recommended) · (b) everything at once\
**You:** a. mock it, phone and laptop\
**You:** looks safe. build it\
**You:** going to sleep. dark mode for the booking

[The guide](GUIDE.md) follows the booking app trial as a shortened chat, including the bugs its reviewers found and what happened while the owner was away.

## Quick start

In Claude Code, in your project's folder:

```
/plugin marketplace add sparklingneuronics/sparkling-factory
/plugin install sparkling-factory@sparkling-factory
```

Then:

1. **Once per project:** `/sparkling-factory:setup`. It reads the project and asks up to four questions. Nothing is overwritten without asking.
2. **At the start of each chat:** `/sparkling-factory:start`. It picks up the project's records and tells you what is waiting.
3. **Then talk.** A question gets an answer, a wish gets discussed, a bug gets investigated.

You need Claude Code 2.1.292 or later, Git and a first commit (setup can make it). For screen-based apps, install a browser tool for the walker. An empty folder works too. [Full prerequisites, optional Codex and permissions](REFERENCE.md#install).

## One conversation. Two ways to work.

![Together: discuss, decide, mock and try. Away: continue agreed work, make reversible decisions, build, review, repair and log reasons. Both lead to working software and your final say.](assets/two-modes.svg)

## Try it before it exists

Say “mock it” and tap through the proposed flow before agents write application code. Compare variants at the same moment, switch between roles and devices, and point to a specific step that feels wrong.

[Open the included HTML example](skills/mock/example.html) by downloading the file and opening it locally in a browser. Press Next, switch variants and try the paths. The walker later compares the running application against the accepted mock.

## While you're away

Say “I'm going to sleep, go on” or “dark mode”. The factory continues only work you've approved or named. It makes reversible decisions within the agreed limits, checks the work and records decisions, alternatives and reasons. Merges, money, irreversible changes and questions of taste wait.

![Illustrative decision log: two reversible checkout decisions are recorded with reasons; the unresolved money decision waits for the owner.](assets/decision-log.svg)

[Read the complete illustrative night log](examples/decision-log.md). Keep Claude Code open and the computer awake; a permission prompt or usage limit can interrupt work.

## Built with Sparkling Factory

![Real mobile marketplace project: 496K production-code lines, 398K test-code lines, about 2,780 development runs and 17 peak concurrent agents.](assets/project-scale.svg)

These are project-reported figures from building a substantial application, not a benchmark against other agents. The simulation harness is excluded. [Read the case study and counting notes](showcase/README.md).

## Under the hood

The main chat coordinates work without writing application code. Builders use separate Git worktrees. A walker tries new or changed flows as a user would; a blind reviewer checks changes where money, data or privacy are at risk. Small fixes get lighter checks. Optional Codex offers an independent second opinion.

The repository is the memory: decisions, backlog, mocks, plans and night logs. Corrections can become project rules that future agents follow.

[What you say, and what runs](REFERENCE.md#what-you-say-and-what-runs) · [The 18 rules](WAY-OF-WORKING.md) · [What lands in your project](REFERENCE.md#what-lands-in-your-project)

## Limits and trust

This is mostly written guidance followed by a strong model, not a deterministic orchestrator. Git worktrees are not security sandboxes. Permission patterns ask before ordinary merges and pushes, but are not an unbreakable lock; protect important branches on your Git host. Agents can use substantial Claude capacity. The factory has been used on substantial applications, but its comparative speed and cost have not been independently measured.

Optional Codex sends relevant project files to OpenAI. External documents copied into the factory's records may be committed with those records; do not provide confidential material unless you have checked what can be stored, committed and sent. [Full limitations and cleanup instructions](REFERENCE.md#what-it-cant-do).

Shared as it is, with no support. Copy it, change it, make it yours. [MIT license](LICENSE). Claude Code is Anthropic's product and Codex is OpenAI's; this project belongs to neither.
