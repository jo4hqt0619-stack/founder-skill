"""The status page for founder-ceo, drawn as diagrams. Standard library only, no network.

org.py calls render(); nothing here reads a department's work, only file names,
file times (through org.py's report), founder/ceo/decisions.md, and, through
meetings.py, a line or two of a meeting's files (a member's score and vote, whether
a panel answer buys, how many ideas a scout wrote).

The page, top to bottom:
    1. progress: how many departments are done, a segmented meter, what the CEO is on
       then meetings (meetings.py): the board, the panel and the ideas department step
       by step, while they run, with members and scouts that work side by side stacked
    2. the org chart, as a tree: founder -> CEO -> divisions -> departments
    3. the flow: waves 0 to 9 left to right, parallel departments stacked, arrows
       between waves, a badge on any department with decisions waiting for the founder
    4. the founder's open decisions, as cards
    5. the decisions log, as a timeline, newest first

Every status colour travels with an icon and a word, so colour never carries
meaning alone. Light and dark mode. English or Japanese (lang="ja").
"""

import html
import os


def _meetings():
    """meetings.py sits next to this file."""
    import importlib.util
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "meetings.py")
    spec = importlib.util.spec_from_file_location("founder_ceo_meetings", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

DIVISIONS = [
    ("new", ["ideas"]), ("strategy", ["board"]), ("research", ["competitors"]), ("customer", ["consumer"]),
    ("finance", ["pricing", "offer", "cfo"]), ("gtm", ["marketing", "ops", "brand", "launch"]), ("close", ["plan"]),
]
WAVES = [("0", ["ideas"]), ("1", ["board", "competitors"]), ("2", ["consumer"]), ("3", ["pricing"]),
         ("4", ["offer"]), ("5", ["cfo"]), ("6", ["marketing", "ops"]), ("7", ["brand"]),
         ("8", ["launch"]), ("9", ["plan"])]
ICON = {"done": "\u2713", "running": "\u2026", "ready": "\u25b6", "redo": "\u21bb", "stale": "!",
        "waiting": "\u25cb", "skipped": "\u2013"}
CLS = {"done": "good", "running": "next", "ready": "next", "redo": "warning", "stale": "serious",
       "waiting": "idle", "skipped": "idle"}
PENDING = "pending founder"

TEXT = {
    "en": {
        "lang": "en", "status": "status", "sub": "The company's status board, written by founder-ceo from",
        "done_of": "of %d departments done", "on": "what the CEO is on", "npending": "decisions waiting for the founder",
        "running": "Running: ", "next_wave": "Next wave: ", "finished": "Every department is done",
        "charter": "Next: the charter", "ideas_step": "Next: find the idea (founder-ideas)",
        "pick": "Next: the founder picks an idea",
        "h_org": "The org chart", "h_flow": "The flow of work", "h_pending": "Waiting for the founder",
        "h_log": "Decisions made (newest first)",
        "founder": "Founder", "founder_sub": "owns every business decision",
        "ceo": "CEO", "ceo_sub": "order of work, gates, decisions log",
        "wave": "Wave %s", "parallel": "in parallel", "main": "CEO runs it", "delegate": "sub-agent",
        "badge": "%d for the founder", "none": "None.", "by": "by",
        "after": "after ", "rerun": "rerun: %s changed",
        "legend": "Legend", "foot": ("Done: the output is newer than everything it reads. Redo: something it reads "
                                    "changed since it ran. Upstream first: it ran, but a department upstream has to "
                                    "rerun first. The panel is simulated buyers and the numbers are projections."),
        "states": {"done": "Done", "running": "Running", "ready": "Next", "redo": "Redo", "stale": "Upstream first",
                   "waiting": "Waiting", "skipped": "Not needed"},
        "div": {"new": "New business", "strategy": "Strategy", "research": "Research", "customer": "Customer",
                "finance": "Finance", "gtm": "Go to market", "close": "Close"},
        "dept": {"ideas": "ideas", "board": "board", "competitors": "competitors", "consumer": "consumer panel",
                 "pricing": "pricing", "offer": "offer", "cfo": "CFO", "marketing": "marketing", "ops": "ops",
                 "brand": "brand", "launch": "launch", "plan": "plan"},
        "where": {"gate": "gate: %s", "charter": "charter", "process": "process"},
        "who": {"ceo": "CEO", "founder": "founder", "pending": "pending founder"},
        "h_meet": "Meetings", "meet_sub": "Each member writes its own file the moment it is done, so this shows a meeting while it runs.",
        "meet": {"ideas": "Ideas meeting", "board": "Board meeting", "consumer": "Consumer panel"},
        "mstate": {"done": "Done", "running": "In progress", "waiting": "Not yet", "stale": "Earlier round"},
        "group": {"brief": "Brief", "member": "Members", "chair": "Chair sums up", "cards": "Persona cards",
                  "answers": "Answers", "tally": "Tally", "scout": "Scouts", "screener": "Screener",
                  "rank": "Ranking", "pick": "Founder picks"},
        "member": {"product": "product lens", "offers": "offers lens", "monopoly": "monopoly lens"},
        "lens": {}, "n_ideas": "%s ideas", "n_cards": "%s buyers", "n_scored": "%s scored", "buys": "%d would buy",
        "steps_done": "%d of %d steps", "result": "Result", "open": "open the result",
        "r_panel": "%d of %d would buy (%d%%)", "r_top": "Top idea: %s (waiting for the founder's pick)",
        "r_pick": "Picked: %s",
    },
    "ja": {
        "lang": "ja", "status": "進捗", "sub": "会社の進捗ボード。founder-ceo が次のフォルダから作成:",
        "done_of": "/ %d 部署 完了", "on": "CEO がいま進めていること", "npending": "創業者の判断待ち",
        "running": "実行中: ", "next_wave": "次の段階: ", "finished": "全部署が完了",
        "charter": "次: 指示書（チャーター）を書く", "ideas_step": "次: アイデアを探す（新事業部）",
        "pick": "次: 創業者がアイデアを選ぶ",
        "h_org": "組織図", "h_flow": "仕事の流れ", "h_pending": "創業者の判断待ち", "h_log": "決定の記録（新しい順）",
        "founder": "創業者", "founder_sub": "事業に関する決定はすべて創業者",
        "ceo": "CEO", "ceo_sub": "進め方・関門・決定の記録",
        "wave": "段階 %s", "parallel": "並列", "main": "CEO が実行", "delegate": "サブエージェント",
        "badge": "判断待ち %d 件", "none": "なし。", "by": "決定者",
        "after": "待ち: ", "rerun": "再実行: %s が更新された",
        "legend": "凡例", "foot": ("完了: 成果物が、読み込む資料のどれよりも新しい。やり直し: 実行後に読み込む資料が"
                                 "更新された。上流待ち: 実行済みだが、先に上流の部署の再実行が必要。消費者パネルは"
                                 "シミュレーションの買い手で、数字は予測です。"),
        "states": {"done": "完了", "running": "実行中", "ready": "次", "redo": "やり直し", "stale": "上流待ち",
                   "waiting": "待機", "skipped": "不要"},
        "div": {"new": "新事業", "strategy": "戦略", "research": "調査", "customer": "顧客", "finance": "財務",
                "gtm": "市場投入", "close": "まとめ"},
        "dept": {"ideas": "新事業部", "board": "取締役会", "competitors": "競合調査", "consumer": "消費者パネル",
                 "pricing": "価格", "offer": "オファー", "cfo": "CFO（財務）", "marketing": "マーケティング",
                 "ops": "運営", "brand": "ブランド", "launch": "ローンチ", "plan": "事業計画"},
        "where": {"gate": "関門: %s", "charter": "指示書", "process": "進め方"},
        "who": {"ceo": "CEO", "founder": "創業者", "pending": "創業者の判断待ち"},
        "h_meet": "会議の様子", "meet_sub": "参加者は終わった時点で自分のファイルを書くので、会議の途中経過がここに出ます。",
        "meet": {"ideas": "新事業会議", "board": "取締役会", "consumer": "消費者パネル"},
        "mstate": {"done": "完了", "running": "進行中", "waiting": "まだ", "stale": "前の回のもの"},
        "group": {"brief": "前提資料", "member": "役員", "chair": "議長のまとめ", "cards": "ペルソナ配布",
                  "answers": "回答", "tally": "集計", "scout": "スカウト", "screener": "審査",
                  "rank": "順位付け", "pick": "創業者が選ぶ"},
        "member": {"product": "プロダクト担当", "offers": "オファー担当", "monopoly": "独占担当"},
        "lens": {"problems": "不満の声", "edge": "自分の強み", "adjacent": "隣接事業", "shifts": "変化",
                 "proven-elsewhere": "他地域の成功例"},
        "n_ideas": "%s案", "n_cards": "%s人", "n_scored": "%s 採点済み", "buys": "買う %d人",
        "steps_done": "%d / %d 手順", "result": "結果", "open": "結果を開く",
        "r_panel": "%d人中%d人が買う（%d%%）", "r_top": "1位: %s（創業者の選択待ち）", "r_pick": "選ばれた案: %s",
    },
}


def decisions(folder):
    """Parse founder/ceo/decisions.md: '- date | where | decision | by: X | why: Y'."""
    rows = []
    try:
        with open(os.path.join(folder, "ceo", "decisions.md"), encoding="utf-8") as fh:
            lines = fh.read().splitlines()
    except OSError:
        return rows
    for line in lines:
        if not line.startswith("- ") or "|" not in line:
            continue
        parts = [x.strip() for x in line[2:].split("|")]
        row = {"date": "", "where": "", "decision": "", "by": "", "why": ""}
        free = []
        for x in parts:
            low = x.lower()
            if low.startswith("by:"):
                row["by"] = x[3:].strip()
            elif low.startswith("why:"):
                row["why"] = x[4:].strip()
            else:
                free.append(x)
        row["date"], row["where"] = (free + ["", ""])[:2]
        row["decision"] = " | ".join(free[2:])
        rows.append(row)
    return rows


def is_pending(d):
    return d["by"].lower().startswith(PENDING)


def gate_of(d):
    """'gate: cfo' -> 'cfo'; anything else -> None."""
    w = d["where"].strip().lower()
    if w.startswith("gate:"):
        return w[5:].strip() or None
    return None


def _title(folder, idea):
    try:
        with open(os.path.join(folder, idea), encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("# "):
                    return line[2:].strip()
    except OSError:
        pass
    return "New business"


def render(rep, ctx, refresh=0, running=(), lang="en"):
    """ctx: names (department order), idea (path in founder/), shortlist (path in founder/)."""
    t = TEXT["ja" if lang == "ja" else "en"]
    e = html.escape
    folder = rep["dir"]
    rows = {r["department"]: dict(r) for r in rep["departments"]}
    done_ideas = os.path.exists(os.path.join(folder, ctx["shortlist"]))
    has_idea = os.path.exists(os.path.join(folder, ctx["idea"]))
    rows["ideas"] = {"department": "ideas", "output": "founder/" + ctx["shortlist"], "runs": "main",
                     "state": "done" if done_ideas else ("skipped" if has_idea else "ready"),
                     "missing": [], "changed_since": []}
    meets = _meetings().meetings(folder)
    live = [m["key"] for m in meets if m["state"] == "running" and rows.get(m["key"], {}).get("state") != "done"]
    running = list(running) + [d for d in live if d not in running]
    for d in running:
        if d in rows and rows[d]["state"] != "done":
            rows[d]["state"] = "running"
    log = decisions(folder)
    pending = [d for d in log if is_pending(d)]
    made = [d for d in log if not is_pending(d)]
    badges = {}
    for d in pending:
        g = gate_of(d)
        if g in rows:
            badges[g] = badges.get(g, 0) + 1

    def dname(d):
        return t["dept"].get(d, d)

    def chip(state):
        return '<span class="chip %s"><span aria-hidden="true">%s</span> %s</span>' % (
            CLS[state], ICON[state], e(t["states"][state]))

    def where(d):
        g = gate_of(d)
        if g:
            return t["where"]["gate"] % dname(g)
        return t["where"].get(d["where"].strip().lower(), d["where"])

    def who(d):
        b = d["by"].strip().lower()
        if b.startswith(PENDING):
            return t["who"]["pending"]
        return t["who"].get(b, d["by"])

    def link(path, label=None):
        rel = os.path.relpath(path.replace("founder/", "", 1), "ceo")
        return '<a href="%s">%s</a>' % (e(rel), e(label or os.path.basename(path)))

    nxt = rep["next"]
    if running:
        now = t["running"] + "\u3001".join(dname(d) for d in running) if lang == "ja" else \
            t["running"] + ", ".join(dname(d) for d in running)
    elif nxt["step"] == "run":
        sep = "\u3001" if lang == "ja" else ", "
        now = t["next_wave"] + sep.join(dname(d) for d in nxt["departments"])
    elif nxt["step"] == "finished":
        now = t["finished"]
    else:
        now = t[{"charter": "charter", "ideas": "ideas_step", "pick": "pick"}[nxt["step"]]]

    # 1. progress
    segs = "".join('<span class="seg %s" title="%s: %s"></span>' % (
        CLS[rows[d]["state"]], e(dname(d)), e(t["states"][rows[d]["state"]])) for d in ctx["names"])

    # 2. org chart (a tree)
    branches = []
    for key, depts in DIVISIONS:
        nodes = []
        for d in depts:
            r = rows[d]
            why = ""
            if r["changed_since"]:
                why = t["rerun"] % ", ".join(dname(x) for x in r["changed_since"])
            elif r["missing"] and r["state"] not in ("done", "running"):
                why = t["after"] + ", ".join(dname(x) for x in r["missing"])
            badge = '<span class="badge">\u26a0 %s</span>' % e(t["badge"] % badges[d]) if d in badges else ""
            nodes.append('<div class="leaf s-%s"><div class="lname">%s</div>%s%s<div class="lmeta">%s \u00b7 %s</div>%s</div>' % (
                CLS[r["state"]], e(dname(d)), chip(r["state"]), badge, link(r["output"]),
                e(t["main"] if r["runs"] == "main" else t["delegate"]),
                '<div class="lwhy">%s</div>' % e(why) if why else ""))
        branches.append('<li class="branch"><div class="division">%s</div><div class="leaves">%s</div></li>' % (
            e(t["div"][key]), "".join(nodes)))
    tree = ('<div class="tree"><div class="top-node founder"><b>%s</b><small>%s</small></div><div class="vline"></div>'
            '<div class="top-node ceo"><b>%s</b><small>%s</small></div><div class="vline"></div>'
            '<ul class="branches">%s</ul></div>') % (e(t["founder"]), e(t["founder_sub"]), e(t["ceo"]),
                                                       e(t["ceo_sub"]), "".join(branches))

    # 3. the flow (SVG)
    colw, nodew, nodeh, gap, top = 124, 112, 50, 14, 30
    rowsmax = max(len(ds) for _, ds in WAVES)
    height = top + rowsmax * (nodeh + gap) + 34
    width = colw * len(WAVES)
    mid = top + (rowsmax * (nodeh + gap) - gap) / 2.0
    parts = []
    for i, (w, depts) in enumerate(WAVES):
        x = i * colw + (colw - nodew) / 2.0
        parts.append('<text class="wl" x="%.1f" y="16" text-anchor="middle">%s</text>' % (
            i * colw + colw / 2.0, e(t["wave"] % w)))
        y0 = mid - (len(depts) * (nodeh + gap) - gap) / 2.0
        for j, d in enumerate(depts):
            y = y0 + j * (nodeh + gap)
            st = rows[d]["state"]
            tip = "%s: %s" % (dname(d), t["states"][st])
            parts.append('<g class="fn s-%s"><title>%s</title><rect x="%.1f" y="%.1f" width="%d" height="%d" rx="8"/>'
                         '<rect class="bar" x="%.1f" y="%.1f" width="4" height="%d" rx="2"/>'
                         '<text class="fname" x="%.1f" y="%.1f">%s</text>'
                         '<text class="fstate" x="%.1f" y="%.1f">%s %s</text></g>' % (
                             CLS[st], e(tip), x, y, nodew, nodeh, x + 3, y + 8, nodeh - 16,
                             x + 14, y + 21, e(dname(d)), x + 14, y + 39, ICON[st], e(t["states"][st])))
            if d in badges:
                parts.append('<g class="fbadge"><circle cx="%.1f" cy="%.1f" r="9"/><text x="%.1f" y="%.1f" '
                             'text-anchor="middle">%d</text><title>%s</title></g>' % (
                                 x + nodew - 2, y + 2, x + nodew - 2, y + 6, badges[d], e(t["badge"] % badges[d])))
        if len(depts) > 1:
            parts.append('<text class="par" x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (
                i * colw + colw / 2.0, height - 8, e(t["parallel"])))
        if i < len(WAVES) - 1:
            ax = (i + 1) * colw - (colw - nodew) / 2.0 + 1
            parts.append('<path class="arrow" d="M%.1f %.1f L%.1f %.1f" marker-end="url(#ah)"/>' % (
                ax, mid, ax + (colw - nodew) - 4, mid))
    flow = ('<div class="flowwrap"><svg class="flow" viewBox="0 0 %d %d" role="img" '
            'aria-label="%s"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" '
            'markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ahead"/></marker></defs>%s</svg></div>') % (
        width, height, e(t["h_flow"]), "".join(parts))

    # legend
    legend = '<div class="legend"><span class="lt">%s</span>%s<span class="badge">\u26a0 %s</span></div>' % (
        e(t["legend"]), "".join(chip(s) for s in ("done", "running", "ready", "redo", "stale", "waiting")),
        e(t["npending"]))

    # meetings: each a row of steps, parallel members stacked in one column
    MCLS = {"done": "good", "running": "next", "waiting": "idle", "stale": "serious"}
    MICON = {"done": "\u2713", "running": "\u2026", "waiting": "\u25cb", "stale": "\u21bb"}

    def mchip(state):
        return '<span class="chip %s"><span aria-hidden="true">%s</span> %s</span>' % (
            MCLS[state], MICON[state], e(t["mstate"][state]))

    def sname(st):
        if st["key"] == "member":
            return t["member"].get(st["name"], st["name"])
        if st["key"] == "scout":
            base = st["name"].rstrip("0123456789")
            num = st["name"][len(base):]
            lab = t["lens"].get(base, base) if t["lens"] else base
            return lab + (" " + num if num else "")
        return t["group"][st["key"]]

    def snote(st):
        n = st.get("note") or ""
        if not n:
            return ""
        if st["key"] == "scout":
            return t["n_ideas"] % n
        if st["key"] == "cards":
            return t["n_cards"] % n
        if st["key"] == "screener":
            return t["n_scored"] % n
        if st["key"] == "answers" and st.get("count"):
            return "%s \u00b7 %s" % (n, t["buys"] % st["buys"])
        return n

    def fref(path):  # the page lives in founder/ceo/
        return os.path.relpath(path, os.path.join(folder, "ceo")).replace(os.sep, "/")

    mcards = []
    for m in meets:
        cols, cur = [], None
        for st in m["steps"]:
            if cur is None or cur[0] != st["key"]:
                cur = (st["key"], [])
                cols.append(cur)
            cur[1].append(st)
        html_cols = []
        for key, sts in cols:
            boxes = []
            for st in sts:
                extra = ""
                if st.get("total"):
                    pct = round(100.0 * st["count"] / st["total"])
                    extra = '<div class="mbar" role="img" aria-label="%d/%d"><span style="width:%d%%"></span></div>' % (
                        st["count"], st["total"], pct)
                label = sname(st) if (len(sts) > 1 or key in ("member", "scout")) else ""
                inner = ('<span class="mico" aria-hidden="true">%s</span><span class="mtext">%s<small>%s %s</small></span>%s' % (
                    MICON[st["state"]], e(label) or e(t["mstate"][st["state"]]),
                    e(t["mstate"][st["state"]]) if label else "", e(snote(st)), extra))
                if st.get("path"):
                    boxes.append('<a class="mstep s-%s" href="%s">%s</a>' % (MCLS[st["state"]], e(fref(st["path"])), inner))
                else:
                    boxes.append('<div class="mstep s-%s">%s</div>' % (MCLS[st["state"]], inner))
            head = t["group"][key] + (" (%d)" % len(sts) if len(sts) > 1 else "")
            html_cols.append('<div class="mcol"><div class="mhead">%s</div>%s</div>' % (e(head), "".join(boxes)))
        res = m.get("result")
        result = ""
        if res:
            if res["kind"] == "panel":
                pct = round(100.0 * res["buys"] / res["of"]) if res["of"] else 0
                text = t["r_panel"] % ((res["of"], res["buys"], pct) if lang == "ja" else (res["buys"], res["of"], pct))
            elif res["kind"] == "top":
                text = t["r_top"] % res["text"] if res["text"] else ""
            elif res["kind"] == "pick":
                text = t["r_pick"] % res["text"] if res["text"] else ""
            else:
                text = res.get("text", "")
            result = ('<div class="mresult"><span class="mrl">%s</span><span class="mrt">%s</span>'
                      '<a class="mopen" href="%s">%s \u2192</a></div>') % (
                          e(t["result"]), e(text), e(fref(res["path"])), e(t["open"]))
        mcards.append('<div class="mcard m-%s"><div class="mtitle"><b>%s</b>%s<span class="mcount">%s</span></div>'
                      '%s<div class="mtrack">%s</div></div>' % (
                          MCLS[m["state"]], e(t["meet"][m["key"]]), mchip(m["state"]),
                          e(t["steps_done"] % (m["done"], m["of"])), result,
                          '<div class="marrow" aria-hidden="true">\u2192</div>'.join(html_cols)))
    meet = ('<h2>%s</h2><p class="sub">%s</p>%s' % (e(t["h_meet"]), e(t["meet_sub"]), "".join(mcards))) if mcards else ""

    # 4. open decisions, as cards
    if pending:
        cards = "".join('<div class="dcard"><div class="dwhere">\u26a0 %s</div><div class="dtext">%s</div>'
                        '<div class="dwhy">%s</div></div>' % (e(where(d)), e(d["decision"]), e(d["why"]))
                        for d in pending)
        pend = '<div class="dcards">%s</div>' % cards
    else:
        pend = '<p class="empty">%s</p>' % e(t["none"])

    # 5. the log, as a timeline
    if made:
        items = "".join('<li><span class="dot"></span><div class="tl-head"><span class="tl-date">%s</span>'
                        '<span class="tl-where">%s</span><span class="tl-by">%s %s</span></div>'
                        '<div class="tl-text">%s</div><div class="tl-why">%s</div></li>' % (
                            e(d["date"]), e(where(d)), e(t["by"]), e(who(d)), e(d["decision"]), e(d["why"]))
                        for d in reversed(made))
        timeline = '<ol class="timeline">%s</ol>' % items
    else:
        timeline = '<p class="empty">%s</p>' % e(t["none"])

    return PAGE % {
        "lang": t["lang"], "refresh": '<meta http-equiv="refresh" content="%d">' % refresh if refresh else "",
        "title": e(_title(folder, ctx["idea"])), "status": e(t["status"]), "sub": e(t["sub"]), "dir": e(folder),
        "done": rep["done"], "of": e(t["done_of"] % rep["of"]), "pct": round(100.0 * rep["done"] / rep["of"]),
        "segs": segs, "now": e(now), "on": e(t["on"]), "np": len(pending), "npl": e(t["npending"]),
        "h_org": e(t["h_org"]), "tree": tree, "h_flow": e(t["h_flow"]), "flow": flow, "legend": legend,
        "h_pending": e(t["h_pending"]), "pend": pend, "h_log": e(t["h_log"]), "timeline": timeline,
        "foot": e(t["foot"]), "meet": meet,
    }


PAGE = """<!DOCTYPE html>
<html lang="%(lang)s"><head><meta charset="utf-8">%(refresh)s
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s: %(status)s</title>
<style>
:root { color-scheme: light; --bg:#f6f6f6; --surface:#ffffff; --text:#191919; --text2:#666666; --line:rgba(11,11,11,0.12);
  --conn:#c2c2c2; --good:#0aac23; --warning:#fbb315; --serious:#f18a59; --critical:#dc3c3d; --next:#257de0; --idle:#c2c2c2; }
@media (prefers-color-scheme: dark) { :root { color-scheme: dark; --bg:#111111; --surface:#191919; --text:#efefef;
  --text2:#9c9c9c; --line:rgba(255,255,255,0.12); --conn:#474747; --next:#338ced; --idle:#474747; } }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--text);
  font:14px/1.5 system-ui,-apple-system,"Segoe UI","Hiragino Sans","Noto Sans JP",sans-serif; }
main { max-width:1220px; margin:0 auto; padding:24px 20px 48px; }
h1 { font-size:22px; margin:0 0 2px; } h2 { font-size:16px; margin:32px 0 12px; }
.sub { color:var(--text2); margin:0 0 16px; font-size:13px; }
.panel { background:var(--surface); border:1px solid var(--line); border-radius:12px; padding:18px; }
.topgrid { display:grid; grid-template-columns:1fr auto auto; gap:28px; align-items:end; }
.hero { font-size:40px; font-weight:650; line-height:1; } .hero small { font-size:15px; color:var(--text2); font-weight:400; margin-left:6px; }
.kpi .v { font-size:19px; font-weight:600; } .kpi .l { color:var(--text2); font-size:12px; }
.meter { display:flex; gap:2px; margin-top:16px; } .seg { flex:1; height:12px; background:var(--idle); }
.seg:first-child { border-radius:4px 0 0 4px; } .seg:last-child { border-radius:0 4px 4px 0; }
.seg.good { background:var(--good); } .seg.next { background:var(--next); } .seg.warning { background:var(--warning); } .seg.serious { background:var(--serious); }
a { color:inherit; text-decoration:underline; text-decoration-color:var(--line); text-underline-offset:2px; }
.chip { white-space:nowrap; display:inline-flex; gap:4px; align-items:center; font-size:12px; font-weight:600; padding:1px 8px;
  border-radius:999px; color:#fff; background:var(--idle); }
.chip.good { background:var(--good); } .chip.next { background:var(--next); } .chip.warning { background:var(--warning); color:#0b0b0b; }
.chip.serious { background:var(--serious); } .chip.idle { background:transparent; color:var(--text2); border:1px solid var(--line); }
.badge { display:inline-block; white-space:nowrap; font-size:11px; font-weight:600; padding:1px 7px; border-radius:999px;
  background:var(--warning); color:#0b0b0b; margin-left:4px; }
/* the org chart tree */
.treewrap { overflow-x:auto; }
.tree { min-width:1040px; display:flex; flex-direction:column; align-items:center; }
.top-node { background:var(--surface); border:2px solid var(--text); border-radius:10px; padding:8px 22px; text-align:center; }
.top-node b { display:block; font-size:15px; } .top-node small { color:var(--text2); font-size:12px; }
.top-node.ceo { border-color:var(--next); }
.vline { width:2px; height:18px; background:var(--conn); }
.branches { list-style:none; margin:0; padding:0; display:flex; width:100%%; }
.branch { flex:1; position:relative; padding:18px 5px 0; display:flex; flex-direction:column; align-items:stretch; }
.branch::before { content:""; position:absolute; top:0; left:0; right:0; border-top:2px solid var(--conn); }
.branch:first-child::before { left:50%%; } .branch:last-child::before { right:50%%; }
.branch::after { content:""; position:absolute; top:0; left:50%%; height:18px; border-left:2px solid var(--conn); }
.division { text-align:center; font-weight:700; font-size:13px; background:var(--surface); border:1px solid var(--line);
  border-radius:8px; padding:6px 4px; }
.leaves { position:relative; margin-top:10px; padding-left:12px; border-left:2px solid var(--conn); margin-left:14px; display:flex; flex-direction:column; gap:10px; }
.leaf { position:relative; background:var(--surface); border:1px solid var(--line); border-left:4px solid var(--idle); border-radius:8px; padding:8px; }
.leaf::before { content:""; position:absolute; left:-14px; top:18px; width:12px; border-top:2px solid var(--conn); }
.leaf.s-good { border-left-color:var(--good); } .leaf.s-next { border-left-color:var(--next); }
.leaf.s-warning { border-left-color:var(--warning); } .leaf.s-serious { border-left-color:var(--serious); }
.lname { font-weight:600; margin-bottom:4px; } .lmeta { color:var(--text2); font-size:11px; margin-top:5px; }
.lwhy { color:var(--text2); font-size:11px; font-style:italic; }
/* the flow */
.flowwrap { overflow-x:auto; background:var(--surface); border:1px solid var(--line); border-radius:12px; padding:14px; }
.flow { display:block; width:100%%; height:auto; min-width:900px; }
.flow .wl { font-size:12px; fill:var(--text2); }
.flow .fn rect { fill:var(--surface); stroke:var(--line); stroke-width:1.5; }
.flow .fn .bar { stroke:none; fill:var(--idle); }
.flow .s-good .bar { fill:var(--good); } .flow .s-next .bar { fill:var(--next); }
.flow .s-warning .bar { fill:var(--warning); } .flow .s-serious .bar { fill:var(--serious); }
.flow .s-next rect:first-of-type { stroke:var(--next); stroke-width:2; }
.flow .fname { font-size:12.5px; font-weight:600; fill:var(--text); }
.flow .fstate { font-size:11px; fill:var(--text2); }
.flow .arrow { stroke:var(--conn); stroke-width:2; fill:none; } .flow .ahead { fill:var(--conn); }
.flow .par { font-size:11px; fill:var(--text2); }
.flow .fbadge circle { fill:var(--warning); } .flow .fbadge text { font-size:11px; font-weight:700; fill:#0b0b0b; }
.legend { display:flex; flex-wrap:wrap; gap:8px; align-items:center; margin-top:10px; font-size:12px; color:var(--text2); }
.legend .lt { margin-right:4px; }
/* open decisions */
.dcards { display:grid; grid-template-columns:repeat(auto-fill, minmax(320px, 1fr)); gap:10px; }
.dcard { background:var(--surface); border:1px solid var(--line); border-top:4px solid var(--warning); border-radius:10px; padding:12px; }
.dwhere { font-size:12px; font-weight:700; margin-bottom:4px; } .dtext { font-size:13px; } .dwhy { color:var(--text2); font-size:12px; margin-top:6px; }
/* the log */
.timeline { list-style:none; margin:0; padding:0 0 0 18px; border-left:2px solid var(--conn); }
.timeline li { position:relative; padding:0 0 14px 12px; }
.timeline .dot { position:absolute; left:-25px; top:5px; width:12px; height:12px; border-radius:50%%; background:var(--surface); border:2px solid var(--good); }
.tl-head { display:flex; gap:10px; flex-wrap:wrap; font-size:12px; color:var(--text2); }
.tl-where { font-weight:700; color:var(--text); } .tl-text { font-size:13px; } .tl-why { font-size:12px; color:var(--text2); }
.empty { color:var(--text2); }
/* meetings */
.mcard { background:var(--surface); border:1px solid var(--line); border-left:4px solid var(--idle); border-radius:12px;
  padding:14px; margin-bottom:12px; }
.mcard.m-next { border-left-color:var(--next); } .mcard.m-good { border-left-color:var(--good); }
.mtitle { display:flex; gap:10px; align-items:center; margin-bottom:12px; } .mtitle b { font-size:15px; }
.mcount { color:var(--text2); font-size:12px; margin-left:auto; }
.mtrack { display:flex; align-items:center; gap:6px; overflow-x:auto; padding-bottom:4px; }
.mcol { display:flex; flex-direction:column; gap:6px; min-width:150px; }
.mhead { font-size:11px; color:var(--text2); font-weight:700; }
.marrow { color:var(--conn); font-size:20px; padding:0 2px; }
.mstep { display:flex; flex-wrap:wrap; align-items:center; gap:8px; border:1px solid var(--line); border-radius:8px; padding:6px 8px; }
.mstep .mico { width:22px; height:22px; border-radius:50%%; display:inline-flex; align-items:center; justify-content:center;
  font-size:12px; font-weight:700; color:#fff; background:var(--idle); flex:none; }
.mstep.s-good .mico { background:var(--good); } .mstep.s-next .mico { background:var(--next); }
.mstep.s-serious .mico { background:var(--serious); } .mstep.s-idle .mico { background:transparent; color:var(--text2); border:1px solid var(--line); }
.mstep.s-next { border-color:var(--next); border-width:2px; }
.mstep.s-next .mico { animation:pulse 1.6s ease-in-out infinite; }
@keyframes pulse { 50%% { opacity:.45; } }
@media (prefers-reduced-motion: reduce) { .mstep.s-next .mico { animation:none; } }
.mtext { font-size:12.5px; font-weight:600; } .mtext small { display:block; font-weight:400; color:var(--text2); font-size:11px; }
a.mstep { color:inherit; text-decoration:none; } a.mstep:hover { border-color:var(--text2); }
.mresult { display:flex; flex-wrap:wrap; gap:10px; align-items:baseline; background:var(--bg); border-radius:8px;
  padding:8px 12px; margin:0 0 12px; }
.mrl { font-size:11px; font-weight:700; color:var(--text2); } .mrt { font-size:14px; font-weight:600; flex:1; min-width:240px; }
.mopen { font-size:12px; font-weight:600; white-space:nowrap; }
.mbar { flex-basis:100%%; height:6px; background:var(--idle); border-radius:3px; overflow:hidden; }
.mbar span { display:block; height:100%%; background:var(--next); }
.mstep.s-good .mbar span { background:var(--good); }
footer { color:var(--text2); font-size:12px; margin-top:28px; }
@media (max-width:860px) { .topgrid { grid-template-columns:1fr; } }
</style></head>
<body><main>
<h1>%(title)s</h1>
<p class="sub">%(sub)s <code>%(dir)s</code></p>
<div class="panel">
  <div class="topgrid">
    <div class="hero">%(done)d<small>%(of)s (%(pct)d%%)</small></div>
    <div class="kpi"><div class="v">%(now)s</div><div class="l">%(on)s</div></div>
    <div class="kpi"><div class="v">\u26a0 %(np)d</div><div class="l">%(npl)s</div></div>
  </div>
  <div class="meter" role="img" aria-label="%(done)d %(of)s">%(segs)s</div>
</div>
%(meet)s
<h2>%(h_org)s</h2>
<div class="treewrap">%(tree)s</div>
<h2>%(h_flow)s</h2>
%(flow)s
%(legend)s
<h2>%(h_pending)s</h2>
%(pend)s
<h2>%(h_log)s</h2>
%(timeline)s
<footer>%(foot)s</footer>
</main></body></html>
"""
