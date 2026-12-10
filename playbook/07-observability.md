# 7. Observability

You do not need to watch your agent think. You need to be able to answer five questions after the fact,
without reading a transcript.

1. Did it run?
2. What did it decide?
3. What did it change?
4. What did it cost?
5. What did it refuse?

If your logging answers those five, you can operate. If it stores every token of every conversation,
you have a searchable pile that gets slower every week and still does not answer question five.

## Log the decision, not the dialogue

One line per meaningful act, in a machine-readable format, appended, never edited:

```json
{"ts":"2026-12-10T14:02:11Z","job":"inbox-triage","decision":"forward","reason":"sender matches escalation list","target":"ops@example.com","cost_usd":0.004,"outcome":"sent","receipt":"mb-8842"}
```

The four fields that matter most are decision, reason, outcome and receipt. The transcript is a
debugging tool, and it belongs in a place that can be deleted.

## Measure absence, not just activity

The failure that hurts most is a job that stopped. Nothing logged an error because no code ran. The only
way to catch it is to record an expected heartbeat and compare.

```
expected:  job name, cadence, last_run_max_age
observed:  run records
alert:     any job whose age exceeds 3x its cadence
```

Three times, not two, because a single missed cycle is usually a slow machine and a page at two cycles
trains people to ignore pages.

## Rotate, or your log becomes the incident

Append-only logs grow. Left alone they become the largest file on the box, they get slower to search,
and eventually something dies writing to a full disk at three in the morning.

Rotate on size, not on time alone, with a hard trigger:

- Rotate at a size threshold you chose, keep a fixed number of archives, compress them.
- Alert if a single day's file exceeds the threshold by a large multiple. That is a runaway loop, and
  the log is telling you.

## What to alert on, and what to never alert on

Alert on:

- A gate refusal rate that jumps, which usually means a rule is wrong or a prompt broke.
- A job whose heartbeat is stale.
- Spend crossing a threshold at a rate that will pass the daily ceiling before the day ends.
- Any secret scanner hit, no exceptions.
- A verification step disagreeing with a claim of success.

Do not alert on:

- Routine completions. Those belong in the log, and only the log.
- "Nothing found" for a job whose contract says silence when clean.
- Cost for its own sake. Alert on rate of change, not on absolute hourly spend.

## The report the operator actually reads

Once a day, one message, in the form a human can act on:

```
Ran: 14 jobs. Failed: 1 (weekly-seo, timeout at 180s).
Refused: 2 outbound (1 unknown sender, 1 over daily cap).
Spent: $1.84 today, $7.10 this week, ceiling $10/day.
Needs you: 1 decision (pricing reply, queued 4h).
```

Four lines. Job health, gate activity, cost, and the thing that needs a human. If a day has nothing to
report, say that in one line, because the absence of the report is indistinguishable from the absence
of the system.

## Keep the evidence

When something has to be proven later, keep the raw thing: the HTTP status, the message id, the row
count, the file hash. Summaries are for humans reading now. Evidence is for the question "are you sure
this happened", which arrives days later and cannot be answered by a summary written by the component
under suspicion.
