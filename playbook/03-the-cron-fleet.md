# 3. The cron fleet

A schedule is a contract with your future self. It says: at this time, this work happens, and here is
how I will know. Most scheduled agents ignore this and become a pile of jobs nobody can audit, which
is why the fleet is usually where a working prototype goes to die.

## The seven fields that matter

Every job needs these, and a job without them is a draft.

| Field | Why it exists | What goes wrong without it |
|---|---|---|
| Cadence | When it fires | Jobs drift to whatever time was convenient the day they were written |
| Timeout | How long before it is killed | One hang blocks the slot and silently skips the next run |
| Output contract | Exactly what it produces | No artifact means failure looks like quiet |
| Silence policy | Whether an empty result reports | "Nothing happened" messages train you to ignore the fleet |
| Idempotency | What happens if it runs twice | Duplicate emails, duplicate records, duplicate spend |
| Cost ceiling | What it may spend | A retry loop turns a cheap job into a monthly invoice |
| Owner | Who is expected to notice | Nobody notices |

## Silent when clean

The single biggest improvement to a fleet is this rule: **a job that finds nothing says nothing.** Then
an alert means something happened, which means you read it.

The corollary is that you now need a second mechanism to distinguish "nothing to report" from "dead".
That is what the heartbeat is for: a job that has not written its run record in N expected cycles is
broken, regardless of whether it would have had anything to say.

Silence is only safe when absence is measured. Silence without measurement is how fleets die unnoticed.

## Overlap and locking

Schedules drift. A job that takes 12 minutes on a 10 minute cadence overlaps itself, and now two copies
are writing the same record. Two defences, use both:

- **A lock per job**, acquired at start, released at exit, with a stale-lock timeout so a crashed run
  does not block the job forever.
- **An idempotency key** derived from the job name plus its intended period, so a duplicate run
  recognises itself and exits.

## Put expensive work off-peak

Three costs vary by time: model inference, third-party API quota, and your own attention. If your
provider prices peak and off-peak differently, the difference is usually large enough to matter more
than any optimisation you will do that week.

Practical shape:

- Nightly consolidation, indexing and analysis: off-peak window.
- User-facing or time-sensitive work: whenever it is needed, cost second.
- Anything that might need a human: business hours in the operator's timezone, not the server's.

## Job shapes that earn their place

| Shape | Typical cadence | Output | Silence rule |
|---|---|---|---|
| Health probe | 5 to 15 minutes | One line in a state file | Quiet unless a probe fails |
| Watchdog for silent jobs | 15 to 30 minutes | Alert only | Quiet when all heartbeats are fresh |
| Message intake | 3 to 5 minutes | Triaged items | Quiet when inbox is empty |
| Daily digest | Once, morning | One message | Always sends, this is the heartbeat for humans |
| Weekly analysis | Once, off-peak | One document | Sends even when the finding is "no change" |
| Consolidation | Nightly, off-peak | Rewritten memory plus a log line | Quiet unless a write is refused |
| Cleanup and rotation | Daily | Log line only | Quiet unless something is over threshold |
| Backup | Daily plus weekly | A verified restore point | Quiet on success, loud on failure |

## The audit you should run monthly

Pull the run records for every job and answer four questions:

1. Which jobs produced **no output at all** in the period? Those are broken or pointless, and you have
   to decide which.
2. Which jobs **failed and retried** more than once? Those are flaky by design.
3. Which jobs cost more than they returned? Those are candidates for deletion.
4. Which jobs has **nobody opened the output of**? Those are theatre.

Deleting jobs is a feature. A fleet of nine jobs you trust beats a fleet of thirty you do not.

## One more thing

The moment a job can send something to a human, it needs the outbound gate from
[guardrails](04-guardrails.md). A cron fleet without a message gate is an unbounded megaphone with
your name on it.
