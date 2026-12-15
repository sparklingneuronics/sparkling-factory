# Sparkling Factory

**You decide, agents build.** A Claude Code plugin for one person building a product: you answer one question at a time and tap a clickable mock, agents build in their own copies of the project, other agents review the work, and nothing merges without your yes.

**You:** guests book a table on their phone, the host sees the evening on a laptop\
**Claude:** BK-1: booked at once, or does the host say yes? (a) At once for small groups, bigger ones wait for the host (recommended) · (b) everything at once\
<sub>`→ decide`</sub>\
**You:** a. mock it, phone and laptop\
<sub>`→ mock`</sub>\
**You:** looks safe. build it\
<sub>`→ brief: a builder in its own worktree · walker and blind-reviewer check its work`</sub>\
**You:** like it. merge?\
<sub>`→ ops prepares the merge, then waits for your yes`</sub>

[The guide](GUIDE.md) is that booking app's whole run, told as the chat that built it. It's too much for a script or a one-off fix.

## Install

**Before you start:**

- [Claude Code](https://code.claude.com/docs) 2.1.292 or later (`claude --version` shows yours), opened in your project's folder. An empty folder will do: the first build creates the app.
- git, and a first commit: agents build in worktrees, and a worktree starts from a commit. `setup` offers to make it.
- For an app with screens, a browser tool for the walker: agent-browser (`npm i -g agent-browser`, then `agent-browser install`) or Playwright. Without one, the walker says so and stops.
- Codex, optional (below).
- Where things appear: `docs/factory/` in your project, with `decisions.md` and `backlog.md` (what's decided, what waits for you), `mocks/`, `plans/`, `sources/` (documents you gave it), `minds/` (second opinions) and `nights/`.

In Claude Code, one line after the other (instead of the address, a downloaded folder's path works, starting with `./` if relative):

```
/plugin marketplace add sparklingneuronics/sparkling-factory
/plugin install sparkling-factory@sparkling-factory
```

**Codex is optional.** The separate plugin [dispatch](https://github.com/sparklingneuronics/sparkling-skills) runs OpenAI's [Codex CLI](https://github.com/openai/codex) (signed in with `codex login`) from Claude Code: `/plugin marketplace add sparklingneuronics/sparkling-skills`, then `/plugin install dispatch@sparkling-skills`. Your project's files then go to OpenAI. Without it, a second, fresh Claude agent answers instead: weaker, being the same maker's model.

## First steps

1. **Set up, once per project.** Type `/sparkling-factory:setup`. It looks at the project and asks up to four questions: what it is and for whom, how it's started and checked, what's off limits, and where you look at results. It adds a few files and never overwrites one without asking.
2. **Start.** Type `/sparkling-factory:start`, now and at the start of every new chat. It says where things stand and what waits for you.
3. **Then talk.** Those are the only two commands. After them, say what you want in your own words, and the main chat picks what runs, as in the table below. Claude Code asks before agents start your app or open a browser: say yes, or they stop. To look on your phone, say so: the computer then shows the app in your home network.

## What you say, and what runs

A skill is instructions the main chat follows; an agent is a separate worker it starts.

| You say | What runs | What you get, and where |
|---|---|---|
| A question: "could we…?", "why?", "your view?" | The main chat | An answer with options; no agent starts |
| A wish, in your words | `decide` | What it understood, a challenge, then one coded question at a time ("BK-1"), logged in `decisions.md` |
| "bk1 a", or "a" when one question is open; a "but" is fine | `decide` | Your answer logged in your words |
| "ask both", "two minds", or a choice that's hard to undo | `second-opinion`: Claude and Codex, apart | One note in `minds/`: where they agree, where they don't, who has the better evidence |
| A path: "here's the brief: ~/Downloads/x.pdf, check it against what we have" | `second-opinion` | A copy in `sources/` (your original stays), read whole; conflicts come back as questions; nothing is built until you ask |
| "mock it", "show me how it would look", then "C2 looks wrong" | `mock` | One HTML file to tap, `mocks/<topic>/index.html`, on a phone and a desktop |
| "build it" | `mock` part 5, then `brief` | A plan page in `plans/` and a go question; on your go, builders (Claude Code's general-purpose agent), each in its own worktree under `.claude/worktrees/`, with a model and effort for the job |
| A wording, a style, a small fix | `brief` | A builder, at once |
| Nothing: a build is done | The `walker` agent; the `blind-reviewer` agent for money, data and privacy | What doesn't work, fixed before you look |
| A bug, as you'd tell it: "my booking is gone!!" | The `debug` agent, then a builder | The cause, with evidence, before anyone writes a fix |
| "I don't like it" | `decide` or `mock` again | Back to the decision or the mock, not a patch |
| "merge?" | The main chat; on your yes, the `ops` agent | An answer, a question whether ops should prepare it, then a merge question ("MRG-1") with the branch, files and checks |
| "I'm going to sleep, go on", "dark mode" | `dark-mode` | Work goes on while you're away (dark mode isn't the colour theme): approved work only, merges and questions of taste wait; a page in `nights/` and a log of every decision taken for you. Keep the computer awake and the Claude Code session open; a permission question pauses it until you're back |

## How it goes

```mermaid
flowchart TD
  SU["setup<br/>once"] -.-> ST["start<br/>every chat"]
  ST --> I["Idea<br/>challenged, researched"]
  I --> T["SECOND OPINION<br/>Claude and Codex, apart"]
  DOC["A path you give:<br/>a document, notes, feedback"] -.-> T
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
  L -.->|"something's wrong"| BUG
  L -->|"you like it"| Q["You ask: merge?"]
  Q --> A["Claude answers, then asks:<br/>should ops prepare it?"]
  A -->|"ops prepares, your yes"| G["Merge"]
  N["You leave:<br/>dark mode"] -.->|"approved work goes on"| B
  N -.->|"merges wait for you"| L
```

A mock shows a wrong idea before anyone builds it: [open the example](skills/mock/example.html) in a browser and press Next. Whoever built something never judges it, and checks fit the change: a small fix gets a quick check, the full set runs once, when something big is done. [A night's log](examples/decision-log.md) shows what dark mode leaves you in the morning.

## What lands in your project

`AGENTS.md` gets the facts about your project and a few standing rules; a one-line `CLAUDE.md` points to it. `.gitignore` gets `.claude/worktrees/`, `.claude/settings.json` the guard rules below, and, if something acts by itself (timers, e-mail, payments), `scripts/job-settings.sh` is added. The rest goes into `docs/factory/`. To leave, delete that folder, those lines and that script, the guard rules (listed in the plugin's `templates/settings.json`), and remove the plugin.

**Read next:** [the way of working](WAY-OF-WORKING.md), the 18 rules in about six minutes. Change the ones that don't suit you, in your project's `AGENTS.md`: what's written there wins.

## What it can't do

*These are mostly written rules that a strong model follows. They grew in one project, with one person who answered many questions a day. They don't replace your judgement, and nobody has measured that this is faster than a simpler set-up. Simulated users as one more reviewer belong to a separate project, Sparkling Humanics.*

- **A merge and a push are asked, not locked.** `setup` adds rules to your project's `.claude/settings.json`: Claude Code asks you before a `git merge` written the usual way (inside a worktree too) or with `-C` and your main folder, and before every push (in auto mode too, says its documentation), and refuses a forced push, `git stash`, `git reset --hard`, `git clean`, `pkill` and `killall`. They catch only the usual way of writing a command: `bash -c '…'`, `git pull` and `git branch -f` get past them, and so does a yes given by habit. The ops agent is still told to wait for your yes. If `main` goes straight to your users, protect the branch on your git host as well.
- **Many agents use a lot of your Claude usage.** You hear an estimate before anything big starts. It's a guess, not a limit. As an example, one small wish (a tiny page, with a mock, a build, two reviews and a merge) took about 45 minutes of work and about 1.2 million new tokens, plus about 18 million read from cache. That was one run, in one small project.

## As it is

Shared as it is, with no support. Copy it, change it, make it yours. [MIT licence](LICENSE).

Claude Code is Anthropic's product and Codex is OpenAI's. This project belongs to neither.
