# AGENTS.md template

The repository contract. Any agent working in this repo reads this first. It answers three questions:
where things live, what done means, and how to verify each kind of work.

Keep it under two screens. An agent that has to read a novel before starting will skip it.

---

## Scope

This file governs work in `{repo}`. It does not restate voice or doctrine; those live in
`{path to soul or style guide}`. On conflict, `{which wins}`.

## Where things live

```
skills/         procedural knowledge, loaded on demand
scripts/        executable helpers
data/           state, logs, generated artifacts
cron/           schedule definitions
docs/           human documentation
```

## Definition of done

All four, every time:

1. The artifact exists, produced by the real tool, not described.
2. It is verified in this session by a named probe, and the raw result is quoted: exit code, HTTP
   status, read-back line.
3. The action is written to `{log path}`.
4. Anything external is re-verified at the live target after the change, not at a local copy.

## How to verify, by kind of work

| Kind | The probe |
|---|---|
| File change | Read the file back and grep the changed string. A successful write call is not proof of content. |
| Web page | `curl -s -o /dev/null -w '%{http_code}' -L` with a cache busting query, then grep the body for the changed string. 200 alone proves nothing. |
| Deploy or pull request | Merged is not live. Probe production after the build lands. |
| Email | Read back the sent item and confirm recipient and subject. |
| Scheduled job | Confirm it is registered and one real execution produced its output. |

## Conventions

- {branching: never commit directly to main; one branch per change}
- {commit style}
- {test command that must pass}
- {no secrets in the tree; values from the environment only}

## Escalation

Stop and report rather than guessing when: the spec is ambiguous about the artifact, a required input is
missing, or the change would touch {protected area}. Never invent a value to keep going.
