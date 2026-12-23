#!/usr/bin/env python3
"""Make a one-page plan for a first talk.

  first_talk.py new   --out talk.json [--name Sam] [--org "Sam's Bakery"]
                      [--start 2027-01-05T10:00] [--minutes 25] [--join https://...]
  first_talk.py check talk.json
  first_talk.py build talk.json --out talk.html

"new" copies the base question set. Edit that copy for the person, then build it.
"build" checks the plan first and writes nothing when the check fails.

This script reads the files named above and the two files in ../assets. It writes
only the file named in --out. It does not use the network.
"""
import argparse
import html
import json
import re
import secrets
import sys
from datetime import datetime
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FIELDS = {"name", "org", "minutes"}


def share_minutes(steps, total):
    """Change each step's minutes so they add up to total, one minute at least."""
    old = sum(s["min"] for s in steps)
    raw = [s["min"] * total / old for s in steps]
    new = [max(1, int(r)) for r in raw]
    by_need = sorted(range(len(steps)), key=lambda i: raw[i] - int(raw[i]), reverse=True)
    while sum(new) < total:
        for i in by_need:
            if sum(new) < total:
                new[i] += 1
    while sum(new) > total:
        new[new.index(max(new))] -= 1
    for step, minutes in zip(steps, new):
        step["min"] = minutes


def check(plan):
    """Return (problems that stop the build, things to look at)."""
    bad, look = [], []
    for key in ("title", "minutes", "lead", "steps", "ifs", "after"):
        if not plan.get(key):
            bad.append(f'"{key}" is missing')
    if bad:
        return bad, look
    steps = plan["steps"]
    if not 2 <= len(steps) <= 7:
        bad.append(f"the plan has {len(steps)} steps: use 2 to 7")
    total = sum(s.get("min", 0) for s in steps)
    if total != plan["minutes"]:
        bad.append(f"the steps add up to {total} minutes, and the talk is {plan['minutes']}")
    must = 0
    for step in steps:
        label = step.get("name") or "a step with no name"
        if not step.get("name") or not step.get("goal"):
            bad.append(f"{label}: needs a name and a goal")
        if not step.get("questions"):
            bad.append(f"{label}: has no questions")
        for q in step.get("questions", []):
            for key in ("ask", "why", "listen"):
                if not str(q.get(key, "")).strip():
                    bad.append(f'{label}: a question has no "{key}"')
            must += bool(q.get("must"))
            if str(q.get("ask", "")).count("?") > 1:
                look.append(f'{label}: "{q["ask"]}" asks two things. Move the second one to "then".')
    if not must:
        bad.append("no question is marked must")
    elif must > max(3, plan["minutes"] // 2):
        look.append(f"{must} must-ask questions is a lot for {plan['minutes']} minutes")
    text = json.dumps(plan, ensure_ascii=False)
    for field in sorted(set(re.findall(r"\{(\w+)\}", text)) - FIELDS):
        bad.append(f"{{{field}}} is not a field: use {{name}}, {{org}} or {{minutes}}")
    if not re.fullmatch(r"[A-Za-z0-9-]{6,40}", str(plan.get("id", ""))):
        bad.append('"id" is missing: start the plan with "new", which gives each talk its own id')
    if plan.get("join") and not re.match(r"https://[^\s\"'<>]+$", plan["join"]):
        bad.append("join must be a web address that starts with https://")
    if plan.get("start"):
        try:
            datetime.fromisoformat(plan["start"])
        except ValueError:
            bad.append("start must look like 2027-01-05T10:00")
    return bad, look


def report(plan):
    bad, look = check(plan)
    for line in look:
        print("LOOK AT:", line)
    for line in bad:
        print("FIX:", line)
    print("CHECK:", "not ready" if bad else "OK")
    return not bad


def new(args):
    out = Path(args.out)
    if out.exists():
        sys.exit(f"FIX: {out} is already there. Pick another name.")
    plan = json.loads((ASSETS / "base_talk.json").read_text(encoding="utf-8"))
    plan["id"] = secrets.token_hex(6)  # keeps this talk's saved notes apart from every other talk's
    for key in ("name", "org", "start", "join"):
        if getattr(args, key):
            plan[key] = getattr(args, key)
    if args.name or args.org:
        plan["title"] = "First talk with " + " at ".join(x for x in (args.name, args.org) if x)
    if args.minutes and args.minutes != plan["minutes"]:
        if not 10 <= args.minutes <= 120:
            sys.exit("FIX: --minutes must be between 10 and 120")
        share_minutes(plan["steps"], args.minutes)
        plan["minutes"] = args.minutes
    out.write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote", out)


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"FIX: there is no file named {path}")
    except json.JSONDecodeError as e:
        sys.exit(f"FIX: {path} is not valid JSON. Line {e.lineno}: {e.msg}")


def build(args):
    plan = load(args.plan)
    if not report(plan):
        sys.exit(1)
    data = json.dumps(plan, ensure_ascii=False).replace("<", "\\u003c")
    parts = {"TITLE": html.escape(plan["title"]), "PLAN": data}
    page = (ASSETS / "page.html").read_text(encoding="utf-8")
    page = re.sub(r"@@(TITLE|PLAN)@@", lambda m: parts[m.group(1)], page)
    Path(args.out).write_text(page, encoding="utf-8")
    print("wrote", args.out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("new", help="copy the base question set")
    p.add_argument("--out", required=True)
    for key in ("--name", "--org", "--start", "--join"):
        p.add_argument(key)
    p.add_argument("--minutes", type=int)
    p = sub.add_parser("check", help="check a plan")
    p.add_argument("plan")
    p = sub.add_parser("build", help="check a plan and write the page")
    p.add_argument("plan")
    p.add_argument("--out", required=True)
    args = ap.parse_args()
    if args.cmd == "new":
        new(args)
    elif args.cmd == "build":
        build(args)
    else:
        sys.exit(0 if report(load(args.plan)) else 1)


if __name__ == "__main__":
    main()
