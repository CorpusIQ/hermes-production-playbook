---
name: worker-brief
description: Use when dispatching a subagent or second agent to do a task.
---

# Worker brief

A subagent knows nothing about your conversation. Every brief is a standalone document, and the quality
of the output is almost entirely decided before the work starts.

## The brief has seven parts

1. **The goal, as an artifact.** Not "improve the page". "The file at path X contains the new heading
   and returns 200 at URL Y."
2. **Context the worker cannot discover.** Paths, credentials, prior decisions, what has already been
   tried and why it failed.
3. **Constraints.** What it may change, what it must not touch, which repo, which branch.
4. **Output contract.** Exact shape: file path, schema, function signature. With one worked example.
5. **Verification.** The command or check that proves it worked, and the expected result.
6. **Escalation rule.** What to do when something is missing: stop and report, never invent. Say it
   explicitly, because the default behaviour is to fill gaps with plausible guesses.
7. **Budget.** Time, tool calls, or scope. Work that can run forever will.

## Say what done means, in the brief

The single most common failure is a worker that finishes something adjacent to what was wanted and
reports success. If the brief does not name the artifact, the worker picks one.

## Ground it, do not guide it

Give the facts it needs. Do not give it your reasoning about every alternative, because it will try to
satisfy all of them. One intent, stated once, with the evidence attached.

## Never ask a worker to decide

If the task requires a design decision, it is not a worker task. Workers execute decisions. Ask for the
options yourself, decide, then brief.

## Ask for evidence, not enthusiasm

Require the raw output: the command, the exit code, the line read back. A worker summary is a self
report, and self reports are wrong often enough that they must be checked. For anything with an external
effect, require a handle you can verify yourself: a URL, an id, an absolute path.

## Reading the result

- Did it produce the artifact, or describe producing it?
- Does the count match what you asked for?
- Did it claim something it could not have verified from its own environment?

If the answer to the last one is yes, verify before you pass it on. The cost of one check is a minute.
The cost of relaying an unverified claim is your credibility.
