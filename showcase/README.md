# Built with Sparkling Factory

[Back to the README](../README.md)

![Project scale](../assets/project-scale.svg)

A mobile marketplace built by one product owner working with AI coding agents. This is a project case study, not a controlled comparison with stock agents or other factories.

## Product development

| Measure | Project-reported result |
|---|---:|
| Production code lines at main | 496,189 |
| Test code lines at main | 397,586 |
| Production code files | 2,416 |
| Test files | 1,472 |
| Distinct non-merge commit subjects across all branches | 3,153 |
| Development agent runs | ~2,780 (estimated range 2,680–2,870) |
| Peak concurrent development agents | 17 |

The line counts exclude the identified simulation harness. Commit subjects are deduplicated and are not a count of all individual commits. The early split between development and persona work was estimated because older session logs were unavailable; the aggregate run count is therefore approximate. A small amount of early simulation tooling work could not be separated from development effort.

Code size and test size establish scale, not quality, test coverage or productivity. Concurrent agents show orchestration capacity, not a speed multiplier. Figures are from the project owner's accounting and have not been independently audited.

## A separate behavioral testing effort

The marketplace was also tested with simulated personas: 123 test rounds, 548 scenario runs and 1,230 simulated user sessions. That effort, including its simulation harness, is tracked separately from the factory's product development and is not required to use Sparkling Factory. It belongs to the complementary Sparkling Humanics approach.

## What this demonstrates

The factory was used for sustained product development, with work delegated to agents and the owner retaining product and merge decisions. For a smaller, publicly inspectable example of the interaction, see the [booking app guide](../GUIDE.md). The [Night Shift Decision Log](../examples/decision-log.md) is explicitly an illustrative example, not evidence from this marketplace.
