#!/usr/bin/env python3
"""Checks that can fail, for outreach drafts. Rules only, no AI, so they cost nothing.

  check_drafts.py drafts.jsonl [--suppressed dnc.txt] [--sent sent.txt] [--sent-today N] [--cap 250]

One JSON object per line:
  to            recipient address
  subject, body the draft
  verified      "valid" when an email verifier passed the address
  signal_url    link to the fact the draft is built on
  signal_date   YYYY-MM-DD of that fact
  facts         short quotes the draft relies on
  source_text   the text of the source page, which must contain every fact
Exit 0 = every draft passes. Exit 1 = some failed (printed with the reason); rewrite only
those, at most twice, then hold them. Passing never means "send": approval still applies.
"""
import argparse
import json
import re
import sys
from datetime import date

MAX_WORDS, MAX_SIGNAL_AGE_DAYS = 130, 180
PLACEHOLDER = re.compile(r"\{\{|\}\}|\[(first ?name|name|company|title|x)\]|\bTODO\b|<[A-Za-z_ ]+>|\bnan\b|\bundefined\b", re.I)
OPT_OUT = re.compile(r"unsubscribe|opt[ -]?out|reply \"?(no|stop)\b|say \"?no\b|won't (write|email|follow up)|not (relevant|a fit)", re.I)
EMAIL = re.compile(r"^[^@\s,;]+@[^@\s,;]+\.[a-z]{2,}$", re.I)


def norm(s):
    return " ".join(str(s or "").lower().replace("\u2019", "'").split())


def problems(d, seen, blocked, today):
    out = []
    to = norm(d.get("to"))
    if not EMAIL.match(to):
        out.append("bad address")
    if to in blocked:
        out.append("suppressed or already sent")
    if to in seen:
        out.append("same address twice in this batch")
    if norm(d.get("verified")) != "valid":
        out.append("address not verified")
    if not str(d.get("signal_url", "")).startswith("http"):
        out.append("no source link")
    try:
        age = (today - date.fromisoformat(str(d.get("signal_date"))[:10])).days
        if not 0 <= age <= MAX_SIGNAL_AGE_DAYS:
            out.append(f"source dated {age} days ago")
    except ValueError:
        out.append("source has no date")
    facts, source = d.get("facts") or [], norm(d.get("source_text"))
    if not facts:
        out.append("no facts listed")
    out += [f"fact not found in source: {f}" for f in facts if norm(f) not in source]
    subject, body = str(d.get("subject", "")), str(d.get("body", ""))
    if not subject.strip() or not body.strip():
        out.append("empty subject or body")
    if PLACEHOLDER.search(subject + " " + body):
        out.append("unfilled placeholder")
    if len(body.split()) > MAX_WORDS:
        out.append(f"body is {len(body.split())} words (max {MAX_WORDS})")
    if not OPT_OUT.search(body):
        out.append("no easy way to say no")
    return out


def read_list(path):
    if not path:
        return set()
    with open(path, encoding="utf-8") as fh:  # a missing list must stop the run
        return {norm(line.split(",")[0]) for line in fh if line.strip()}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("drafts")
    ap.add_argument("--suppressed")
    ap.add_argument("--sent")
    ap.add_argument("--sent-today", type=int, default=0)
    ap.add_argument("--cap", type=int, default=250)
    a = ap.parse_args(argv)
    with open(a.drafts, encoding="utf-8") as fh:
        drafts = [json.loads(line) for line in fh if line.strip()]
    blocked, seen, bad = read_list(a.suppressed) | read_list(a.sent), set(), 0
    for i, d in enumerate(drafts, 1):
        found = problems(d, seen, blocked, date.today())
        seen.add(norm(d.get("to")))
        if found:
            bad += 1
            print(f"FAIL {i} {d.get('to')}: " + "; ".join(found))
    over = a.sent_today + len(drafts) - a.cap
    if over > 0:
        print(f"FAIL batch: {over} over the daily cap of {a.cap}")
    print(f"{len(drafts) - bad}/{len(drafts)} drafts passed")
    return 1 if bad or over > 0 or not drafts else 0


if __name__ == "__main__":
    sys.exit(main())
