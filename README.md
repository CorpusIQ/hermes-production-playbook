# Hermes Agent, in production

Most Hermes resources show you how to install it. This one is about the harder half: what you have to
build around an agent before you can leave it running while you sleep.

Three parts, and you can use any one of them without the others.

| Part | What it is | Start at |
|---|---|---|
| **The directory** | 1,402 Hermes-ecosystem repositories, sorted into 16 categories with a description of what each one actually does | [directory/](directory/) |
| **The playbook** | Eight documents on the parts that break: memory, scheduling, guardrails, approval, cost, observability, failure modes | [playbook/](playbook/) |
| **The kit** | Skills, templates and reference scripts you can copy into your own install today | [kit/](kit/) |

---

## The problem this exists for

An agent that answers questions in a chat window is easy. You install it, it works, you are impressed.

An agent that runs your operations is a different engineering problem, and almost nobody writes about it:

- It runs on a schedule, so every failure repeats itself until you notice.
- It holds credentials, so every mistake has a blast radius.
- It talks to other people, so every unclear instruction becomes an email someone receives.
- It accumulates memory and logs, so it gets slower and more expensive the longer it works.
- It fails silently. A job that quietly stopped running looks exactly like a job with nothing to do.

This repository is the accumulated answer to those five problems, written to be copied rather than admired.

---

## Start here

1. **Read the readiness checklist below.** If you cannot tick most of it, you are running a demo, not a production system.
2. **Browse the directory** and pick the pieces you are missing. [Deployment and infrastructure](directory/02-deployment-and-infrastructure.md) and [security and governance](directory/03-security-and-governance.md) are the two categories that turn a working agent into a dependable one.
3. **Copy part of the kit** into your install. It is deliberately small. Take the approval gate and the log rotation first, because those two prevent the most expensive kinds of mistake.

---

## Production readiness checklist

Twelve items. Each one is a failure you have already avoided or a failure you are about to have.

### Scheduling
- [ ] Every scheduled job has a **defined output** and writes it somewhere you can inspect later.
- [ ] A job that finds nothing says **nothing**. You are not woken up by "nothing happened" messages.
- [ ] Jobs are **idempotent**: running one twice in a row does not double your side effects.
- [ ] Heavy or expensive jobs run in an **off-peak window** you chose deliberately, not at midnight by default.

### Memory and context
- [ ] You know your **memory ceiling**, and you have a plan for what happens at 90 percent of it.
- [ ] Memory has **tiers**: what must persist forever, what lives for a week, what is disposable.
- [ ] Something **prunes or archives** on a schedule. Nothing prunes itself.

### Guardrails
- [ ] Outbound messages pass a **gate** that can refuse them, and the gate fails closed.
- [ ] Irreversible actions (deleting, revoking, cutting over, rotating credentials) require a **preflight check with an executed escape route**, not an assumed one.
- [ ] Spending has a **hard ceiling** enforced in code, not in a prompt.

### Verification
- [ ] Every claim of "done" comes with **a probe**: an exit code, an HTTP status, a read-back line.
- [ ] Deployment is verified **at the live target**, not at a local copy.
- [ ] You have a way to tell **silent failure** from **no work to do**. Usually this is a heartbeat with a content check.

---

## The short version of the playbook

Eight documents, and the argument of each in one line.

1. [The operating model](playbook/01-the-operating-model.md): separate intake, context, action and audit, because an agent that does all four in one step cannot be debugged.
2. [Memory that holds](playbook/02-memory-that-holds.md): decide what to forget before you decide what to remember.
3. [The cron fleet](playbook/03-the-cron-fleet.md): a schedule is a contract with your future self, so write the contract down.
4. [Guardrails](playbook/04-guardrails.md): four classes, fail closed, and never a guard that a prompt can talk its way past.
5. [The approval gate](playbook/05-the-approval-gate.md): classify every action once, so you stop being asked about the same class of decision forever.
6. [Model routing and cost](playbook/06-model-routing-and-cost.md): the cheapest model that can do the job, chosen deterministically and before the request.
7. [Observability](playbook/07-observability.md): log the decision, not the transcript.
8. [Failure modes](playbook/08-failure-modes.md): the twelve ways production agents actually fail, with the symptom that tells you which one you have.

---

## The directory

1,402 repositories, each with a description of what it does and why you would reach for it. No ranking,
no sponsorship, no star counts (they drift within weeks and a stale number is worse than none).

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

## The kit

Small by design. Everything in it is either a discipline written as a skill or a script short enough to
read before you trust it.

```
kit/
  skills/                     portable operating disciplines
    cron-doctrine/            how to write a job you can leave alone
    approval-gate/            classify actions once, stop re-deciding forever
    verification-discipline/  evidence before claims
    secrets-hygiene/          credentials out of the tree, out of the logs
    cost-and-log-control/     hard ceilings, rotating logs
    worker-brief/             how to brief a subagent so it can finish
  scripts/
    preflight_irreversible.py reference preflight for destructive actions
    outbound_gate.py          reference fail-closed gate for messages leaving the system
    health_probe.py           reference silent-failure detector
  templates/
    SOUL.template.md          the operating contract for a single agent
    AGENTS.template.md        the repository contract for work inside a project
    crons.example.json        a schedule file with the fields that matter
  .env.example
```

---

## Contributing

Missing a repository, or disagree with a pattern? Open an issue. Submissions for the directory are
welcome and get added with the same one-paragraph standard as everything else: say what it does, not
how many stars it has.

---

## Who this is for

Operators running an agent around the clock, people moving from a working prototype to something with
customers on it, and anyone who has been woken up by a job they thought was running.

If you are looking for your first install, start with the official documentation and come back here
when the agent starts running unattended.

---

Maintained by [CorpusIQ](https://www.corpusiq.io/?utm_source=github&utm_medium=social&utm_campaign=hermes-playbook).
We run this playbook on our own fleet and it is the same work we do for companies deploying Hermes.

MIT licensed. Use it, fork it, disagree with it in an issue.
