---
name: verification-discipline
description: Use when reporting work as done, or before claiming a check passed.
---

# Verification discipline

A successful tool call is not a completed task. The gap between the two is where agents lose trust.

## The rule

Every claim of done carries a probe and its raw result: an exit code, an HTTP status, a read-back line,
a row count. Quoted, not paraphrased.

"The deploy succeeded" is not a claim you can make. "HTTP 200 on the live URL with the new string present"
is.

## Verify at the target, not at the source

- A file write is verified by reading the file back and grepping the changed string.
- A deploy is verified at the live URL, with a cache busting query, not on the local build.
- An email is verified in the sent folder, recipient and subject.
- A scheduled job is verified by one real execution that produced its output.
- A merged pull request is verified in production after the build lands, because merged is not live.

## The five ways a "pass" lies

1. **The process exited zero.** It may have done nothing.
2. **The endpoint returned 200.** The page may contain the old content.
3. **The tool said success.** The tool reports its own call, not the effect.
4. **The tests passed.** They may not cover the thing you changed, and a suite of zero tests passes.
5. **The file exists.** It may be empty, truncated, or the previous version.

Every one of these is caught by reading back the actual thing.

## Check the shape of a result, not just its presence

- Does the count match what you asked for? If you were asked for all of something, count them.
- Do declared totals agree with the enumerated rows? When they disagree, re-fetch, never pick the nicer
  number.
- Is the value inside the expected range? A latency of 0.002 seconds on a network call is a bug, not a
  win.

## Say what you could not verify

A report that ends with "unverified: X, because Y" is more useful than one that quietly omits X. The
gaps you name are the ones that get closed.

## When someone else reports done

Verify first, act second. A subagent, a second agent, or a colleague reporting success is a claim.
Read the target yourself. The verification takes a minute, and the alternative is a customer finding the
gap.
