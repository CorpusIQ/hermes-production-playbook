# 4. Guardrails

A guardrail is not a rule you write in a prompt. A guardrail is a check the code performs that the
agent cannot argue with, that fails closed when it is uncertain, and that leaves a receipt either way.

Everything else is a suggestion wearing a safety costume.

## The four classes

| Class | The question it answers | The control | The test |
|---|---|---|---|
| Outbound | May this message leave the system, to this person, for this reason? | A gate in the send path, not in the prompt | Send to a forbidden recipient and confirm it is refused |
| Spend | May this cost money right now? | A hard ceiling checked before the request, plus a daily ledger | Set the ceiling below the cost and confirm refusal |
| Destructive | May this be undone? | Preflight requiring an executed escape route, not an assumed one | Remove the backup and confirm the action refuses |
| Secrets | Is this value safe to write down? | Values from the environment only, and a scanner in pre-commit | Plant a fake key in the tree and confirm the commit fails |

## Fail closed

The default when a guard cannot decide is refuse. A guard that allows on error is not a guard, it is a
logger with a delay.

This means the guard's own failure is a production incident, and it should be monitored like one. When
your message gate is down, you are down. Say it out loud so nobody "fixes" it by bypassing it under
pressure.

## Prompts are not enforcement

The most expensive guardrail mistake is believing you have one because the system prompt says "never
send email without approval". A prompt is input to a model. The model is the thing you are guarding
against. When the context is confusing, or the instruction conflicts with a more specific one, a model
will do what looks locally right.

Enforcement lives where the model has no vote: the function that actually performs the action.

## Receipts, both ways

Every gate call writes a line: what was attempted, what was decided, why, and against which policy.
A refusal is as important to record as an approval, because the refusals are how you find out that
your rules are wrong.

A receipt also settles the most common argument in an incident review: whether the gate allowed it or
was bypassed. Without receipts you are reconstructing intent from logs written by the component under
suspicion.

## The tripwire has to arm itself and never disarm itself

If you have a kill switch, it must turn on automatically when a threshold trips, and it must require a
human to turn it off. A tripwire that clears itself teaches you to wait it out, which means it will be
cleared during the exact incident it was built for.

The awkward consequence, which you should accept in advance: an armed tripwire will block things you
wanted, including messages to your own team. That is the correct trade. Write down the one escape you
allow (a single address, or a single command) and make every use of it a receipted event.

## Test the gate by making it refuse

A gate nobody has seen refuse is not a gate, it is decoration. Before you trust one:

1. Attempt the forbidden action deliberately.
2. Confirm the refusal is the gate's, not the target system's.
3. Confirm the receipt was written.
4. Confirm the rest of the pipeline still completed, so a refusal does not look like a crash.

Do this again after every change to the gate. The failure mode you are hunting is a gate that has been
silently reduced to a pass-through by a well meaning refactor.

## Keep the guardrails few and load bearing

Five rules that always run beat forty that nobody remembers. In practice the ones that earn their place
are:

1. No message leaves without passing the gate.
2. No spend above the ceiling without an explicit approval object.
3. No irreversible action without an executed escape route.
4. No secret in the tree, the logs, or the model's context.
5. If the guard is down, the action is down.

Write those five in the repository and let the rest be convention.
