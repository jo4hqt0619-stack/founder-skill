#!/usr/bin/env python3
"""The idea screen for founder-ideas. Standard library only, no network.

Reads the idea list the scouts and the screener wrote (founder/ideas/ideas.json),
checks every idea is complete, drops the ones that break a hard limit, and ranks
the rest on one weighted score. The ranking is arithmetic on the screener's
scores; it never scores an idea itself.

    python3 ideas.py check  [--file founder/ideas/ideas.json]
    python3 ideas.py rank   [--file ...] [--budget 40000] [--max-days 30] [--top 3] [--out founder/ideas/shortlist.md]
    python3 ideas.py rank   --json

Each idea:

    {"id": "I07", "name": "...", "one_liner": "...", "customer": "...",
     "money": "how it makes money, with a price",
     "lens": "problems | edge | adjacent | shifts | proven-elsewhere",
     "startup_estimate": 12000,          # dollars before the first sale, an estimate
     "days_to_first_test": 14,           # days to put it in front of real buyers
     "evidence": ["https://..."],        # links behind the problem or the market; may be empty
     "scores": {"pain": 1-5, "pay": 1-5, "reach": 1-5, "fit": 1-5, "edge": 1-5},
     "why": {"pain": "...", "pay": "...", "reach": "...", "fit": "...", "edge": "..."},
     "kill": "the one thing most likely to kill it"}

The five scores (the rubric is in SKILL.md):
    pain   how badly the customer wants this solved
    pay    whether they can and will pay the price
    reach  whether the founder can reach them cheaply
    fit    whether the founder's skills, time and contacts fit
    edge   why this founder could win against what already exists

Hard limits (an idea that breaks one is listed as out, with the reason):
    startup_estimate above --budget
    days_to_first_test above --max-days
    any score of 1 on pain or pay (nobody wants it, or nobody pays)

Exit code: 0, or 1 if check finds a problem.
"""

import argparse
import json
import sys

SCORES = ["pain", "pay", "reach", "fit", "edge"]
WEIGHTS = {"pain": 3, "pay": 3, "reach": 2, "fit": 2, "edge": 2}
LENSES = ["problems", "edge", "adjacent", "shifts", "proven-elsewhere"]
FIELDS = ["id", "name", "one_liner", "customer", "money", "lens", "startup_estimate",
          "days_to_first_test", "scores", "kill"]


class IdeaError(Exception):
    pass


def load(path):
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except FileNotFoundError:
        raise IdeaError("no such file: %s" % path)
    except ValueError as e:
        raise IdeaError("%s is not valid JSON: %s" % (path, e))
    ideas = data["ideas"] if isinstance(data, dict) and "ideas" in data else data
    if not isinstance(ideas, list):
        raise IdeaError("expected a list of ideas, or {\"ideas\": [...]}")
    return ideas


def problems(ideas):
    """Every problem in the list, as text. Empty means it is fine."""
    out, seen = [], set()
    for n, idea in enumerate(ideas):
        tag = idea.get("id") or "#%d" % (n + 1)
        for f in FIELDS:
            if idea.get(f) in (None, "", []):
                out.append("%s: missing %s" % (tag, f))
        if idea.get("id") in seen:
            out.append("%s: duplicate id" % tag)
        seen.add(idea.get("id"))
        if idea.get("lens") and idea["lens"] not in LENSES:
            out.append("%s: lens must be one of %s" % (tag, ", ".join(LENSES)))
        for f in ("startup_estimate", "days_to_first_test"):
            v = idea.get(f)
            if v is not None and (not isinstance(v, (int, float)) or isinstance(v, bool) or v < 0):
                out.append("%s: %s must be a number, 0 or more" % (tag, f))
        sc = idea.get("scores") or {}
        if sc and not isinstance(sc, dict):
            out.append("%s: scores must be an object" % tag)
            continue
        for s in SCORES:
            v = sc.get(s) if isinstance(sc, dict) else None
            if v is None:
                if sc:
                    out.append("%s: missing score %s" % (tag, s))
            elif not isinstance(v, int) or isinstance(v, bool) or not 1 <= v <= 5:
                out.append("%s: score %s must be a whole number 1 to 5" % (tag, s))
    return out


def total(idea):
    """Weighted score out of 100."""
    top = 5 * sum(WEIGHTS.values())
    return round(100.0 * sum(WEIGHTS[s] * idea["scores"][s] for s in SCORES) / top, 1)


def out_reasons(idea, budget=None, max_days=None):
    why = []
    if budget is not None and idea["startup_estimate"] > budget:
        why.append("startup about $%s, budget $%s" % (format(idea["startup_estimate"], ","), format(budget, ",")))
    if max_days is not None and idea["days_to_first_test"] > max_days:
        why.append("%s days to a first test, limit %s" % (idea["days_to_first_test"], max_days))
    for s in ("pain", "pay"):
        if idea["scores"][s] == 1:
            why.append("%s scored 1" % s)
    return why


def rank(ideas, budget=None, max_days=None):
    bad = problems(ideas)
    if bad:
        raise IdeaError("fix the idea list first:\n  " + "\n  ".join(bad))
    kept, dropped = [], []
    for idea in ideas:
        row = dict(idea, total=total(idea), out=out_reasons(idea, budget, max_days))
        (dropped if row["out"] else kept).append(row)
    # higher score first; ties go to the cheaper, faster test
    kept.sort(key=lambda r: (-r["total"], r["days_to_first_test"], r["startup_estimate"], r["id"]))
    dropped.sort(key=lambda r: (-r["total"], r["id"]))
    return kept, dropped


def render(kept, dropped, top=3, budget=None, max_days=None):
    lim = []
    if budget is not None:
        lim.append("budget $%s" % format(budget, ","))
    if max_days is not None:
        lim.append("first test within %s days" % max_days)
    lines = ["# Idea shortlist", "",
             "%d ideas screened, %d inside the limits%s. Scores are the screener's judgement out of 5; "
             "the total is weighted (pain and pay x3, reach, fit and edge x2) out of 100." % (
                 len(kept) + len(dropped), len(kept), (" (" + ", ".join(lim) + ")") if lim else ""), ""]
    lines.append("## The shortlist")
    lines.append("")
    if not kept:
        lines.append("Nothing passed the limits. Widen the search or revisit the limits with the founder.")
    for i, r in enumerate(kept[:top], 1):
        sc = r["scores"]
        lines += [
            "### %d. %s (%s)" % (i, r["name"], r["total"]),
            "",
            r["one_liner"],
            "",
            "- Customer: %s" % r["customer"],
            "- How it makes money: %s" % r["money"],
            "- Startup, estimated: $%s. First real test in about %s days." % (
                format(r["startup_estimate"], ","), r["days_to_first_test"]),
            "- Scores: pain %d, pay %d, reach %d, fit %d, edge %d" % tuple(sc[s] for s in SCORES),
            "- What would kill it: %s" % r["kill"],
            "- Found through: the %s lens" % r["lens"],
        ]
        why = r.get("why") or {}
        for s in SCORES:
            if why.get(s):
                lines.append("  - %s: %s" % (s, why[s]))
        ev = r.get("evidence") or []
        lines.append("- Evidence: " + (" ".join(ev) if ev else "none yet (an assumption to test)"))
        lines.append("")
    lines += ["## Every idea", "", "| rank | id | idea | total | pain | pay | reach | fit | edge | startup | days |",
              "| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for i, r in enumerate(kept, 1):
        sc = r["scores"]
        lines.append("| %d | %s | %s | %s | %s | $%s | %s |" % (
            i, r["id"], r["name"], r["total"], " | ".join(str(sc[s]) for s in SCORES),
            format(r["startup_estimate"], ","), r["days_to_first_test"]))
    if dropped:
        lines += ["", "## Out (broke a limit)", ""]
        for r in dropped:
            lines.append("- %s %s (%s): %s" % (r["id"], r["name"], r["total"], "; ".join(r["out"])))
    lines += ["", "Ideas are hypotheses, not findings. The founder picks one; founder-board tests it next."]
    return "\n".join(lines) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description="founder-ideas screen")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("check", "rank"):
        s = sub.add_parser(name)
        s.add_argument("--file", default="founder/ideas/ideas.json")
        if name == "rank":
            s.add_argument("--budget", type=float)
            s.add_argument("--max-days", type=int)
            s.add_argument("--top", type=int, default=3)
            s.add_argument("--out")
            s.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    try:
        ideas = load(a.file)
        if a.cmd == "check":
            bad = problems(ideas)
            if bad:
                sys.stdout.write("\n".join(bad) + "\n")
                return 1
            sys.stdout.write("%d ideas, all complete\n" % len(ideas))
            return 0
        budget = int(a.budget) if a.budget is not None and a.budget == int(a.budget) else a.budget
        kept, dropped = rank(ideas, budget, a.max_days)
        if a.json:
            sys.stdout.write(json.dumps({"kept": kept, "out": dropped}, indent=2) + "\n")
            return 0
        text = render(kept, dropped, a.top, budget, a.max_days)
        if a.out:
            with open(a.out, "w", encoding="utf-8") as fh:
                fh.write(text)
            sys.stdout.write("%d kept, %d out. Wrote %s\n" % (len(kept), len(dropped), a.out))
        else:
            sys.stdout.write(text)
        return 0
    except IdeaError as e:
        sys.stderr.write(str(e) + "\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
