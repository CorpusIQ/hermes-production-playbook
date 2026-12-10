#!/usr/bin/env python3
"""Detect silent failure: a job that stopped looks exactly like a job with nothing to do.

Each job appends a run record. This compares the age of the newest record to the job's
expected cadence and reports anything that has gone quiet.

Usage:
    python3 health_probe.py --schedule schedule.json --records runs.jsonl
    python3 health_probe.py --schedule schedule.json --records runs.jsonl --quiet

Exit codes:
    0  every expected job is fresh
    1  at least one job is stale (silent failure) or has never run
    2  the probe could not read its inputs (treated as unhealthy on purpose)

Wire it into a cron that runs every ~15 minutes and mails only on exit 1.
"""
import argparse
import calendar
import json
import sys
import time

TOLERANCE = 3.0  # a job is stale at 3x its cadence, not 2x: 2x pages on slow machines


def load_jsonl(path):
    newest = {}
    try:
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except ValueError:
                    continue
                job = rec.get("job")
                ts = rec.get("ts") or rec.get("finished") or rec.get("started")
                if not job or not ts:
                    continue
                newest[job] = max(newest.get(job, ""), ts)
    except OSError as exc:
        raise SystemExit(f"health_probe: cannot read records: {exc}")
    return newest


def parse_ts(value):
    """Parse a timestamp as UTC.

    time.mktime interprets the tuple as LOCAL time, so on any host that is not UTC a
    UTC record parses into the future and the job can never be reported stale. That bug
    is invisible: the probe exits 0 forever. calendar.timegm is the UTC primitive.
    A value with an explicit offset is left to fromisoformat.
    """
    for fmt in ("%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S"):
        try:
            return calendar.timegm(time.strptime(value[:19], fmt))
        except ValueError:
            continue
    try:
        from datetime import datetime
        return datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def main():
    p = argparse.ArgumentParser(description="Silent failure detector for scheduled jobs")
    p.add_argument("--schedule", required=True, help="JSON: {job: {cadence_minutes: int}}")
    p.add_argument("--records", required=True, help="JSONL run records with job and ts")
    p.add_argument("--quiet", action="store_true", help="print nothing when everything is fresh")
    p.add_argument("--json", action="store_true", help="machine readable output")
    args = p.parse_args()

    try:
        schedule = json.load(open(args.schedule, encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"health_probe: cannot read schedule: {exc}", file=sys.stderr)
        return 2

    newest = load_jsonl(args.records)
    now = time.time()
    findings = []

    for job, cfg in schedule.items():
        cadence = cfg.get("cadence_minutes")
        if not cadence:
            findings.append({"job": job, "status": "undeclared", "detail": "no cadence_minutes"})
            continue
        last = newest.get(job)
        if not last:
            findings.append({"job": job, "status": "never_ran", "detail": "no run record"})
            continue
        ts = parse_ts(last)
        if ts is None:
            findings.append({"job": job, "status": "unparsable", "detail": last})
            continue
        age_min = (now - ts) / 60.0
        limit = cadence * TOLERANCE
        if age_min > limit:
            findings.append({
                "job": job,
                "status": "stale",
                "last_run": last,
                "age_minutes": round(age_min, 1),
                "limit_minutes": round(limit, 1),
            })

    bad = [f for f in findings if f["status"] != "fresh"]

    if args.json:
        print(json.dumps({"checked": len(schedule), "problems": bad}, indent=2))
    elif bad:
        print(f"{len(bad)} of {len(schedule)} jobs need attention")
        for f in bad:
            if f["status"] == "stale":
                print(f"  STALE  {f['job']}: last run {f['age_minutes']}m ago, limit {f['limit_minutes']}m")
            elif f["status"] == "never_ran":
                print(f"  NEVER  {f['job']}: no run record at all")
            else:
                print(f"  {f['status'].upper():6} {f['job']}: {f['detail']}")
    elif not args.quiet:
        print(f"all {len(schedule)} jobs fresh")

    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
