---
name: secrets-hygiene
description: Use when handling credentials, tokens, API keys or anything that authenticates.
---

# Secrets hygiene

A credential in the wrong place is worse than a missing feature, because the failure is silent, remote,
and permanent.

## Rules

1. **Values come from the environment, never from the tree.** A file in the repository is a file in
   somebody's clone, and in somebody's backup, and in somebody's search index.
2. **One identity per agent.** A shared credential makes attribution impossible, so an incident becomes
   a mystery and a revocation becomes an outage.
3. **Never echo a value.** Not into logs, not into memory, not into an error message, not into a report.
   Log the event: "token refreshed", never the token.
4. **Never print a secret to help someone.** If somebody needs a value, give them the value through the
   channel that belongs to secrets, which is not a chat transcript.
5. **Rotation is the response to exposure**, not deletion. Assume anything written down is already read.

## The scanner that earns its place

A pre-commit check for the shapes you actually use: long random strings, known prefixes, private key
headers, and the names of your own credentials. It must block the commit, not warn about it.

Test it by planting a fake key and confirming the commit fails. A scanner that has never blocked anything
is not running.

## Where secrets leak in practice

| Place | How it happens |
|---|---|
| Logs | A debug print, or a request object serialised whole |
| Error traces | A header included in an exception message |
| Memory or context | A tool result containing a key, stored as a fact |
| Screenshots | A terminal scrolled to the wrong line |
| Backup files | `.env` copied next to the app "just in case" |
| Repo history | Deleted in a later commit, present forever in the history |

That last one is why the scanner blocks the commit. A secret removed in the next commit is not removed.

## What a good setup looks like

```
.env                    gitignored, local, the only place values live
.env.example            committed, keys only, values empty or obviously fake
secrets/ or a manager   gitignored, one file per purpose, file mode 600
deploy                  injects values at run time from the environment
logs                    redact anything matching the scanner's patterns
```

## When a secret is exposed

1. Rotate first. Do not investigate first, do not confirm first. Rotate.
2. Then find every place it was used and update them.
3. Then find out how it got out, and fix that, because rotating a value does not close the path.
4. Record the event, never the value.
