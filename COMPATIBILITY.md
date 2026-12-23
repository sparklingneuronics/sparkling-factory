# Pairing skills with Sparkling Factory

[Sparkling Factory](README.md) · [Guide](GUIDE.md) · [Recipes](examples/workflows/README.md) · [Reference](REFERENCE.md) · [FAQ](FAQ.md)

[Choose a skill](#choose-a-skill) · [Install](#install-a-specialist) · [Flow scoring](#flow-scoring) · [Verification](#what-the-release-checks-cover) · [Local trial](#check-a-combination-locally)

Give each specialist a specific task and an output you can inspect. Keep the factory responsible for approvals, branches and handover.

<picture>
  <source media="(max-width: 640px)" srcset="assets/specialists-mobile.svg">
  <img src="assets/specialists.svg" alt="A design skill compares layouts, a testing skill replays an issue and Dispatch can get a second opinion. You control approval.">
</picture>

## Choose a skill

| Specialist | Where it fits | Boundary to check |
|---|---|---|
| **Review** · [Dispatch / Codex](https://github.com/sparklingneuronics/sparkling-skills/blob/main/plugins/dispatch/skills/codex/SKILL.md) | The built-in second opinion sends one brief to two independent readers. Gemini, also through Dispatch, can be a third. | Use read-only mode. Check what may leave the project. Without Dispatch, label the second Claude answer honestly. |
| **Design** · [Anthropic Frontend Design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | Ask for typography, hierarchy and layout guidance on a specific mock. | Keep the approved flow and its error cases. Limit implementation to the assigned builder. |
| **Testing** · [Anthropic Webapp Testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) | Ask for an independent Playwright check of a running test application. | Use the supplied test URL. Avoid duplicate servers. Return reproduction steps and evidence without fixing files. |
| **Planning** · [Superpowers Brainstorming](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md) | Its design phase overlaps with the factory and leads into its own planning workflow. | Finish brainstorming separately. Bring the resulting spec into the factory for review. Avoid two active planning loops. |

**Your own research skill** can compare two approaches and return sources and uncertainties. Ask it to stop at the recommendation. Claude can then put the choice to you before assigning work.

## Install a specialist

Install just the pairing you want. Run one command at a time in Claude Code. The examples below use marketplace names from the [installation test](tests/pairings.py). A marketplace’s current branch can differ from the versions checked below.

<details>
<summary><strong>Dispatch and Codex</strong> · Independent architectural review</summary>

```text
/plugin marketplace add sparklingneuronics/sparkling-skills
/plugin install dispatch@sparkling-skills
```

Install the Codex CLI and run `codex login` in a terminal. Check that you can share the relevant project context with OpenAI. Without Dispatch, the factory can ask a fresh Claude agent. The note should identify both readers.

[Try two independent readings](examples/workflows/README.md#ask-two-readers-about-a-decision)

</details>

<details>
<summary><strong>Frontend Design and Webapp Testing</strong> · Compare designs and check a working app</summary>

```text
/plugin marketplace add anthropics/skills#main
/plugin install example-skills@anthropic-agent-skills
```

The example bundle includes additional skills. A browser check also needs a running test application and browser tooling.

[Compare two layouts](examples/workflows/README.md#compare-layouts-before-a-build) · [Run the independent check](examples/workflows/README.md#check-the-difficult-path-independently)

</details>

<details>
<summary><strong>Superpowers</strong> · Explore a design before entering the factory</summary>

```text
/plugin marketplace add obra/superpowers
/plugin install superpowers@superpowers-dev
```

Finish brainstorming before giving the factory the resulting brief.

> Read the design against our decisions. Show conflicts and ask me about the first one. Stop there.

[Turn a spec into decisions](examples/workflows/README.md#turn-a-spec-into-decisions)

</details>

## Flow scoring

The optional [flow scoring](plugins/sparkling-factory/skills/mock/SKILL.md#score-the-spec-first-optional) step of the mock skill runs [its script](plugins/sparkling-factory/skills/mock/flow-scoring/score.js) with Claude Code's Workflow tool. It starts several Opus agents in parallel, one per group of persona pairs per version, and writes one note. It needs no other plugin. The release checks don't run it. Without the Workflow tool, give each group of persona pairs to a fresh agent with the [rubric](plugins/sparkling-factory/skills/mock/flow-scoring/rubric.md), one agent per version, and write the comparison note yourself. The scores are AI role-play, not user evidence.

## What the release checks cover

**Installation verified together · Live delegation unverified**

Checked together on Claude Code 2.1.347 in a clean environment, on every change. [The latest runs](https://github.com/sparklingneuronics/sparkling-factory/actions/workflows/release-checks.yml)

| Installed plugin | Version or revision | Skills checked on disk |
|---|---|---|
| Sparkling Factory | 0.2.0-rc.3 | Night Shift, Second opinion |
| Dispatch | 1.5.0 | Codex |
| Anthropic example skills | [c82f95bc9d46](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | Frontend Design, Webapp Testing |
| Superpowers | 7.1.0 | Brainstorming |

The [installation test](tests/pairings.py) runs on a disposable GitHub runner. It installs the factory alongside Dispatch, Anthropic’s example skills and Superpowers. It checks that Claude Code lists all four plugins as enabled without load errors and that the expected skill files exist. The job logs show the versions tested.

The test uses fixed revisions of [Dispatch](https://github.com/sparklingneuronics/sparkling-skills/tree/f35566c7bf1ea49996c6bf98be9e34aa4faf6da0) and [Superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195). Claude Code requires Anthropic’s official marketplace to use its GitHub source and a branch or tag. The test follows `anthropics/skills#main`. That marketplace’s `example-skills` bundle includes skills beyond the two in the table.

The installation check starts no model sessions. Live delegation, the accuracy of second opinions and overlapping workflows still need a separate trial.

## Check a combination locally

Use a disposable project and the exact installed skill version. Start with one of the [sample requests](examples/workflows/README.md). Record the skill name, version, input, changed files, tools used and whether approval was requested. A good pairing produces the requested artifact without starting a second build, merging branches or widening permissions. If a specialist is unavailable, say so and choose the documented fallback or leave that check open.

[Contribute a tested pairing](CONTRIBUTING.md#share-a-workflow) · [Choose a recipe](examples/workflows/README.md)
