#!/usr/bin/env python3
"""Lint ratchet: findings per rule are held in lint-baseline.json.

    lint.py [--baseline]

Fails when a count grows or a rule appears that the baseline does not hold.
Debt can be paid, never taken on. --baseline records the current counts.
"""
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASELINE = ROOT / "lint-baseline.json"


def run(*cmd: str) -> str:
    done = subprocess.run(cmd, capture_output=True, text=True, check=False, cwd=ROOT)
    return done.stdout


def tracked(*patterns: str) -> list[str]:
    return run("git", "ls-files", *patterns).split()


def collect() -> Counter[str]:
    out = run("rubocop", "--format", "json", *tracked("*.rb", "Formula/*.rb"))
    found = json.loads(out or "{}").get("files", [])
    return Counter(f"rubocop:{o['cop_name']}" for f in found for o in f["offenses"])


def main() -> int:
    now = collect()
    if "--baseline" in sys.argv:
        BASELINE.write_text(json.dumps(dict(sorted(now.items())), indent=1) + "\n")
        print(f"baseline written: {sum(now.values())} findings in {len(now)} rules")
        return 0
    held = json.loads(BASELINE.read_text()) if BASELINE.exists() else {}
    grew = {rule: (held.get(rule, 0), n) for rule, n in now.items() if n > held.get(rule, 0)}
    for rule, (was, n) in sorted(grew.items()):
        print(f"  grew    {rule}: {n}, was {was}")
    paid = {rule: n for rule, n in held.items() if now.get(rule, 0) < n}
    for rule in sorted(paid):
        print(f"  paid    {rule}: {now.get(rule, 0)}, was {paid[rule]}")
    if grew:
        print("LINT RED: debt grew")
        return 1
    print(f"LINT GREEN: {sum(now.values())} findings, nothing grew" + (" - re-run with --baseline to lock the gain in" if paid else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
