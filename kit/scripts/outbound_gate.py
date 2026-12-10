#!/usr/bin/env python3
"""Fail-closed gate for anything leaving the system.

Classification comes from the FACTS of the message (recipient, purpose, count today), never
from the sender's opinion about whether it is fine. A gate that trusts the caller is a log.

Usage:
    python3 outbound_gate.py --to someone@example.com --purpose reply --check-only
    python3 outbound_gate.py --to someone@example.com --purpose promo

Decisions:
    allow    exit 0
    modify   exit 0, prints the rewritten recipient or subject on stdout
    deny     exit 1, reason on stderr

Both allow and deny write a receipt. The refusals are how you find out your rules are wrong.
"""
import argparse
import json
import os
import re
import sys
import time

RECEIPT = os.environ.get("OUTBOUND_RECEIPT", "outbound-receipts.jsonl")

# Edit these to match your world. Keep the list short and load bearing.
ALLOWED_DOMAINS = set(
    d.strip().lower()
    for d in os.environ.get("OUTBOUND_ALLOWED_DOMAINS", "example.com").split(",")
    if d.strip()
)
OPERATOR_ADDRESS = os.environ.get("OUTBOUND_OPERATOR", "operator@example.com").lower()
DAILY_CAP = int(os.environ.get("OUTBOUND_DAILY_CAP", "50"))

# Purposes that create an obligation need an approval object, not a gate pass.
COMMITMENT_PURPOSES = {"pricing", "contract", "partnership", "refund", "legal"}

SCANNER = [
    (re.compile(r"\bsk-[A-Za-z0-9]{16,}"), "api key in body"),
    (re.compile(r"\bghp_[A-Za-z0-9]{20,}"), "github token in body"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key in body"),
]


def receipt(record):
    try:
        with open(RECEIPT, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, separators=(",", ":")) + "\n")
        return True
    except OSError as exc:
        print(f"outbound_gate: cannot write receipt: {exc}", file=sys.stderr)
        return False


def sent_today():
    """Count today's sends from the receipt log. Cheap, and it cannot be argued with."""
    if not os.path.exists(RECEIPT):
        return 0
    today = time.strftime("%Y-%m-%d", time.gmtime())
    count = 0
    with open(RECEIPT, encoding="utf-8") as fh:
        for line in fh:
            try:
                rec = json.loads(line)
            except ValueError:
                continue
            if rec.get("decision") == "allow" and rec.get("ts", "").startswith(today):
                count += 1
    return count


def decide(to, purpose, body, approval):
    facts = {"to": to.lower(), "purpose": purpose.lower(), "body_len": len(body)}

    for pattern, label in SCANNER:
        if pattern.search(body):
            return "deny", f"secret scanner hit: {label}", facts

    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", facts["to"]):
        return "deny", "recipient is not a valid address", facts

    domain = facts["to"].split("@", 1)[1]
    is_operator = facts["to"] == OPERATOR_ADDRESS
    is_known = any(domain == d or domain.endswith("." + d) for d in ALLOWED_DOMAINS)

    if facts["purpose"] in COMMITMENT_PURPOSES and not approval:
        return "deny", f"purpose '{purpose}' needs an approval object", facts

    if not is_known and not is_operator and not approval:
        return "deny", f"domain '{domain}' is not on the established list and there is no approval", facts

    if sent_today() >= DAILY_CAP:
        return "deny", f"daily cap reached ({DAILY_CAP})", facts

    return "allow", "within established scope", facts


def main():
    p = argparse.ArgumentParser(description="Fail-closed gate for outbound messages")
    p.add_argument("--to", required=True)
    p.add_argument("--purpose", required=True, help="reply | followup | promo | pricing | ...")
    p.add_argument("--body-file", default=None, help="path to the message body for scanning")
    p.add_argument("--approval", default=None, help="path to an approval object (JSON)")
    p.add_argument("--check-only", action="store_true", help="decide but do not record a send")
    p.add_argument("--dry-run", action="store_true", help="decide without writing any receipt")
    args = p.parse_args()

    body = ""
    if args.body_file:
        try:
            body = open(args.body_file, encoding="utf-8").read()
        except OSError as exc:
            # fail closed: an unreadable body means an unscanned body
            print(f"DENY: cannot read body file: {exc}", file=sys.stderr)
            return 1

    approval = None
    if args.approval:
        try:
            approval = json.load(open(args.approval, encoding="utf-8"))
            expires = approval.get("expires")
            if expires and expires < time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()):
                print("DENY: approval has expired", file=sys.stderr)
                return 1
        except (OSError, ValueError) as exc:
            print(f"DENY: unreadable approval object: {exc}", file=sys.stderr)
            return 1

    decision, reason, facts = decide(args.to, args.purpose, body, approval)
    record = {"ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "decision": decision, "reason": reason, **facts}

    if not args.dry_run and decision == "allow" and args.check_only:
        record["decision"] = "allow_check_only"
    if not args.dry_run and not receipt(record):
        print("DENY: receipt could not be written, so the send is not authorised", file=sys.stderr)
        return 1

    if decision == "allow":
        print(f"ALLOW: {args.to} ({reason})")
        return 0

    print(f"DENY: {reason}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
