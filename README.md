# Sparkling Factory

**You decide, agents build.** A small Claude Code plugin with one way of working for one person and many agents: 18 written rules, seven skills, four agents, and a template and an example for clickable mocks.

It suits you if you build a product with Claude Code, you make the decisions, and you'd rather tap a screen than read a diff. It's too much for a script or a one-off fix.

**New here?** [The guide](GUIDE.md) follows a working day, from a wish to a merge, with real examples.

```mermaid
flowchart TD
  SU["setup<br/>once"] -.-> ST["start<br/>every chat"]
  ST --> I["Idea<br/>challenged, researched"]
  I --> T["TWO MINDS<br/>Claude and Codex, apart"]
  DOC["A document from outside,<br/>or users' feedback"] -.-> T
  T --> D["Decision<br/>one at a time"]
  D --> M["MOCK<br/>you tap it"]
  M -->|"not what I meant"| D
  M -->|"yes"| P["Plan page, the seven steps<br/>your go"]
  P --> B["Build<br/>one worktree per job"]
  ST -.->|"a small change: no mock"| B
  BUG["A bug"] -.-> DBG["debug<br/>finds the cause"]
  DBG -.->|"then a fix"| B
  B --> V["SEPARATE<br/>REVIEWERS"]
  V -->|fix| B
  V -.->|"a small fix"| F["A fresh, cheaper agent"]
  F -.-> V
  V --> L["You look"]
  L -->|"don't like it"| D
  L -->|"ops prepares, your yes"| G["Merge"]
  Q["You ask: merge?"] -.-> A["An answer and a question<br/>nothing starts"]
  A -.->|"your word"| G
  N["You leave:<br/>dark mode"] -.->|"approved work goes on"| B
  N -.->|"merges wait for you"| L
```

## The four main ideas

**A mock before code.** For a new flow, an agent makes one HTML file that looks like your app, on a phone and on a desktop, and works when you tap it. A small floating window holds the paths, short stories such as "B1 · The card is declined, and another one works". Pick one and walk it with Previous and Next, or tap in the app itself; behind "change" you switch the variant, or the person if there are several. You find out it's the wrong idea before anyone builds it. A yes to a mock is not yet a go to build: between the two come seven steps, in the mock skill's part 5 (what is taken over, where every function of today's screens went, the plan, your go, and a walk through every path at the end). [Open the example](skills/mock/example.html) in a browser and press Next: it's a small checkout, on one page or step by step.

**Two minds.** For a choice that matters, Claude and Codex get the same brief and answer without seeing each other. You get one note: where they agree, where they don't, and who has the better evidence. A document from outside is read the same way ([below](#a-document-from-outside)).

**Separate reviewers.** Whoever built it doesn't judge it. The *walker* uses the running app as your users would. The *blind reviewer* gets the spec and the code, never the builder's report. *Debug* finds the cause before anyone writes a fix. Checks fit the change: a small fix gets a quick check, and the full set runs once, when something big is done.

**Dark mode.** You leave, the work goes on, at once: what you've already approved, and what you name as you go. One page says what goes on, what waits, the limit and the end. In the morning there's a log of every decision taken for you, with its reasons. Merges and questions of taste wait for you. [A night's log](examples/decision-log.md) shows what that looks like.

## Install

You need [Claude Code](https://code.claude.com/docs) 2.1.292 or later (from then on it can start an agent at a chosen effort) and git. In Claude Code, two lines, one after the other: the first adds the marketplace, the second installs the plugin:

```
/plugin marketplace add sparklingneuronics/sparkling-factory
/plugin install sparkling-factory@sparkling-factory
```

Instead of the address, you can give the path of a folder you've downloaded (a relative path starts with `./`).

**Codex is optional.** It comes through a separate plugin, [dispatch](https://github.com/sparklingneuronics/sparkling-skills), which runs OpenAI's Codex CLI from inside Claude Code:

```
/plugin marketplace add sparklingneuronics/sparkling-skills
/plugin install dispatch@sparkling-skills
```

You also need the [Codex CLI](https://github.com/openai/codex), signed in with `codex login`. Codex then reads your project's files, so they go to OpenAI. **Without Codex,** a second, fresh Claude agent gets the same brief. That's weaker, because it's the same maker's model.

## First steps

The example is the checkout from the mock. Use your own project and words. An empty folder will do: the first build then creates the app.

1. **Set up, once per project.** Type `/sparkling-factory:setup`. It looks at the project, asks up to four questions (among them a quick check and the full set) and adds a few files. It never overwrites one without asking.
2. **Start.** Type `/sparkling-factory:start`, now and at the start of every new chat. It says where things stand and what waits for you, and tells you when the first commit is missing.
3. **One question.** *"Should the checkout be one page, or step by step?"* You get a short scenario and the options, each on its own line with what it costs; the recommended one comes first, as (a), marked "(recommended)" with its reason, under a code such as `CHK-2`. Answer "CHK-2 (a)". It goes into the log in your own words.
4. **One mock.** *"Mock it."* After your go, or at once because you asked for it, an agent builds it. Open the file, walk a path, and say what's wrong: "B1 looks wrong" is enough. To try it on your phone, say so: the computer then shows it in your home network, and the phone opens the address in its browser.
5. **One build.** *"Build it."* You hear which jobs would start, with which models, and say go. The agent works in its own copy of the project (a git worktree), then the walker tries it, if a screen or a flow is new or changed. For a project with screens the walker needs a browser tool (agent-browser or Playwright), and Claude Code asks before agents start your app or open a browser: say yes, or they stop.
6. **One merge.** You look at the running app first. Say "merge?" and you're asked first whether the ops agent should prepare it; then you get the merge question, with its tip, files and checks. You say yes, and it merges.

You don't need to remember the commands. Say "mock this", "ask both", "I'm going to sleep, go on", and Claude picks the right skill. All of them:

| Skill | What it's for |
|---|---|
| `setup` | Once per project: the questions and the files |
| `start` | Every new chat: where things stand |
| `decide` | One decision at a time, with a code, and the log |
| `second-opinion` | Two minds on one brief, or on a document from outside |
| `mock` | A clickable mock |
| `brief` | Handing a job to an agent, and to the next one |
| `dark-mode` | Working while you're away |

The agents: `ops` merges and cleans up, one at a time; `walker` uses the app as your users would; `blind-reviewer` reads a branch against its spec, for money, data and privacy; `debug` finds a bug's cause and changes nothing. The main chat starts them when they're needed.

## A document from outside

A brief, a spec or a report from somebody else. Put the file into `docs/factory/sources/`, or give its path in the chat, and say: *"Read this with both minds and compare it with what we decided."* The main chat files it unchanged and reads it whole. What comes back: one note where Claude and Codex went through it decision by decision (fits, fits if changed, conflicts, fills a gap), the conflicts as questions one at a time, and after your answers one table, "the document says / decided". Nothing is built from it until you ask. [The guide's example](GUIDE.md#5-a-document-from-outside) shows it whole.

## What lands in your project

`AGENTS.md` gets the facts about your project and a few standing rules, and a one-line `CLAUDE.md` points to it. `.gitignore` gets `.claude/worktrees/`, where the agents' copies of the project live. `.claude/settings.json` gets the guard rules described below. If something in your project acts by itself (timers, e-mail, payments), `scripts/job-settings.sh` is added too. Everything else goes into `docs/factory/`: decisions, the backlog, mocks, plans, sources, second opinions, journals and nights. To leave, delete that folder, the marked part of `AGENTS.md`, the `@AGENTS.md` line in `CLAUDE.md`, the `.claude/worktrees/` line in `.gitignore` and `scripts/job-settings.sh`, the guard rules in `.claude/settings.json` (listed in the plugin's `templates/settings.json`), and remove the plugin. Until the rules are out, Claude Code still asks you at each merge and push they match.

**Read next:** [the way of working](WAY-OF-WORKING.md), the 18 rules in about six minutes. Change the ones that don't suit you, in your project's `AGENTS.md`: what's written there wins.

## What it can't do

*These are mostly written rules that a strong model follows. They grew in one project, with one person who answered many questions a day. They don't replace your judgement, and nobody has measured that this is faster than a simpler set-up.*

Two things to know before you rely on it:

- **A merge and a push are asked, not locked.** `/sparkling-factory:setup` adds a few rules to your project's `.claude/settings.json`: Claude Code asks you before a `git merge` written the usual way (inside a worktree too) or with `-C` and your main folder, and before every push (in auto mode too, says its documentation), and refuses a forced push, `git stash`, `git reset --hard`, `git clean`, `pkill` and `killall`. They match the command as it is usually written, not `bash -c '…'`, `git pull` or `git branch -f`, and not a yes given by habit. The ops agent is still told to wait for your yes. If `main` goes straight to your users, protect the branch on your git host as well.
- **Many agents use a lot of your plan.** You hear an estimate before anything big starts. It's a guess, not a limit. As an example, one small wish (a tiny page, with a mock, a build, two reviews and a merge) took about 45 minutes of work and about 1.2 million new tokens, plus about 18 million read from cache. That was one run, in one small project.

Not here yet: simulated users as one more reviewer. They belong to a separate project, Sparkling Humanics.

## As it is

Shared as it is, with no support. Copy it, change it, make it yours. [MIT licence](LICENSE).

Claude Code is Anthropic's product and Codex is OpenAI's. This project belongs to neither.
