# The kit

Copy-in material. Nothing here is a framework, nothing needs installing, and everything is short enough
to read before you trust it.

```
skills/      operating disciplines in Hermes skill format, drop into your skills directory
scripts/     reference implementations, standard library only, no dependencies
templates/   starting points for the two documents every agent needs
```

## How to use it

1. Read the playbook document that matches the problem you have. Each kit item says which one.
2. Copy the item into your own tree and change the names and paths to fit.
3. Make it fail once before you rely on it. An untested gate is a decoration.

## skills/

| Skill | Load it when | Playbook |
|---|---|---|
| [cron-doctrine](skills/cron-doctrine/SKILL.md) | Writing or auditing a scheduled job | [3](../playbook/03-the-cron-fleet.md) |
| [approval-gate](skills/approval-gate/SKILL.md) | An action needs a human decision | [5](../playbook/05-the-approval-gate.md) |
| [verification-discipline](skills/verification-discipline/SKILL.md) | Reporting anything as done | [1](../playbook/01-the-operating-model.md) |
| [secrets-hygiene](skills/secrets-hygiene/SKILL.md) | Handling credentials or tokens | [4](../playbook/04-guardrails.md) |
| [cost-and-log-control](skills/cost-and-log-control/SKILL.md) | Spend or log growth looks wrong | [6](../playbook/06-model-routing-and-cost.md) |
| [worker-brief](skills/worker-brief/SKILL.md) | Dispatching a subagent or a second agent | [1](../playbook/01-the-operating-model.md) |

Install a skill by copying its directory into your skills folder. The frontmatter `description` is the
trigger, so keep it specific: a vague description means the skill never loads.

## scripts/

Standard library only, so you can read them in one sitting.

- [preflight_irreversible.py](scripts/preflight_irreversible.py): refuses a destructive action unless an
  escape route has been executed and verified in this run. Exit 1 means do not proceed.
- [outbound_gate.py](scripts/outbound_gate.py): fail-closed gate for anything leaving the system. Allows,
  denies, or modifies, and writes a receipt either way.
- [health_probe.py](scripts/health_probe.py): detects silent failure by comparing the age of the newest
  run record to the expected cadence.

All three exit non-zero on refusal, so they compose with `&&` and with any scheduler that reads exit
codes.

## templates/

- [SOUL.template.md](templates/SOUL.template.md): the operating contract for one agent. Identity,
  stance, authority, autonomy boundaries, escalation.
- [AGENTS.template.md](templates/AGENTS.template.md): the repository contract. Where things live, what
  done means, how to verify each kind of work.
- [crons.example.json](templates/crons.example.json): a schedule file with the fields that matter and
  comments on why each exists.

## What is deliberately missing

No orchestration framework, no vector database, no abstraction over model providers. Those choices
belong to you and your stack, and every one of them dates faster than the disciplines above.
