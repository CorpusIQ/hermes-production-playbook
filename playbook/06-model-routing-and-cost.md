# 6. Model routing and cost

Cost problems in agent systems are rarely caused by the price of a model. They are caused by routing
decisions made by the model itself, at request time, with no memory of what it chose last time.

## Route before the request, not inside it

The reliable pattern is a deterministic router that runs first:

```
incoming task  ->  classify by shape  ->  pick a lane  ->  call that model
```

Classification is based on properties of the task, not on the model's opinion of itself:

- **Mechanical**: transform, extract, rename, format, summarise to a fixed shape. Cheapest capable
  model, low temperature, tight output schema.
- **Reasoning**: plan, critique, diagnose, reconcile, write prose that has to persuade. Expensive
  model, and only when the task genuinely needs it.
- **Deterministic**: arithmetic, dates, parsing, file manipulation, HTTP calls. No model at all.

That last lane is the one people skip, and it is usually the largest saving. Anything with an exact
answer should be computed, not generated.

## Bounded lanes need bounded time

A local or cheap model in a lane that must finish in five seconds needs a hard timeout in that lane,
not a hopeful one. Two numbers per lane:

- **soft timeout**: retry or fall through
- **hard timeout**: kill, and escalate to the next lane or fail the job

Without a hard timeout, one slow call becomes a hung job, which becomes a missed schedule, which becomes
a silent gap in your data that you find a month later.

## A soft model must not decide its own escalation

The most expensive design sees each call ask the model "are you confident?" and escalate on low
confidence. Models are badly calibrated about themselves in both directions, and the cost is unbounded
because nothing limits how often the expensive path is taken.

Escalation belongs to the router, based on observable facts: the lane timed out, the output failed
schema validation, or the verification step disagreed. Those are countable, and countable things can be
capped.

## Circuit breakers, and what they protect

Wrap every provider in a breaker that opens after a small number of consecutive failures and stays open
for a fixed period. This protects three things: your budget, your latency, and the provider's opinion of
you.

The subtle benefit is honesty. A breaker that is open tells you the truth immediately. Retry loops hide
the failure until the invoice arrives.

## Where the money actually goes

In practice, ranked by what usually matters:

1. **Retries without a ceiling.** One failing job retrying every two minutes all night.
2. **Context re-sent on every turn.** Long conversations that re-send the same documents.
3. **Expensive models on mechanical work.** Summarising, classifying, extracting with the top-tier model
   because it was the default.
4. **Peak pricing.** The same work at a different hour costs materially less.
5. **Nothing cached.** Identical prefixes, identical prompts, no reuse.

Only number three is a routing decision. The other four are engineering, and they are cheaper to fix.

## A working policy shape

```yaml
lanes:
  deterministic:   { use: none }                       # compute it
  mechanical:      { model: small-cheap, temp: 0.1, timeout_s: 20 }
  reasoning:       { model: large,       temp: 0.4, timeout_s: 180 }
escalation:
  trigger: [timeout, schema_invalid, verification_mismatch]
  max_escalations_per_hour: 20
budget:
  daily_ceiling_usd: 10
  on_breach: refuse_new_calls_and_alert
peak:
  avoid_hours_local: [18, 19, 20, 23, 0, 1, 2]
```

The important line is `on_breach`. A budget that produces a dashboard is a report. A budget that refuses
calls is a control.
