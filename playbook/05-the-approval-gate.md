# 5. The approval gate

The goal of an approval system is not to ask permission. It is to **stop asking about the same class of
decision forever**.

Most teams get this backwards. They start with "ask me before you do anything", which produces a stream
of questions the human approves without reading, and one day a bad one gets approved because it looked
like the other forty. That is worse than no gate, because it manufactures the appearance of oversight.

## Classify once, decide once

Sort every action into one of four classes, on the first encounter, and write the classification down.

| Class | Definition | Who decides | Example |
|---|---|---|---|
| Routine | Reversible, in-scope, expected | The agent, always | Reading a source, writing a log line, drafting a file |
| Established | Same shape as something already approved, same counterparty or purpose | The agent, with a receipt | A reply to someone already in the thread, within the existing terms |
| Commitment | Creates an obligation: price, contract, promise, deadline, refund | A human, every time | Quoting a fee, agreeing a partnership, promising a date |
| Irreversible | Cannot be undone by the agent | A human, plus a preflight | Revoking a credential, deleting data, changing DNS, cutting over |

The value of the table is that class three and four shrink as you learn. What was a "commitment"
question last quarter becomes "established" once the policy exists and the answer is documented. What
was "irreversible" becomes "routine plus a backup" once the backup is verified.

## Scale the gate to the consequence

A gate that treats everything as class four will be bypassed within a week. A gate that treats
everything as class one is a fig leaf. The gate should feel cheap for routine work and heavy for the
few things that deserve weight.

Practical implementation rule: the gate takes the action and the context, returns allow, deny, or
modify with a reason, and it is **one call**, not a conversation. If a decision needs a conversation, it
was class three and belongs with a human.

## Never gate on the agent's self-assessment

A frequent design that fails: the agent decides whether its own action needs approval. The agent that
misunderstands the situation also misunderstands whether it is consequential, and those two errors
correlate.

The gate classifies from the action itself: recipient, amount, target, resource type. Facts, not
judgement.

## The approval object

When a human does approve, the approval is an object with a life, not a message that says "yes".

```
{
  "purpose": "reply to inbound support thread",
  "scope": "address:customer@example.com",
  "expires": "2026-11-30T23:59:59Z",
  "max_sends": 3,
  "granted_by": "operator",
  "reference": "thread-4821"
}
```

Without the scope, every later message in the thread becomes a question. Without the expiry, an approval
from last year authorises something new. Without the counter, a loop can send a hundred times under one
approval.

## Reversibility is the only interesting axis

When in doubt, ask one question: if this is wrong, what does undoing it cost?

- Costs a click: let it run, log it.
- Costs an hour: let it run, notify.
- Costs money or a relationship: ask first.
- Costs data or trust and cannot be undone: preflight, then ask, then verify.

Engineer the cheap undos instead of adding approvals. A backup that is tested is better than a gate
that is argued with.

## What "no answer" means

Silence from a human is not consent. A gate that treats no answer as approval will, eventually, approve
the worst thing on the list overnight. No answer means the action waits, and the waiting is visible in a
queue that someone is expected to clear.
