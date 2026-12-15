# Pairing skills with Sparkling Factory

[Examples](examples/workflows/README.md) · [Return to the README](README.md)

Give each specialist a specific task and an output you can inspect. Keep one coordinator responsible for approvals, branches and handover. The table describes what to ask each specialist and where to stop.

| Skill reviewed | Where it fits | Boundary to check |
|---|---|---|
| [Dispatch / Codex](https://github.com/sparklingneuronics/sparkling-skills/blob/main/plugins/dispatch/skills/codex/SKILL.md) | The built-in second opinion sends one brief to two independent readers. | Use read-only mode. Check what may leave the project. Without Dispatch, label the second Claude answer honestly. |
| [Anthropic Frontend Design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | Ask for typography, hierarchy and layout guidance on a specific mock. | Keep the approved flow and its error cases. Limit implementation to the assigned builder. |
| [Anthropic Webapp Testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) | Ask for an independent Playwright check of a running test application. | Use the supplied test URL. Avoid duplicate servers. Return reproduction steps and evidence without fixing files. |
| [Superpowers Brainstorming](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md) | Its design phase overlaps with the factory and leads into its own planning workflow. | Finish brainstorming separately. Bring the resulting spec into the factory for review. Avoid two active planning loops. |

## What the release checks cover

[Verified together on Claude Code 2.1.347](https://github.com/sparklingneuronics/sparkling-factory/actions/runs/49524388745/job/152472035974) in a clean environment.

| Installed plugin | Version or revision | Skills checked on disk |
|---|---|---|
| Sparkling Factory | 0.2.0-rc.1 | Night Shift, Second opinion |
| Dispatch | 1.4.0 | Codex |
| Anthropic example skills | [c82f95bc9d46](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | Frontend Design, Webapp Testing |
| Superpowers | 7.1.0 | Brainstorming |

The [installation test](tests/pairings.py) runs on a disposable GitHub runner. It installs the factory alongside Dispatch, Anthropic’s example skills and Superpowers. It checks that Claude Code lists all four plugins as enabled without load errors and that the expected skill files exist. The job logs show the versions tested.

The test uses fixed revisions of [Dispatch](https://github.com/sparklingneuronics/sparkling-skills/tree/4e55709fc0f0c650eb6abc16054baa5aec3aae1d) and [Superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195). Claude Code requires Anthropic’s official marketplace to use its GitHub source and a branch or tag. The test follows `anthropics/skills#main`. That marketplace’s `example-skills` bundle includes skills beyond the two in the table.

The installation check starts no model sessions. Live delegation, the accuracy of second opinions and overlapping workflows still need a separate trial.

## Check a combination locally

Use a disposable project and the exact installed skill version. Start with one of the [sample requests](examples/workflows/README.md). Record the skill name, version, input, changed files, tools used and whether approval was requested. A good pairing produces the requested artifact without starting a second build, merging branches or widening permissions. If a specialist is unavailable, say so and choose the documented fallback or leave that check open.
