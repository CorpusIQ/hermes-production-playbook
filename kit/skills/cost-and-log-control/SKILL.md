---
name: cost-and-log-control
description: Use when spend, log size or file growth is climbing faster than it should.
---

# Cost and log control

Two resources grow silently until they break something: money and disk. Both are controlled the same
way, with a ceiling that refuses rather than a dashboard that reports.

## Spend

**Ceilings live in code.** A daily ceiling, checked before the request, that refuses new calls when it is
reached. A budget that only produces a chart is a report.

Three numbers per system:

- **daily ceiling**: the point at which new work stops
- **alert rate**: a rate of spend that will pass the ceiling before the day ends, not the absolute hour
- **cost per unit of work**: what one job, one email, one report actually costs, so you can tell whether
  a day is normal

The ranking of causes, in the order they usually turn out to be true:

1. Retries without a ceiling
2. Context re-sent on every turn
3. An expensive model on mechanical work
4. Peak pricing for work that could run off-peak
5. Nothing cached

Only item three is a routing decision. The rest are engineering, and they are cheaper to fix.

## Logs

Append, rotate on size, keep a fixed number of archives, compress them.

- A size trigger, not a time trigger alone, because a runaway loop fills a disk in hours and a daily
  rotation does not notice.
- An alert when a single day's file exceeds the threshold by a large multiple. That is a loop, and the
  log is telling you.
- Never a log line without a timestamp, and never a value that a scanner would block.

## The general shape

```python
def guard(path, ceiling):
    size = current_size(path)
    if size > ceiling:
        rotate(path, keep=5)
        if size > ceiling * 10:
            alert(f"runaway growth: {path} at {size} bytes")
```

Small, boring, and it prevents the class of incident where a full disk takes down things that had
nothing to do with logging.

## What to watch, not what to measure

A metric nobody reads is decoration. Pick four and alert on them: daily spend, log growth per day, count
of refused actions, and the age of the oldest unrotated file. Everything else is available on request.

## When a ceiling is reached

Refuse, alert, and name what is queued. Do not degrade silently, and do not raise the ceiling yourself
unless raising it is the documented decision. A ceiling that moves itself is not a ceiling.
