# 2. Memory that holds

Every long-running agent eventually hits the same wall: memory grows, writes start failing, and the
agent keeps working while quietly learning nothing. It looks healthy from the outside. The only symptom
is that it starts repeating mistakes it had already fixed.

The cause is almost always a cap. Most memory stores have one, often small, and the failure is silent
because a write that is refused inside a tool call is not an exception the agent reports. It is a
no-op.

## Decide what to forget first

The instinct is to ask "what should it remember?" That question has no answer. Ask instead: **what is
allowed to leave?** An agent with no forgetting policy has a memory that grows monotonically until it
hits the cap, and then it stops learning.

Four tiers work for almost any setup:

| Tier | Lifetime | What lives there | Failure if you get it wrong |
|---|---|---|---|
| Hot state | Hours to days | What is happening right now, current task, open threads | Stale state drives wrong decisions |
| Warm entities | Weeks to months | Facts about people, projects, systems, decisions, each one addressable by name | Unbounded growth of near-duplicate facts |
| Cold journal | Forever, append only | What happened and when, one line per event | Cannot answer "what did you know last Tuesday" |
| Reference | Until superseded | Documents, guides, procedures, versioned | Agent cites a retired policy as current |

The discipline that makes this work is that **every write declares its tier**. If the agent has to
guess where something goes, it belongs in warm entities at most, and it will need consolidation later.

## The cap is a design input, not an obstacle

Know three numbers:

1. The hard ceiling of your store.
2. The point where you want to be warned, usually 90 percent.
3. The size of an average write, so you know how many writes you have left.

Then decide, in advance, what happens at 90 percent. The two honest options are consolidate (merge
duplicates, promote the important ones, drop the rest) and expand (raise the cap deliberately). What
must not happen is the third option, which is what actually happens: nothing, until writes stop.

A guard that reports utilisation on a schedule is not optional here. Silent write failure is the single
most common way a memory system dies.

## Consolidation needs a budget

Consolidation is an agent reading its own memory and rewriting it. That costs tokens, and it can go
wrong in a specific way: it deletes the thing that mattered because at consolidation time it looked
unimportant.

Two rules keep it safe:

- **Append, do not overwrite, when unsure.** Promote a compressed version and keep the original in the
  journal until the next cycle has survived contact with reality.
- **Never consolidate and act in the same cycle.** Consolidate at a time when nothing else depends on
  the outcome, and let the next working cycle notice if something went missing.

## What never goes in memory

- Credentials of any kind. A memory store is the least protected place in your stack and the most
  likely to be dumped, exported, or read by a future agent with fewer scruples than you have today.
- Full transcripts of conversations containing third-party personal data. Keep the decision, drop the
  dialogue.
- Anything you would not paste into a public issue thread tomorrow.

## Two tests that tell you whether it works

**The reconstruction test.** Ask: what did you know on a specific date last week, and where did you
learn it? If the answer requires guessing, the journal is not doing its job.

**The forgetting test.** Ask: name three things you deliberately do not remember, and why. An agent
that cannot answer this is not forgetting on purpose, it is forgetting by accident, and you will find
out which at the worst possible moment.

## A minimum viable shape

If you are starting from nothing, this is enough:

```
state/current.json        rewritten every cycle, small, hot only
memory/entities.jsonl     one fact per line, keyed by (category, name), upsert
journal/YYYY-MM.jsonl     append only, one line per event, never edited
reference/                versioned documents with a frontmatter date
```

Plus one scheduled job that reports utilisation and refuses to fall silent. Everything else is an
improvement on that, and none of it works without the guard.
