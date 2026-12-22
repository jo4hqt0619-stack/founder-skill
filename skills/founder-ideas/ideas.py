#!/usr/bin/env python3
"""The idea screen for founder-ideas. Standard library only, no network.

Reads the idea list the scouts and the screener wrote (founder/ideas/ideas.json),
checks every idea is complete, drops the ones that break a hard limit, and ranks
the rest on one weighted score. The ranking is arithmetic on the screener's
scores; it never scores an idea itself.

    python3 ideas.py check  [--file founder/ideas/ideas.json]
    python3 ideas.py rank   [--file ...] [--budget 40000] [--max-days 30] [--top 3] [--out founder/ideas/shortlist.md]
    python3 ideas.py rank   --json
    python3 ideas.py rank   --budget 500000 --currency \u5186 --lang ja   # in Japanese, amounts as 500,000\u5186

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
        if "time_for_money" in idea and not isinstance(idea["time_for_money"], bool):
            out.append("%s: time_for_money must be true or false" % tag)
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


def money(n, cur="$"):
    """$40,000 or ¥500,000; a trailing currency word (円) goes after the number."""
    n = format(n, ",")
    return n + cur if cur and not cur.isascii() and cur not in "\u00a5\u20ac\u00a3" else cur + n


T = {
    "en": {
        "over": "startup about %s, budget %s", "slow": "%s days to a first test, limit %s", "one": "%s scored 1",
        "budget": "budget %s", "days": "first test within %s days",
        "hourly": "paid for the founder's time", "hourly_unknown": "not marked as income that outgrows the founder's time",
        "nohourly": "no time-for-money",
        "title": "# Idea shortlist",
        "intro": ("%d ideas screened, %d inside the limits%s. Scores are the screener's judgement out of 5; "
                  "the total is weighted (pain and pay x3, reach, fit and edge x2) out of 100."),
        "h_short": "## The shortlist", "none": "Nothing passed the limits. Widen the search or revisit the limits with the founder.",
        "customer": "- Customer: %s", "money": "- How it makes money: %s",
        "startup": "- Startup, estimated: %s. First real test in about %s days.",
        "scores": "- Scores: pain %d, pay %d, reach %d, fit %d, edge %d", "kill": "- What would kill it: %s",
        "lens": "- Found through: the %s lens", "evidence": "- Evidence: ", "noev": "none yet (an assumption to test)",
        "h_all": "## Every idea",
        "cols": "| rank | id | idea | total | pain | pay | reach | fit | edge | startup | days |",
        "h_out": "## Out (broke a limit)",
        "end": "Ideas are hypotheses, not findings. The founder picks one; founder-board tests it next.",
        "score": {s: s for s in SCORES}, "sep": "; ", "lab": " (", "rab": ")",
    },
    "ja": {
        "over": "初期費用 約%s（予算 %s）", "slow": "最初のテストまで%s日（上限 %s日）", "one": "%sが1点",
        "budget": "予算 %s", "days": "最初のテストは%s日以内",
        "hourly": "時間を対価にする稼ぎ方", "hourly_unknown": "時間に比例しない稼ぎ方か未記入",
        "nohourly": "時間を対価にしない",
        "title": "# アイデア候補リスト",
        "intro": ("%d案を審査し、条件内に残ったのは%d案%s。点数は審査担当による5点満点の判断。"
                  "合計は重み付き（切実さと支払い意欲×3、届けやすさ・適性・優位性×2）の100点満点。"),
        "h_short": "## 候補", "none": "条件を満たす案がありません。探す範囲を広げるか、条件を創業者と見直してください。",
        "customer": "- 誰が買うか: %s", "money": "- 稼ぎ方: %s",
        "startup": "- 初期費用（見積もり）: %s。最初の実地テストまで約%s日。",
        "scores": "- 点数: 切実さ %d、支払い意欲 %d、届けやすさ %d、適性 %d、優位性 %d",
        "kill": "- 一番の失敗要因: %s", "lens": "- 見つけた視点: %s", "evidence": "- 根拠: ",
        "noev": "まだなし（検証すべき仮説）",
        "h_all": "## 全アイデア",
        "cols": "| 順位 | id | アイデア | 合計 | 切実さ | 支払い | 届け | 適性 | 優位性 | 初期費用 | 日数 |",
        "h_out": "## 除外（条件を外れた案）",
        "end": "アイデアは仮説であって事実ではありません。創業者が1つ選び、次に取締役会（founder-board）が検証します。",
        "score": {"pain": "切実さ", "pay": "支払い意欲", "reach": "届けやすさ", "fit": "適性", "edge": "優位性"},
        "sep": "、", "lab": "（", "rab": "）",
    },
}
LENS_JA = {"problems": "不満の声", "edge": "自分の強み", "adjacent": "隣接事業", "shifts": "変化",
           "proven-elsewhere": "他地域の成功例"}


def out_reasons(idea, budget=None, max_days=None, cur="$", lang="en", no_hourly=False):
    t = T["ja" if lang == "ja" else "en"]
    why = []
    if budget is not None and idea["startup_estimate"] > budget:
        why.append(t["over"] % (money(idea["startup_estimate"], cur), money(budget, cur)))
    if max_days is not None and idea["days_to_first_test"] > max_days:
        why.append(t["slow"] % (idea["days_to_first_test"], max_days))
    if no_hourly and idea.get("time_for_money") is not False:
        why.append(t["hourly"] if idea.get("time_for_money") else t["hourly_unknown"])
    for s in ("pain", "pay"):
        if idea["scores"][s] == 1:
            why.append(t["one"] % t["score"][s])
    return why


def rank(ideas, budget=None, max_days=None, cur="$", lang="en", no_hourly=False):
    bad = problems(ideas)
    if bad:
        raise IdeaError("fix the idea list first:\n  " + "\n  ".join(bad))
    kept, dropped = [], []
    for idea in ideas:
        row = dict(idea, total=total(idea), out=out_reasons(idea, budget, max_days, cur, lang, no_hourly))
        (dropped if row["out"] else kept).append(row)
    # higher score first; ties go to the cheaper, faster test
    kept.sort(key=lambda r: (-r["total"], r["days_to_first_test"], r["startup_estimate"], r["id"]))
    dropped.sort(key=lambda r: (-r["total"], r["id"]))
    return kept, dropped


def render(kept, dropped, top=3, budget=None, max_days=None, cur="$", lang="en", no_hourly=False):
    ja = lang == "ja"
    t = T["ja" if ja else "en"]
    lim = []
    if budget is not None:
        lim.append(t["budget"] % money(budget, cur))
    if max_days is not None:
        lim.append(t["days"] % max_days)
    if no_hourly:
        lim.append(t["nohourly"])
    limits = (t["lab"] + t["sep"].join(lim) + t["rab"]) if lim else ""
    lines = [t["title"], "", t["intro"] % (len(kept) + len(dropped), len(kept), limits), "", t["h_short"], ""]
    if not kept:
        lines.append(t["none"])
    for i, r in enumerate(kept[:top], 1):
        sc = r["scores"]
        lines += [
            "### %d. %s (%s)" % (i, r["name"], r["total"]),
            "",
            r["one_liner"],
            "",
            t["customer"] % r["customer"],
            t["money"] % r["money"],
            t["startup"] % (money(r["startup_estimate"], cur), r["days_to_first_test"]),
            t["scores"] % tuple(sc[s] for s in SCORES),
            t["kill"] % r["kill"],
            t["lens"] % (LENS_JA.get(r["lens"], r["lens"]) if ja else r["lens"]),
        ]
        why = r.get("why") or {}
        for s in SCORES:
            if why.get(s):
                lines.append("  - %s: %s" % (t["score"][s], why[s]))
        ev = r.get("evidence") or []
        lines.append(t["evidence"] + (" ".join(ev) if ev else t["noev"]))
        lines.append("")
    lines += [t["h_all"], "", t["cols"], "| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for i, r in enumerate(kept, 1):
        sc = r["scores"]
        lines.append("| %d | %s | %s | %s | %s | %s | %s |" % (
            i, r["id"], r["name"], r["total"], " | ".join(str(sc[s]) for s in SCORES),
            money(r["startup_estimate"], cur), r["days_to_first_test"]))
    if dropped:
        lines += ["", t["h_out"], ""]
        for r in dropped:
            lines.append("- %s %s (%s): %s" % (r["id"], r["name"], r["total"], t["sep"].join(r["out"])))
    lines += ["", t["end"]]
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
            s.add_argument("--no-time-for-money", action="store_true",
                           help="drop ideas not marked time_for_money: false")
            s.add_argument("--top", type=int, default=3)
            s.add_argument("--out")
            s.add_argument("--json", action="store_true")
            s.add_argument("--lang", default="en", choices=["en", "ja"])
            s.add_argument("--currency", default="$", help="$ (default), \u00a5, \u20ac, \u00a3 or a word such as \u5186")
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
        kept, dropped = rank(ideas, budget, a.max_days, a.currency, a.lang, a.no_time_for_money)
        if a.json:
            sys.stdout.write(json.dumps({"kept": kept, "out": dropped}, indent=2) + "\n")
            return 0
        text = render(kept, dropped, a.top, budget, a.max_days, a.currency, a.lang, a.no_time_for_money)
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
