# Pairing skills with Sparkling Factory

[Examples](examples/workflows/README.md) · [Return to the README](README.md)

Give each specialist a specific task and an output you can inspect. Keep one coordinator responsible for approvals, branches and handover. The table records a review of the linked skill instructions. It does not certify live execution across versions.

| Skill reviewed | Where it fits | Boundary to check |
|---|---|---|
| [Dispatch / Codex](https://github.com/sparklingneuronics/sparkling-skills/blob/main/plugins/dispatch/skills/codex/SKILL.md) | The built-in second opinion sends one brief to two independent readers. | Use read-only mode. Check what may leave the project. Without Dispatch, label the second Claude answer honestly. |
| [Anthropic Frontend Design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | Ask for typography, hierarchy and layout guidance on a specific mock. | Keep the approved flow and its error cases. Limit implementation to the assigned builder. |
| [Anthropic Webapp Testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) | Ask for an independent Playwright check of a running test application. | Use the supplied test URL. Avoid duplicate servers. Return reproduction steps and evidence without fixing files. |
| [Superpowers Brainstorming](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md) | Its design phase overlaps with the factory and leads into its own planning workflow. | Finish brainstorming separately. Bring the resulting spec into the factory for review. Avoid two active planning loops. |

## Check a combination locally

Use a disposable project and the exact installed skill version. Start with one of the [sample requests](examples/workflows/README.md). Record the skill name, version, input, changed files, tools used and whether approval was requested. A good pairing produces the requested artifact without starting a second build, merging branches or widening permissions. If a specialist is unavailable, say so and choose the documented fallback or leave that check open.
