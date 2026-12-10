# 1. The operating model

The first thing to accept is that a production agent is not a bigger chat window. It is a pipeline
with four layers, and every serious problem you will hit lives at a boundary between two of them.

```
intake  ->  context  ->  action  ->  audit
```

**Intake** is what wakes the agent: a schedule, an incoming message, a webhook, a threshold. Failure
looks like a job that stopped firing months ago and nobody noticed.

**Context** is what the agent is allowed to know at the moment it decides: which memory, which
documents, which live queries. Failure looks like a confident answer built on a stale file.

**Action** is what the agent is permitted to change, and it is the only layer with a blast radius.
Failure looks like an email that went out, a record that was written, a credential that was rotated.

**Audit** is what the agent leaves behind. Failure looks like a human asking "did it actually run?"
and having no way to answer.

The temptation is to build all four in one step, because that is what a chat agent does: intake,
context, action and audit are all the same turn. It feels efficient until the first time something
goes wrong, at which point you cannot tell which layer caused it.

## Why the split matters, in practical terms

- **You can price it.** Context costs tokens, action costs side effects, intake costs nothing. Layered
  systems get a per-layer budget. Monolithic ones get a monthly surprise.
- **You can stop it.** With a boundary between action and audit, you can insert an approval gate that
  refuses the action and still lets the agent finish its reasoning. Without the boundary, stopping it
  means killing the process mid-write.
- **You can test it.** Each layer has its own test: did the schedule fire, was the context current,
  did the action stay inside its scope, is there a record. Four small tests instead of one impossible
  one.

## The one-step trap

The most common production failure is not a wrong answer. It is an agent that decided, acted and
reported inside a single turn, so the report is the only evidence the action happened, and the report
was written by the same process that might have gotten it wrong.

The rule that fixes it: **the layer that acts must not be the layer that verifies.** If the agent sends
a message and then says it sent the message, you have no verification. You have a claim.

Verification has to come from outside the acting turn: a read-back of the sent item, a status code
from the API, a row in a database read by a different code path.

## Three questions before you put anything on a schedule

1. **What is the output, exactly?** Not "monitor the site". A file, a message, a row, a status code.
   If you cannot name the artifact, you cannot tell failure from quiet.
2. **What happens if it runs twice?** If the answer is "we send two emails", it is not ready.
3. **Who notices if it stops?** If the answer is nobody, it is not running in production yet. Something
   else has to look at the absence of output, because absence has no signal of its own.

## A worked example

A weekly business report, done as four layers:

| Layer | What it is | The test |
|---|---|---|
| Intake | A schedule fires Monday 06:00 and writes a run record before doing any work | Run record exists with a start timestamp |
| Context | The job declares which sources it needs and fails loudly if one is missing | Missing source produces a failed run, not a partial report |
| Action | It writes one file and sends one message, both through the outbound gate | The gate's receipt exists for the exact recipient |
| Audit | It logs source, row count, and duration to an append-only log | Yesterday's line is present and parsable |

None of that is intelligence. It is the scaffolding that makes the intelligence observable. Build it
once and every job after it inherits the properties.
