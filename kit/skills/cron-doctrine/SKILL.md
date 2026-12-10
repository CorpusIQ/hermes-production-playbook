---
name: cron-doctrine
description: Use when writing, auditing or debugging a scheduled job.
---

# Cron doctrine

A scheduled job is a contract with your future self. Write the contract down or the job will drift into
something nobody can audit.

## Every job declares seven fields

| Field | Meaning | Default if you skip it |
|---|---|---|
| Cadence | When it fires | It fires at whatever time was convenient when written, forever |
| Timeout | Seconds before the run is killed | One hang blocks the slot and skips the next run silently |
| Output | The exact artifact produced | Failure becomes indistinguishable from nothing to do |
| Silence | Whether an empty result reports | You are trained to ignore the fleet by noise |
| Idempotency | What happens if it runs twice | Duplicate messages, duplicate records |
| Cost ceiling | What the run may spend | A retry loop becomes a monthly invoice |
| Owner | Who is expected to notice absence | Nobody |

A job missing any of these is a draft, whatever its schedule says.

## Silence rule

**A job that finds nothing says nothing.** Then an alert means something happened.

The corollary: silence is only safe when absence is measured. Every job writes a run record before it
does any work, and a separate watchdog compares the age of the newest record to 3x the cadence. Three
times, not two, because a single missed cycle is usually a slow machine and pages at two cycles get
ignored.

## Before you write the job body

1. Name the artifact. If you cannot, stop.
2. Ask what happens if it runs twice. If the answer involves a duplicate side effect, add the lock and the
   idempotency key first.
3. Ask who notices if it stops. If the answer is nobody, that is the first thing you build.

## Structure

```
1. acquire lock (stale timeout: 2x the expected duration)
2. write run record: started, job, period, attempt
3. check idempotency key: if already done for this period, exit 0 silently
4. do the work, bounded by the timeout
5. verify the effect from outside the work step
6. write run record: finished, outcome, counts, cost
7. release lock
```

Step 5 is the one people skip. A run that reports success because its own code finished has verified
nothing.

## Traps

- **Overlap.** A 12 minute job on a 10 minute cadence overlaps itself. Lock, or lengthen the cadence.
- **Retry storms.** Retries need a ceiling per period and exponential backoff. Unbounded retry is the
  single most common cause of a surprise invoice.
- **Peak pricing.** Expensive work belongs in an off-peak window you chose deliberately.
- **Silent failure at the scheduler.** The job that never fired logged no error because no code ran. Only
  the heartbeat catches it.
- **Jobs nobody reads.** Pull the outputs once a month. A job whose output nobody has opened is theatre,
  and deleting it is an improvement.

## Audit monthly

For every job: produced no output at all (broken or pointless), failed and retried (flaky by design),
cost more than it returned (delete candidate), output never opened (theatre).

A fleet of nine jobs you trust beats thirty you do not.
