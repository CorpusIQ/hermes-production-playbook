# 8. Failure modes

Twelve ways production agents actually fail, ordered by how often they turn out to be the cause. Each
one has a symptom that tells you which it is, and a fix that is usually smaller than the incident.

---

### 1. The silent stop

**Symptom:** nobody has seen output from a job in weeks, and no error exists.
**Cause:** the scheduler stopped dispatching, or a run failed before its first log line.
**Fix:** every job writes a run record before doing any work. Something external checks the age of the
youngest record.

### 2. The talking pass-through

**Symptom:** a guardrail exists, and something got through anyway.
**Cause:** the guard was written in a prompt, or a refactor reduced it to a conditional that returns
true.
**Fix:** the guard sits in the function that performs the action, and there is a test that makes it
refuse.

### 3. The confident stale

**Symptom:** a report that was right last month and is wrong this month, with no warning.
**Cause:** context came from a cached document, a snapshot, or memory that was never invalidated.
**Fix:** every fact carries a date. Anything older than the task tolerates is fetched again or the job
fails loudly.

### 4. The unbounded retry

**Symptom:** the invoice.
**Cause:** an error handler that retries on any failure, with no ceiling and no backoff.
**Fix:** a ceiling per job per period, exponential backoff, and a circuit breaker that opens.

### 5. The duplicate side effect

**Symptom:** the same message sent twice, the same record created twice.
**Cause:** overlapping runs, or a retry after a timeout where the first attempt actually succeeded.
**Fix:** a lock per job, plus an idempotency key the target system or your own store can deduplicate on.

### 6. The memory cap

**Symptom:** the agent keeps repeating mistakes it had already learned from.
**Cause:** memory writes are being refused at the ceiling and nothing reports it.
**Fix:** report utilisation on a schedule, warn at 90 percent, and have a consolidation or expansion
decision made in advance.

### 7. The context rot

**Symptom:** quality degrades slowly over a long session until responses are shallow.
**Cause:** the conversation outgrew what fits, and compression summarised the instructions rather than
the discussion.
**Fix:** start a fresh session per task, with the instructions reloaded, and pass state deliberately
rather than carrying it.

### 8. The identity leak

**Symptom:** an action attributed to a person who did not do it.
**Cause:** every agent sharing one credential or one account, so attribution is impossible.
**Fix:** one scoped identity per agent, with its own token, and every action logged with the agent that
took it.

### 9. The secret in the log

**Symptom:** a credential appears in a log file, a memory entry, an error trace, or a screenshot.
**Cause:** a debug print, a serialised request object, or a traceback containing a header.
**Fix:** a scanner in pre-commit and in the log writer for known secret shapes, plus rotation as the
response, not deletion.

### 10. The approval that approves everything

**Symptom:** the human clicks approve without reading, and one day approves the wrong thing.
**Cause:** too many low-value questions, which trains rubber stamping.
**Fix:** classify actions, and make the routine path not ask at all. Reserve questions for commitments
and irreversible actions so the question itself is the signal.

### 11. The verification that cannot fail

**Symptom:** everything reports success, including the failures.
**Cause:** the success check tests something that is always true, such as whether the process exited,
rather than whether the intended effect happened.
**Fix:** verify the effect at the destination, from a different code path. Read back the sent item, the
written row, the served page.

### 12. The drift

**Symptom:** the system works, then slowly stops matching what you said it should do.
**Cause:** no written expectation, so every change is locally reasonable and cumulatively wrong.
**Fix:** a short document per subsystem that says what should be true, and a scheduled check that
compares the live system to it. Drift is only detectable against a written standard.

---

## The pattern behind all twelve

Every one of them is an absence that produced no signal: an absent run, an absent refusal, an absent
date, an absent ceiling, an absent record, an absent attribution.

Agents do not fail loudly by default. The work of productionising one is almost entirely the work of
making absence observable.
