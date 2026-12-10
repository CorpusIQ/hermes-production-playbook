# The playbook

Eight documents. Read the one that matches the problem you have, in the order you will hit them.

| # | Document | The question it answers |
|---|---|---|
| 1 | [The operating model](01-the-operating-model.md) | Why does my agent work in a demo and fall apart on a schedule? |
| 2 | [Memory that holds](02-memory-that-holds.md) | Why does it keep repeating mistakes it already fixed? |
| 3 | [The cron fleet](03-the-cron-fleet.md) | How do I run jobs I can leave alone? |
| 4 | [Guardrails](04-guardrails.md) | How do I stop it from doing something expensive? |
| 5 | [The approval gate](05-the-approval-gate.md) | When should it ask me, and when should it just act? |
| 6 | [Model routing and cost](06-model-routing-and-cost.md) | Why did this month cost more than last month? |
| 7 | [Observability](07-observability.md) | How do I find out what it did at three in the morning? |
| 8 | [Failure modes](08-failure-modes.md) | It is broken and I do not know which way. |

Two appendices collected from the wider ecosystem, useful as checklists rather than reading:

- [Operational playbooks](operational-playbooks.md): patterns that earn their place in production.
- [Level-up blueprints](level-up-blueprints.md): progressive capability steps, from a single agent to a
  fleet with memory that compounds.

Each document stands alone. If you only read one, read [failure modes](08-failure-modes.md), because it is
the shortest path from a symptom to a cause.
