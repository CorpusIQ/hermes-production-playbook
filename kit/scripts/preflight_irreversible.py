#!/usr/bin/env python3
"""Preflight for an irreversible action.

Refuses to authorise a destructive step unless an escape route has been EXECUTED and
verified in this same run. An escape route that is merely believed to exist is the most
common cause of an unrecoverable mistake.

Usage:
    python3 preflight_irreversible.py \
        --action "drop table customers" \
        --escape "test -s /backups/customers-2026-12-10.sql" \
        --description "backup verified non-empty"

Exit codes:
    0  escape route verified, action may proceed
    1  escape route failed, action refused
    2  usage error or empty escape route (fail closed)

Standard library only, so it is readable before you trust it.
"""
import argparse
import json
import os
import shlex
import subprocess
import sys
import time

RECEIPT = os.environ.get("PREFLIGHT_RECEIPT", "preflight-receipts.jsonl")


def write_receipt(record):
    """Append one line. A refusal is as important to record as an approval."""
    try:
        with open(RECEIPT, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, separators=(",", ":")) + "\n")
    except OSError as exc:  # never let logging failure silently pass a gate
        print(f"preflight: cannot write receipt: {exc}", file=sys.stderr)
        return False
    return True


def main():
    p = argparse.ArgumentParser(description="Fail-closed preflight for destructive actions")
    p.add_argument("--action", required=True, help="what you are about to do")
    p.add_argument("--escape", required=True, help="shell command proving recovery is possible")
    p.add_argument("--description", default="", help="what the escape command proves")
    p.add_argument("--timeout", type=int, default=60, help="escape command timeout in seconds")
    p.add_argument("--dry-run", action="store_true", help="evaluate without writing receipts")
    args = p.parse_args()

    base = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "action": args.action,
        "escape": args.escape,
        "description": args.description,
    }

    if not args.escape.strip():
        base.update(decision="refused", reason="empty escape route")
        if not args.dry_run:
            write_receipt(base)
        print("REFUSED: no escape route supplied", file=sys.stderr)
        return 2

    try:
        proc = subprocess.run(
            shlex.split(args.escape) if not any(c in args.escape for c in "|&;>") else args.escape,
            shell=any(c in args.escape for c in "|&;>"),
            capture_output=True,
            text=True,
            timeout=args.timeout,
        )
        code, out = proc.returncode, (proc.stdout or proc.stderr or "").strip()
    except subprocess.TimeoutExpired:
        code, out = 124, f"escape route timed out after {args.timeout}s"
    except OSError as exc:
        code, out = 127, str(exc)

    allowed = code == 0
    base.update(
        decision="allowed" if allowed else "refused",
        escape_exit=code,
        escape_output=out[:500],
    )
    if not args.dry_run and not write_receipt(base):
        # a gate that cannot record its decision must not authorise anything
        print("REFUSED: receipt could not be written", file=sys.stderr)
        return 1

    if allowed:
        print(f"ALLOWED: escape route verified ({args.description or args.escape})")
        return 0

    print(f"REFUSED: escape route failed (exit {code}): {out[:300]}", file=sys.stderr)
    print("The action was not authorised. Fix the recovery path, then run this again.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
