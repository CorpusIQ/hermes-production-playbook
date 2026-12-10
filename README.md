<div align="center">

# Hermes Agent, in production

**The operator's repository: 3,917 documents, 2,096 skill pages, 1,566 MCP servers and 1,402 ecosystem repositories, plus the playbook for running all of it unattended.**

[![Stars](https://img.shields.io/github/stars/CorpusIQ/hermes-production-playbook?style=flat-square&color=0aa)](https://github.com/CorpusIQ/hermes-production-playbook/stargazers)
[![License](https://img.shields.io/badge/license-MIT-0aa.svg?style=flat-square)](LICENSE)
[![Docs](https://img.shields.io/badge/documents-3%2C917-1f6feb.svg?style=flat-square)](#whats-inside)
[![Skills](https://img.shields.io/badge/skill_pages-2%2C096-8b5cf6.svg?style=flat-square)](skills/catalog/index.md)
[![MCP](https://img.shields.io/badge/mcp_servers-1%2C566-d97706.svg?style=flat-square)](mcp/servers/index.md)
[![Repos](https://img.shields.io/badge/ecosystem_repos-1%2C402-059669.svg?style=flat-square)](directory/README.md)

[**The playbook**](playbook/README.md) · [**The kit**](kit/README.md) · [**The directory**](directory/README.md) · [**Skills**](skills/catalog/index.md) · [**MCP servers**](mcp/servers/index.md) · [**Setup**](setup/index.md) · [**Troubleshooting**](troubleshooting/index.md)

</div>

---

Most Hermes resources end at the install. This one starts there.

A working agent in a chat window is a weekend. An agent that runs your operations is a systems problem,
and it has its own literature: what happens to memory at the cap, what a schedule does when it overlaps
itself, which gates a message must pass before it leaves, how a model choice becomes an invoice, and how
you find out at 3 am that something stopped three weeks ago.

This repository is that literature, plus the map of everything everyone else has built.

It is deliberately large. There are 3,917 documents here and none of them is padding: 2,096 skill pages,
1,566 MCP server pages, 1,402 ecosystem repositories in 16 categories, 8 production documents, a copy-in
kit, and the setup, architecture, governance, security and troubleshooting material that the rest of the
ecosystem assumes you already read.

## At a glance

| | Count | What it is |
|---|---|---|
| **Playbook** | 8 documents | The parts that break, and what to do about each |
| **Kit** | 9 files | 6 skills, 3 tested scripts, 3 templates you can copy in |
| **Directory** | 1,402 repos | The ecosystem, in 16 categories, with what each one does |
| **Skills** | 2,096 pages | Every skill pack in the ecosystem, with install steps and gotchas |
| **MCP** | 1,566 pages | Every server, what it exposes, how to reach it |
| **Setup** | 12 guides | Install, VPS, cloud, backup and restore, cron patterns |
| **Architecture** | 11 docs | The layer model, harness against model, data access |
| **Best practices** | 12 docs | 12 factor agents, capability audit, browsing audit |
| **Governance and security** | 8 docs | Policy, what an agent may do, read-only boundaries |
| **Guides** | 13 essays | Memory landscapes, BI in the AI era, plugin economics |
| **Changelog** | 55 versions | What changed, when, and what it broke |

<details>
<summary><b>Contents</b> (click to expand)</summary>

- [Pick your path](#pick-your-path)
- [Production readiness checklist](#production-readiness-checklist)
- [What's inside](#whats-inside)
- [The playbook](#the-playbook)
- [The kit](#the-kit)
- [The directory](#the-directory)
- [The skills catalog](#the-skills-catalog)
- [The MCP catalog](#the-mcp-catalog)
- [Setup and operations](#setup-and-operations)
- [Architecture and concepts](#architecture-and-concepts)
- [Best practices](#best-practices)
- [Governance and security](#governance-and-security)
- [Troubleshooting](#troubleshooting)
- [Guides and essays](#guides-and-essays)
- [Contributing](#contributing)
- [License](#license)

</details>

---

## Pick your path

| If you are | Start at | Then |
|---|---|---|
| Installing for the first time | [setup/](setup/index.md), then [playbook 1](playbook/01-the-operating-model.md) | Read the checklist below before you schedule anything |
| Already running, and it broke | [playbook 8: failure modes](playbook/08-failure-modes.md) | [troubleshooting/](troubleshooting/index.md) for the specific symptom |
| Running unattended and sleeping badly | [playbook 3: the cron fleet](playbook/03-the-cron-fleet.md) | Copy [the kit](kit/README.md), gate first, then memory |
| Scaling past one machine | [architecture/](architecture/index.md) | [playbook 6 on routing and cost](playbook/06-model-routing-and-cost.md), then [infrastructure/](infrastructure/index.md) |
| Looking for a specific capability | [skills/](skills/catalog/index.md) or [mcp/](mcp/servers/index.md) | Check [the directory](directory/README.md) for the maintained alternative |
| Deciding whether to build any of this | [playbook 1](playbook/01-the-operating-model.md) | The checklist below is the honest cost |

---

## Production readiness checklist

Twelve items. Each one is a failure you have already avoided, or a failure you are about to have.

### Scheduling
- [ ] Every scheduled job has a **defined output**, and writes it somewhere you can inspect later.
- [ ] A job that finds nothing says **nothing**. You are not woken up by "nothing happened" messages.
- [ ] Jobs are **idempotent**: running one twice does not double your side effects.
- [ ] Heavy or expensive work runs in an **off-peak window** you chose deliberately.

### Memory and context
- [ ] You know your **memory ceiling**, and what happens at 90 percent of it.
- [ ] Memory has **tiers**: what persists forever, what lives a week, what is disposable.
- [ ] Something **prunes or archives** on a schedule. Nothing prunes itself.

### Guardrails
- [ ] Outbound messages pass a **gate** that can refuse them, and that gate fails closed.
- [ ] Irreversible actions require a **preflight with an executed escape route**, not an assumed one.
- [ ] Spending has a **hard ceiling** enforced in code, not in a prompt.

### Verification
- [ ] Every claim of done comes with **a probe**: exit code, HTTP status, read-back line.
- [ ] Deployment is verified **at the live target**, never at a local copy.
- [ ] You can tell **silent failure** from **no work to do**. Usually a heartbeat with a content check.

---

## What's inside

Every section below is browsable. Each folder has an `index.md` that lists its contents.

| Folder | Files | What you will find |
|---|---|---|
| [**playbook/**](playbook/README.md) | 11 | The eight production documents, plus the operational playbooks and level-up blueprints collected from the ecosystem |
| [**kit/**](kit/README.md) | 9 | Six portable skills, three reference scripts, three templates, `.env.example` |
| [**directory/**](directory/README.md) | 17 | 1,402 ecosystem repositories in 16 categories, each with a description of what it does |
| [**skills/**](skills/catalog/index.md) | 2,096 | 1,861 skill catalog pages plus 235 marketplace entries: what it does, how to install it, what breaks |
| [**mcp/**](mcp/servers/index.md) | 1,566 | Server pages, spec notes, connector notes and the directory listing |
| [**setup/**](setup/index.md) | 12 | Local install, VPS, cloud, backup and restore, and the cron patterns that survive a reboot |
| [**architecture/**](architecture/index.md) | 11 | The layer model, harness against model, why business answers disagree across tools |
| [**best-practices/**](best-practices/index.md) | 12 | 12 factor agents, capability audit, agentic browsing audit |
| [**governance/**](governance/index.md) | 5 | Policy surfaces, approval models, what belongs in a written standard |
| [**security/**](security/index.md) | 3 | Read-only boundaries, what an agent may do, the permission surface |
| [**infrastructure/**](infrastructure/index.md) | 7 | Machines, workers, networking, and what runs where |
| [**integrations/**](integrations/index.md) | 5 | CRM and analytics, database reporting, email and calendar patterns |
| [**prompts/**](prompts/index.md) | 17 | Prompt libraries by domain: operations, code generation, content, analysis |
| [**blueprints/**](blueprints/index.md) | 6 | Content pipeline, customer lifecycle, daily ops, and the rest of the recurring work |
| [**agents/**](agents/index.md) | 10 | Role agents: devops, executive, finance, and what each is allowed to touch |
| [**agent-pack/**](agent-pack/index.md) | 3 | The two role packs that ship with a working setup |
| [**orchestration/**](orchestration/index.md) | 6 | Multi-agent patterns and the tools that carry them |
| [**outputs/**](outputs/index.md) | 21 | Report and document templates you can hand to a stakeholder |
| [**knowledge/**](knowledge/index.md) | 2 | Memory, session handoff, and how context survives a restart |
| [**content-ops/**](content-ops/index.md) | 4 | Running a content operation on top of the agent |
| [**seo/**](seo/index.md) | 11 | How AI systems read a business, and what to do about it |
| [**community/**](community/index.md) | 3 | Badge, share card, and how to point people here |
| [**guides/**](guides/index.md) | 13 | Longer essays: memory landscapes, BI in the AI era, plugin economics |
| [**troubleshooting/**](troubleshooting/index.md) | 2 | Known breakages and the fix that actually worked |
| [**changelog/**](changelog/index.md) | 55 | Version history, with what changed and what broke |
| [**ecosystem/**](ecosystem/index.md) | 1 | The full ecosystem index in a single page |

---

## The playbook

Eight documents, each standing alone. Read the one that matches the problem you have.

| # | Document | The question it answers |
|---|---|---|
| 1 | [The operating model](playbook/01-the-operating-model.md) | Why does my agent work in a demo and fall apart on a schedule? |
| 2 | [Memory that holds](playbook/02-memory-that-holds.md) | Why does it keep repeating mistakes it already fixed? |
| 3 | [The cron fleet](playbook/03-the-cron-fleet.md) | How do I run jobs I can leave alone? |
| 4 | [Guardrails](playbook/04-guardrails.md) | How do I stop it doing something expensive? |
| 5 | [The approval gate](playbook/05-the-approval-gate.md) | When should it ask me, and when should it just act? |
| 6 | [Model routing and cost](playbook/06-model-routing-and-cost.md) | Why did this month cost more than last month? |
| 7 | [Observability](playbook/07-observability.md) | How do I find out what it did at three in the morning? |
| 8 | [Failure modes](playbook/08-failure-modes.md) | It is broken and I do not know which way. |

Two appendices collected from the wider ecosystem, useful as checklists rather than reading:
[operational playbooks](playbook/operational-playbooks.md) and
[level-up blueprints](playbook/level-up-blueprints.md).

---

## The kit

Small by design. Everything is either a discipline written as a skill, or a script short enough to read
before you trust it.

| Item | What it does |
|---|---|
| [cron-doctrine](kit/skills/cron-doctrine/SKILL.md) | The seven fields every job declares, and why each one exists |
| [approval-gate](kit/skills/approval-gate/SKILL.md) | Classify an action once, stop re-deciding forever |
| [verification-discipline](kit/skills/verification-discipline/SKILL.md) | Evidence before claims, and the five ways a pass lies |
| [secrets-hygiene](kit/skills/secrets-hygiene/SKILL.md) | Credentials out of the tree and out of the logs |
| [cost-and-log-control](kit/skills/cost-and-log-control/SKILL.md) | Hard ceilings, size based rotation |
| [worker-brief](kit/skills/worker-brief/SKILL.md) | How to brief a subagent so it can finish |
| [preflight_irreversible.py](kit/scripts/preflight_irreversible.py) | Refuses a destructive action unless the escape route ran and passed |
| [outbound_gate.py](kit/scripts/outbound_gate.py) | Fail-closed gate: allow, deny or modify, with a receipt either way |
| [health_probe.py](kit/scripts/health_probe.py) | Finds a job that stopped, by comparing run record age to cadence |

Templates: [SOUL](kit/templates/SOUL.template.md), [AGENTS](kit/templates/AGENTS.template.md),
[crons.example.json](kit/templates/crons.example.json), [.env.example](kit/.env.example).

---

## The directory

1,402 repositories in 16 categories. No ranking, no sponsorship, no star counts: they drift within weeks
and a stale number is worse than none.

| Category | Entries |
|---|---|
| [Core and official](directory/01-core-and-official.md) | 18 |
| [Deployment and infrastructure](directory/02-deployment-and-infrastructure.md) | 58 |
| [Security and governance](directory/03-security-and-governance.md) | 41 |
| [Orchestration, multi-agent and swarms](directory/04-orchestration-multi-agent-and-swarms.md) | 94 |
| [Memory and knowledge](directory/05-memory-and-knowledge.md) | 120 |
| [Skills and plugins](directory/06-skills-and-plugins.md) | 254 |
| [MCP and integrations](directory/07-mcp-and-integrations.md) | 281 |
| [UI and dashboards](directory/08-ui-and-dashboards.md) | 133 |
| [Tools and utilities](directory/09-tools-and-utilities.md) | 217 |
| [Community and awesome lists](directory/10-community-and-awesome-lists.md) | 35 |
| [Documentation and learning](directory/11-documentation-and-learning.md) | 17 |
| [Domain applications](directory/13-domain-applications.md) | 35 |
| [Platform specific](directory/14-platform-specific.md) | 34 |
| [Research and benchmarks](directory/15-research-and-benchmarks.md) | 17 |
| [Content and media](directory/16-content-and-media.md) | 18 |
| [Forks and derivatives](directory/17-forks-and-derivatives.md) | 30 |

---

## The skills catalog

2,096 pages, one per skill pack. Each page covers what the pack does, how to install it, what it
requires, and what breaks in practice.

- **[Catalog index](skills/catalog/index.md)**: 1,861 packs, alphabetical.
- **[Marketplace entries](skills/marketplace)**: 235 packs grouped by how they arrived.

Read a page before you install a pack. The ones that fail tend to fail the same way: an API key nobody
documented, a dependency pinned to a version that no longer exists, or a skill that assumes a directory
layout you do not have.

## The MCP catalog

1,566 server pages, plus the spec notes and the connector notes.

- **[Server index](mcp/servers/index.md)**: what each server exposes and how to reach it.
- **[Spec](mcp/spec)**: the parts of the protocol that matter when something does not connect.
- **[Connectors](mcp/connectors)**: the patterns for wiring a server into an agent.
- **[Directories](mcp/directories)**: where to look when you want something new.

---

## Setup and operations

[**setup/**](setup/index.md) covers getting a working system rather than a working demo: local install,
a VPS you can reach, cloud deployment, [backup and restore](setup/backup-and-restore.md) that has been
tested, and [cron patterns](setup/corpusiq-cron-patterns.md) that survive a reboot.

```bash
# the order of a first install that causes the fewest surprises
# 1. install and first chat          -> setup/index.md
# 2. one skill, loaded and verified  -> skills/catalog/
# 3. one cron that writes a file     -> playbook/03-the-cron-fleet.md
# 4. one gate in front of outbound   -> kit/scripts/outbound_gate.py
# 5. one heartbeat watching the cron -> kit/scripts/health_probe.py
```

[**infrastructure/**](infrastructure/index.md) covers the machines and workers once one is not enough.

## Architecture and concepts

[**architecture/**](architecture/index.md) is the thinking behind the rest, including
[why business answers disagree across tools](architecture/ai-consistency-data-access-problem.md),
[the layers a business AI actually needs](architecture/business-ai-data-access-layers.md), and
[why the harness beats the model](architecture/harness-beats-model.md).

[**knowledge/**](knowledge/index.md) covers memory and [session handoff](knowledge/session-handoff.md):
what an agent should carry between sessions, and what it should be told again.

## Best practices

[**best-practices/**](best-practices/index.md) holds [12 factor agents](best-practices/12-factor-agents.md),
[an agent capability audit](best-practices/agent-capability-audit.md), and an
[agentic browsing audit](best-practices/agentic-browsing-audit.md) for the sites your agent has to read.

## Governance and security

[**governance/**](governance/index.md) is the written standard: what belongs in policy, how approval
works, and what you document before you automate.

[**security/**](security/index.md) is the permission surface:
[read-only boundaries and what they actually mean](security/read-only-and-security.md) and
[what an agent may do](security/what-an-agent-may-do.md).

## Troubleshooting

[**troubleshooting/**](troubleshooting/index.md) is short on purpose. It holds the breakages that took
more than an hour, with the fix that worked.

Before you open it, read [playbook 8](playbook/08-failure-modes.md). Twelve failure modes with the
symptom that identifies each one, which is usually faster than searching.

## Guides and essays

[**guides/**](guides/index.md) is the longer form: the AI agent memory landscape, business intelligence
in the era of AI, plugin economics, and how to check an AI answer against your own books.

Also here: [**prompts/**](prompts/index.md) (libraries by domain),
[**blueprints/**](blueprints/index.md) (content pipeline, customer lifecycle, daily ops),
[**agents/**](agents/index.md) and [**agent-pack/**](agent-pack/index.md) (role agents and what each may
touch), [**outputs/**](outputs/index.md) (report templates), [**integrations/**](integrations/index.md)
(CRM, analytics, database reporting, email and calendar), [**seo/**](seo/index.md),
[**content-ops/**](content-ops/index.md), [**orchestration/**](orchestration/index.md), and the
[changelog](changelog/index.md).

---

## Contributing

Missing a repository, disagree with a pattern, or found a doc that no longer matches reality? Open an
issue. Directory submissions are welcome and follow the same rule as everything else here: say what it
does, not how many stars it has.

## A note on what a listing means

Being listed here is not a recommendation and not a security review. This is a map. A project can be
listed and still be unsafe to run with credentials: read the code, check the permissions, and treat
anything that wants write access to a system you care about as a decision rather than an installation.

## License

MIT. Use it, fork it, disagree with it in an issue.

---

<div align="center">

**Maintained by [CorpusIQ](https://www.corpusiq.io/?utm_source=github&utm_medium=social&utm_campaign=hermes-playbook)**

We run this playbook on our own fleet. It is the same work we do for companies deploying Hermes.

</div>
