# One owner building a mobile marketplace

[Sparkling Factory](../README.md) · [Guide](../GUIDE.md) · [Recipes](../examples/workflows/README.md) · [Reference](../REFERENCE.md) · [FAQ](../FAQ.md)

One product owner used Sparkling Factory to coordinate development of a mobile marketplace. The owner kept product and merge decisions while coding agents worked on the implementation. At the busiest point, the owner reports **17 development agents running at once**.

<picture>
  <source media="(max-width: 640px)" srcset="../assets/project-scale-mobile.svg">
  <img src="../assets/project-scale.svg" alt="The owner reports 496,189 production lines and 397,586 test lines, about 2,780 development agent runs and 17 agents at peak concurrency. The identified simulation harness is excluded.">
</picture>

## How one owner coordinates the work

The figures below describe the marketplace. The diagram shows the factory’s general method for coordinating that kind of work. The private project logs and screens are unavailable for publication.

```mermaid
flowchart TD
  O["Owner approves the scope"] --> C["Claude assigns separate briefs"]
  C --> A["Builder A"]
  C --> B["Builder B"]
  A --> R["Independent review"]
  B --> R
  R -->|Issue found| C
  R -->|Ready| T["Owner tries the result"]
  T -->|Change requested| C
  T -->|Approved| M["Merge into main"]
```

A brief assigns one owner to each file. Jobs can run together when their work is independent. A dependency changes the order. In the [public booking trial](../GUIDE.md#from-the-mock-to-a-build), the shared booking logic came first. Then the guest and host screens could progress together.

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

The line counts exclude the identified simulation harness. Commit subjects are deduplicated and are not a count of all individual commits. The early split between development and persona work was estimated because older session logs were unavailable. The aggregate run count is therefore approximate. A small amount of early simulation tooling work could not be separated from development effort.

These are **owner-reported figures** without an independent audit or a control group. Code volume alone cannot establish quality, test coverage or productivity. Peak concurrency does not measure speedup.

## A separate behavioral testing effort

The marketplace was also tested with simulated personas across 123 test rounds, 548 scenario runs and 1,230 simulated user sessions. That effort, including its simulation harness, is tracked separately from the factory's product development and is not required to use Sparkling Factory. It belongs to the complementary Sparkling Humanics approach.

## What to take away

The figures document sustained use on a sizeable codebase. They don’t establish how long another team would take. Start with one change in your own project and judge the result by what you can try, inspect and reproduce.

[Follow an actual trial](../GUIDE.md) · [Pick a recipe](../examples/workflows/README.md) · [Read the principles](../WAY-OF-WORKING.md)
