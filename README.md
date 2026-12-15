![Sparkling Factory. You decide. Agents build. A lean dark software factory for Claude Code.](assets/hero.svg)

**Sparkling Factory** is a Claude Code plugin for solo product builders. Try a clickable mock before agents write code. Leave approved work to **Night Shift** and come back to a branch you can test, a record of what changed and the decisions that still need you.

It runs inside Claude Code with Git and project files. Bring the skills you already use. You decide what reaches your main branch.

[Quick start](#quick-start) · [Interactive demo](docs/index.html) · [Night Shift](#night-shift) · [Bring your own skills](#bring-your-own-skills) · [Reference](REFERENCE.md)

## Catch the wrong idea before you build it

A host taps **Give away** on a busy Friday and releases the wrong table. How do they get the booking back? In the booking app trial, the owner caught that gap in the mock. The next version had **Undo** before the first build.

![Illustrated walkthrough. A host releases a table accidentally, requests Undo, restores the booking and leaves approved fixes for Night Shift.](assets/booking.gif)

**[Try the interactive version](docs/index.html)** · Download the HTML file and open it in a browser. Release table 08, try Undo and decide whether hosts can take bookings by phone. Use **Back** to see how the other answer changes the next brief. The walkthrough runs offline. Both endings are illustrative. [Read the original trial](GUIDE.md#the-mock).

## Night Shift

> Start the night shift. Finish the approved booking fixes. Stop by 7 am, run at most two agents at once and leave the merge for me.

The **Shift Plan** lists the jobs, limits and stopping point. Agents work in separate branches and check the results. The **Decision Log** records reversible choices, alternatives and reasons. Merges, pushes, real payments, messages to customers and questions of taste wait.

![Morning Report from the booking trial at 05:37. 213 tests passed, six decisions were logged, nothing merged. Should hosts be able to enter phone bookings?](assets/night-shift.svg)

[That morning](GUIDE.md#night-shift), the owner could try Undo for arrivals, mark tables free after guests left and review upcoming evenings. The report led straight to a product decision. [See the complete report format](examples/decision-log.md) in a fictional checkout example.

Keep Claude Code open and the computer awake. A permission prompt or usage limit can pause a shift. Agent limits control concurrency and total starts. [How to resume](FAQ.md#what-if-a-shift-stops).

## Quick start

Testing the launch branch? [Install from your local checkout](REFERENCE.md#install) to get this version. The commands below use the default branch.

Open Claude Code in your project folder. Use Claude Code 2.1.292 or later and Git. Setup can initialise an empty project and offer to make the first commit. A browser tool is needed to check screens. [Prerequisites and local installation](REFERENCE.md#install).

```text
/plugin marketplace add sparklingneuronics/sparkling-factory
/plugin install sparkling-factory@sparkling-factory
```

1. Run `/sparkling-factory:setup` once per project. Review the proposed files.
2. Run `/sparkling-factory:start` at the beginning of each chat.
3. Talk in your own words. Try a mock first.

> Guests book on a phone. The host sees tonight's tables on a laptop. Show me what happens if the host releases the wrong table. Stop after the mock.

Open the HTML file Claude gives you. Press **Next**, point out anything that feels wrong, then say **build it** when you're ready. [Follow the entire conversation](GUIDE.md).

## How it works

![The owner decides, agents build in isolated branches, separate reviewers check the work, and the owner approves the main-branch merge.](assets/two-modes.svg)

A builder works in its own Git worktree. A separate agent tries the product as a user would. Changes involving money, data or privacy get a blind review. Small fixes take a shorter route.

**Why check after the tests pass?** In the [booking trial](GUIDE.md#from-the-mock-to-a-build), reviewers found four problems while the tests were green. One dropped connection lost an allergy note. Another screen promised a table that was already occupied.

<details>
<summary><strong>Six principles behind the factory</strong></summary>

1. Challenge the idea while it is easy to change.
2. Try the important interactions before implementation.
3. Give each builder a clear job and a separate workspace.
4. Have someone else check the result.
5. Keep decisions and reasons in the project for the next chat.
6. Let the owner decide what reaches the main branch.

[Read the 18 operating rules](WAY-OF-WORKING.md) · [See the complete workflow](REFERENCE.md#how-it-goes)
</details>

## Bring your own skills

Give a specialist one job. The factory keeps track of the brief, review and handover without a separate orchestration service.

> Use my frontend design skill on the host screen. Keep the approved booking rules. Show me two layouts before building.

[Pair a skill with a task](examples/workflows/README.md) · [Check compatibility](COMPATIBILITY.md) · [Try six checkout scenarios](skills/mock/example.html)

For a second opinion, optional [Dispatch](https://github.com/sparklingneuronics/sparkling-skills) passes the brief to Codex. Without it, a fresh Claude agent takes a second look.

## Built with Sparkling Factory

![One mobile marketplace. 496K production lines, 398K test lines, roughly 2,780 development agent runs, 17 peak concurrent agents and 3,888 files.](assets/project-scale.svg)

These owner-reported figures describe project scale. They exclude the identified simulation harness and do not measure speed or quality. [Read the case study and counting notes](showcase/README.md).

## Before you delegate

The factory relies on model instructions and Claude Code permissions. Git worktrees share repository resources. Permission patterns cover common commands and can miss others. Protect important branches on your Git host. Usage varies with scope, models and review depth.

Optional Codex sends relevant files to OpenAI. Project records can include copies of documents you supply and can be committed. Check what may be shared before adding sensitive material.

[FAQ and troubleshooting](FAQ.md) · [Files, permissions and removal](REFERENCE.md#what-lands-in-your-project) · [Contribute a workflow](CONTRIBUTING.md) · [MIT license](LICENSE)

Independent project. Claude Code belongs to Anthropic and Codex to OpenAI.
