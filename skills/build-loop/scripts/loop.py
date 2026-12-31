#!/usr/bin/env python3
"""Run the checks in .loop/checks.json and enforce the try limit.

  loop.py check   exit 0 all passed, 1 fix and rerun, 2 HOLD (stop, a person decides)
  loop.py reset   start a new round (after an edit went back through PAL, or a person reviewed a hold)
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

MAX_TRIES = 3


def fingerprint(failures):
    text = "\n".join(f"{n}:{re.sub(r'[0-9]+', '#', out)}" for n, out in failures)
    return hashlib.sha256(text.encode()).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["check", "reset"])
    ap.add_argument("--dir", default=".loop")
    a = ap.parse_args(argv)
    d = Path(a.dir)
    state_file = d / "state.json"
    if a.command == "reset":
        state_file.unlink(missing_ok=True)
        print("new round")
        return 0
    state = json.loads(state_file.read_text()) if state_file.exists() else {"tries": 0, "last": "", "held": False}
    if state["held"]:
        print("HOLD: this round is already held. A person reviews it, then `loop.py reset`.")
        return 2
    checks = json.loads((d / "checks.json").read_text()).get("checks", [])
    if not checks:
        print("HOLD: no checks defined, so nothing can be called done.")
        return 2
    failures = []
    for c in checks:
        try:
            p = subprocess.run(c["run"], shell=True, capture_output=True, text=True, timeout=c.get("timeout", 900))
            ok, out = p.returncode == 0, (p.stdout + p.stderr)[-1500:]
        except subprocess.TimeoutExpired:
            ok, out = False, "timed out"
        print(("PASS " if ok else "FAIL ") + c["name"])
        if not ok:
            failures.append((c["name"], out))
    if not failures:
        state_file.unlink(missing_ok=True)
        print("all checks passed")
        return 0
    mark = fingerprint(failures)
    state["tries"] += 1
    repeated = mark == state["last"]
    state["last"] = mark
    state["held"] = repeated or state["tries"] >= MAX_TRIES
    state_file.write_text(json.dumps(state))
    for name, out in failures:
        print(f"\n--- {name} ---\n{out}")
    if state["held"]:
        print(f"\nHOLD after try {state['tries']}: " + ("same failure twice." if repeated else "try limit reached."))
        return 2
    print(f"\nFix from the output above, then run again (try {state['tries']} of {MAX_TRIES}).")
    return 1


if __name__ == "__main__":
    sys.exit(main())
