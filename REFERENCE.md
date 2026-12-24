# Sparkling Factory reference

[Home](README.md) · [Guide](GUIDE.md) · [Recipes](examples/workflows/README.md) · [FAQ](FAQ.md)

[Install](#install) · [First steps](#first-steps) · [Requests](#what-you-say-and-what-runs) · [Workflows](#how-it-goes) · [Files](#what-lands-in-your-project) · [Limits](#what-it-cant-do)

## Install

| What you want to do | What you need |
|---|---|
| Start a project | [Claude Code](https://code.claude.com/docs) 2.1.292 or later and Git. Run `claude --version` in your project folder. |
| Build on a branch | An initial Git commit. Setup can propose one for an empty folder. A remote is optional. |
| Check screens | A running test app and a browser tool for the walker, such as Playwright or agent-browser. Without a tool, the walker reports the missing check. |
| Get a second opinion | A fresh Claude agent, or [Dispatch with Codex](COMPATIBILITY.md#install-a-specialist). Codex is optional. |

Run each line separately in Claude Code to install from `main`. This includes Night Shift.

```text
/plugin marketplace add sparklingneuronics/sparkling-factory
/plugin install sparkling-factory@sparkling-factory
```

If you installed an earlier preview, check the marketplace source in `/plugin`. For local development, replace the first command with `/plugin marketplace add /absolute/path/to/sparkling-factory`.

<details>
<summary>Optional browser tool setup</summary>

Keep your existing browser tool if it works. Otherwise, follow the [agent-browser installation instructions](https://github.com/vercel-labs/agent-browser#installation).

</details>

## First steps

1. **Set up the project once.** Run `/sparkling-factory:setup`. Claude asks up to four questions about the product and its users, how to run and check it, what’s off limits and where you’ll try it. Review the [proposed files](#what-lands-in-your-project) before approving them.
2. **Start each chat.** Run `/sparkling-factory:start` to see what’s done, what’s open and which decisions are yours.
3. **Describe the change.** Claude selects the skills and agents. Review any permission request before starting the app or opening a browser. To try the app on your own phone, ask for a preview on your local network.

## What you say, and what runs

A **skill** gives the main chat instructions for a task. An **agent** works on a separate assignment. After installation, Setup and Start are the only factory commands you need to remember.

| You say | What runs | What you get, and where |
|---|---|---|
| A question: "could we…?", "why?", "your view?" | The main chat | An answer with options; no agent starts |
| A wish, in your words | `decide` | What it understood, a challenge, then one coded question at a time ("BK-1"), logged in `decisions.md` |
| "bk1 a", or "a" when one question is open; a "but" is fine | `decide` | Your answer logged in your words |
| "ask both", "two minds", or a choice that's hard to undo | `second-opinion` with two independent readers | One note in `minds/`: where they agree, where they don't, who has the better evidence |
| A path: "here's the brief: ~/briefs/x.pdf, check it against what we have" | `second-opinion` | A copy in `sources/` (your original stays), read whole; conflicts come back as questions; nothing is built until you ask |
| "mock it", "show me how it would look", then "C2 looks wrong" | `mock` | One HTML file to tap, `mocks/<topic>/index.html`, on a phone and a desktop |
| "score the spec", "compare the two versions" | `mock`, then the scoring workflow | One note in `mocks/<topic>/notes/`: headlines against targets, wrong-state risks, excess taps and the weakest scenarios, which become decisions. AI role-play, not user evidence |
| "build it" | `mock` part 5, then `brief` | A plan page in `plans/` and a go question; on your go, builders (Claude Code's general-purpose agent), each in its own worktree under `.claude/worktrees/`, with a model and effort for the job |
| A wording, a style, a small fix | `brief` | A scoped correction with checks suited to the change |
| A new screen is ready | The `walker` agent; the `blind-reviewer` agent for money, data and privacy | Findings and rechecks, with anything unverified called out |
| A bug, as you'd tell it: "my booking is gone!!" | The `debug` agent, then a builder | The cause, with evidence, before anyone writes a fix |
| "I don't like it" | `decide` or `mock` again | Back to the decision or the mock, not a patch |
| "merge?" | The main chat; on your yes, the `ops` agent | An answer, a question whether ops should prepare it (after a night it's prepared), then a merge question ("MRG-1") with the branch, the files, and which checks ran and which didn't |
| "Pause", "stop everything for now" | The main chat | Where each job stopped and its next step, on the board (`board.md`); a new chat goes on from there |
| "Start the night shift", "I'm going to sleep, go on", "carry on without me", "dark mode" | `night-shift` | Approved or named work continues. Finished jobs are joined on their feature's branch and the merge is prepared; with "keep the branches separate", each job gets its own. `main` and every push wait for your yes. The Shift Plan, Decision Log and Morning Report share one file in `docs/factory/nights/`. Keep Claude Code open and your computer awake. Permissions or usage limits can pause work. |

## How it goes

[New feature](#new-feature) · [Bug fix](#bug-fix) · [Night Shift](#night-shift)

### New feature

You decide which problem to solve. For a consequential choice, Claude can consult a second reader. Use a mock to check a flow or compare designs before committing to the implementation.

```mermaid
flowchart TD
  A["Discuss a change"] --> B["Decide"]
  A -.->|Optional| O["Second opinion"]
  O --> B
  B --> C["Try a mock"]
  C -->|Revise| B
  C -->|Approve the plan| D["Build"]
  D --> E["Independent check"]
  E -->|Fix| D
  E -->|Ready| F["Try the app"]
  F -->|Change the flow| C
  F -->|Accept| G["Ops prepares the merge"]
  G -->|Your explicit approval| M["Merge into main"]
```

A small correction can skip the mock and use the builder’s own targeted checks. A question about a possible change gets an answer before anyone starts work. [Follow the booking example](GUIDE.md#the-mock).

[Try booking a table](https://sparklingneuronics.github.io/sparkling-factory/?path=A1) · [Try a checkout decline](https://sparklingneuronics.github.io/sparkling-factory/checkout.html?path=B1)

### Bug fix

```mermaid
flowchart TD
  B["Report a symptom"] --> D["Reproduce the problem"]
  D -->|Cause unclear| E["Collect more evidence"]
  E --> D
  D -->|Cause identified| F["Fix on a branch"]
  F --> C["Repeat the failing steps"]
  C -->|Still broken| D
  C -->|Pass| T["Try the fix before merge"]
```

[Walk through a phone bug](GUIDE.md#a-bug-from-a-phone) · [Try the lost draft recipe](examples/workflows/README.md#reproduce-a-lost-draft)

### Night Shift

```mermaid
flowchart TD
  S["You start a shift"] --> P["Record jobs and limits"]
  P --> B["Build approved work"]
  B --> R["Check the result"]
  R -->|Fix within limits| B
  B -->|Owner decision needed| D["Log the open question"]
  D --> H["Morning handover"]
  R -->|Done| J["Join the feature's jobs, prepare the merge"]
  J --> H
  R -->|Limit reached| H
  H --> Y["You try it"]
  Y -->|Your explicit approval| M["Merge into main"]
```

A permission request or interruption can pause the shift before a report is written. Keep the computer awake and the session open. [Resume a shift](FAQ.md#what-if-a-shift-stops) · [Inspect a sample handover](examples/decision-log.md)

## What lands in your project

**Setup shows the proposed edits before writing.** Existing project instructions and unrelated settings should stay intact. Review the [setup instructions](plugins/sparkling-factory/skills/setup/SKILL.md) before approving changes.

| Location | Purpose |
|---|---|
| `AGENTS.md` and `CLAUDE.md` | Project facts, checks and rules. Claude reads the reference to `AGENTS.md`. |
| `.claude/settings.json` | Permission prompts and denials from [the proposed rules](plugins/sparkling-factory/skills/setup/guards.md). |
| `.gitignore` | Excludes `.claude/worktrees/`, the working copies builders use. |

**Worktree settings.** Setup records how to use a safe test profile in `AGENTS.md`. Jobs leave local credentials alone and keep timers, outbound messages and real payments disabled. If a necessary profile is missing, the job waits for you to configure it.

Inside **`docs/factory/`**, the files grow as you work.

| When you need… | Look in | What to inspect |
|---|---|---|
| The last decision | `decisions.md` | Your answer and its context |
| What’s going on now | `board.md` | Each unfinished job and question, its state and what it waits for |
| Ideas for later | `backlog.md` | What’s next and what’s on hold |
| A prototype | `mocks/<topic>/index.html` | The paths you can try |
| The approved approach | `plans/` | Scope, risks and rollback |
| An original brief | `sources/` | A copy of the document you supplied |
| Two independent readings | `minds/` | Agreements, disagreements and evidence |
| An overnight handover | `nights/` | Limits, decisions, checks and remaining work |

[How to remove the plugin](FAQ.md#how-do-i-leave) · [Adapt the 19 principles](WAY-OF-WORKING.md)

## What it can't do

**Approvals rely on a combination of instructions and settings.** The rules request confirmation for common merge and push commands and deny some destructive commands. They do not cover every way to change Git history. Check the actual command, protect important branches on your host and keep worktrees separate from live data. Worktrees share Git resources.

**Require the full set of tests in your project, if you want it.** The merge question says which checks ran and which didn’t. It doesn’t stop you. A pre-push hook or a required check in CI does, and the factory never goes around one.

**Limit the work.** You can cap agent starts and concurrency and give Night Shift a cutoff. Model choice, caching, complexity and review depth affect usage. A job already running may finish after the cutoff.

**Choose what to share.** Claude Code uses its configured provider. Dispatch can send project context to OpenAI. Inspect documents before involving an external reader. Copies in `sources/` can be committed with the project records.

**Review the evidence.** The project has no controlled productivity comparison with direct prompting. Simulated user research belongs to a separate effort. See [the marketplace case study](showcase/README.md) for what the figures cover.

## As it is

The plugin is provided as is under the [MIT license](LICENSE), without a support commitment. Claude Code belongs to Anthropic and Codex to OpenAI. This is an independent project.

[Start a project](README.md#quick-start) · [Troubleshoot](FAQ.md) · [Review the release checks](RELEASE.md)
