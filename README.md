![Sparkling Factory — You decide, agents build. Talk when you want. Let it work when you don't.](assets/hero.svg)

**A lean dark software factory for one person building a product in Claude Code.** Talk through an idea, try a clickable mock, then let agents build it and check each other's work. You decide what merges.

**Night Shift** keeps approved work moving while you're away. Come back to a branch you can try, a record of what changed and the next decision that needs you.

[Quick start](#quick-start) · [Night Shift](#night-shift) · [A real project](showcase/README.md) · [Follow the booking app chat](GUIDE.md) · [How it works](REFERENCE.md)

## Just talk

**You:** guests book a table on their phone, the host sees the evening on a laptop\
**Claude:** BK-1: booked at once, or does the host say yes? (a) At once for small groups, bigger ones wait for the host (recommended) · (b) everything at once\
**You:** a. mock it, phone and laptop\
**You:** looks safe. build it\
**You:** start the night shift. finish the booking fixes and leave the merge for me.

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

## One conversation. An entire software team.

![The owner talks to a main chat, which coordinates build, mock, review, debug and ops work.](assets/two-modes.svg)

**Together:** discuss ideas, decide what matters, tap through a mock and give feedback. **On Night Shift:** the same team builds, reviews, repairs and logs its delegated decisions.

## Try it before it exists

Say “mock it” and tap through the proposed flow before agents write application code. Compare variants at the same moment, switch between roles and devices, and point to a specific step that feels wrong.

[Open the included HTML example](skills/mock/example.html) by downloading the file and opening it locally in a browser. Press Next, switch variants and try the paths. The walker later compares the running application against the accepted mock.

## Night Shift

> **You** — Start the night shift. Finish the booking fixes and leave the merge for me.

The **Shift Plan** lists what can go ahead, what must wait, the agent limits and when to stop. Agents build and check only the work you've approved or named. The **Decision Log** records reversible choices and why they were made. Merges, pushes, real payments, irreversible changes and questions of taste wait for you.

![Night Shift in the booking trial. 213 tests passed and six decisions were logged. The merge waited for the owner.](assets/night-shift.svg)

**Morning Report** · [From the booking app trial](GUIDE.md#night-shift)

The host could undo an arrival, mark a table free when guests left and see upcoming evenings. The branch was ready to try. One product question was still open.

> Should the host be able to enter bookings taken over the phone?

[See a sample shift from plan to report](examples/decision-log.md) using a fictional checkout. Keep Claude Code open and your computer awake. A permission prompt or usage limit can pause the shift.

## Built with Sparkling Factory

![Real mobile marketplace: 496K production code lines, 398K test code lines, about 2,780 development runs, 17 peak concurrent agents and 3,888 product and test files.](assets/project-scale.svg)

These are project-reported figures from building a substantial application, not a benchmark against other agents. The simulation harness is excluded. [Read the case study and counting notes](showcase/README.md).

## Bring your own skills

Sparkling Factory uses Claude Code, Git and files in your project. There’s no separate orchestration service to run. If you already use specialist skills, give them a specific job and bring the result into the conversation.

> Use my accessibility review to check the booking mock. Show me where a guest using a keyboard gets stuck before we build.

For a second opinion, the optional [dispatch plugin](https://github.com/sparklingneuronics/sparkling-skills) can ask Codex independently. Without it, a fresh Claude agent takes the second look.

## Under the hood

The main chat coordinates work without writing application code. Builders use separate Git worktrees. A walker tries new or changed flows as a user would; a blind reviewer checks changes where money, data or privacy are at risk. Small fixes get lighter checks.

The repository is the memory: decisions, backlog, mocks, plans and Night Shift reports. Corrections can become project rules that future agents follow.

[What you say, and what runs](REFERENCE.md#what-you-say-and-what-runs) · [The 18 rules](WAY-OF-WORKING.md) · [What lands in your project](REFERENCE.md#what-lands-in-your-project)

## Limits and trust

This is mostly written guidance followed by a strong model, not a deterministic orchestrator. Git worktrees are not security sandboxes. Permission patterns ask before ordinary merges and pushes, but are not an unbreakable lock; protect important branches on your Git host. Usage varies with the task, models and depth of review. You can limit how many agents run at once. Comparative speed has not been independently measured.

Optional Codex sends relevant project files to OpenAI. External documents copied into the factory's records may be committed with those records; do not provide confidential material unless you have checked what can be stored, committed and sent. [Full limitations and cleanup instructions](REFERENCE.md#what-it-cant-do).

Shared as it is, with no support. Copy it, change it, make it yours. [MIT license](LICENSE). Claude Code is Anthropic's product and Codex is OpenAI's; this project belongs to neither.
