---
name: approval-gate
description: Use when an action creates an obligation, costs money, or cannot be undone.
---

# Approval gate

The purpose of approval is to **stop asking about the same class of decision forever**. Not to ask about
everything.

## Classify on first encounter, then never re-litigate

| Class | Test | Who decides |
|---|---|---|
| Routine | Reversible, in scope, expected | The agent, always, no question |
| Established | Same shape as something already approved, same counterparty or purpose | The agent, with a receipt |
| Commitment | Creates an obligation: price, contract, promise, deadline, refund | A human, every time |
| Irreversible | Cannot be undone by the agent | A human, plus a preflight that executed the escape route |

Classes three and four shrink as you write policy down. If a question recurs monthly with the same
answer, it is class two and the policy needs to exist.

## Classify from the action, never from the agent's opinion

The agent that misunderstands a situation also misunderstands whether it is consequential. Those two
errors correlate, so a self-assessed gate fails exactly when it is needed.

Read the facts: recipient, amount, target resource, resource type, prior approvals for this purpose.

## Approvals are objects, not replies

```json
{
  "purpose": "reply to inbound support thread",
  "scope": "address:customer@example.com",
  "expires": "2026-11-30T23:59:59Z",
  "max_sends": 3,
  "granted_by": "operator",
  "reference": "thread-4821"
}
```

Missing scope means every later message is a new question. Missing expiry means last year's approval
authorises this year's action. Missing counter means a loop can send a hundred times under one yes.

## Silence is not consent

No answer means the action waits, visibly, in a queue someone is expected to clear. A gate that reads
silence as approval will eventually approve the worst item on the list overnight.

## Reversibility is the only axis that matters

Ask what undoing it costs. A click: let it run and log it. An hour: run and notify. Money or a
relationship: ask first. Data or trust, irreversible: preflight, ask, then verify.

Engineer the cheap undos. A tested backup is better than a gate that gets argued with.

## Gate check before sending any gate design

- Does it fail closed when it cannot decide?
- Is it in the function that performs the action, not in a prompt?
- Does it write a receipt on allow and on deny?
- Has a test made it refuse, in this repository, this month?
- Is the routine path silent, so that a question means something?
