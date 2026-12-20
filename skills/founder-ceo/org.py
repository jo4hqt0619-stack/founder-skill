#!/usr/bin/env python3
"""The org chart and status board for founder-ceo. Standard library only, no network.

Reads founder/ and says, for each of the eleven departments, whether its work is
done, needs redoing (something it reads changed after it ran), is ready to start
or is waiting on another department. With no idea yet, it points to founder-ideas,
the new-business department, which runs before the eleven. Then prints the next wave: the departments
that can run now, together.

    python3 org.py                    # reads ./founder
    python3 org.py --dir path/to/founder
    python3 org.py --json             # the same, as JSON, for the CEO to read
    python3 org.py --html founder/ceo/status.html [--refresh 30]
                                      # a status page to open in a browser: org chart,
                                      # waves, the founder's open decisions, the log

States:
    done      its output exists and is newer than everything it depends on
    redo      its output exists, but a department it depends on ran again since
    ready     not done yet, and everything it depends on is done
    stale     its output exists, but a department upstream still has to rerun first
    waiting   not done yet, and something it depends on is not done either

It never runs a department and never writes into founder/. Exit code 0.
"""

import argparse
import html
import json
import os
import sys

# (department, the file that says it is done, departments it runs after, how the CEO runs it)
# "main": the CEO runs it itself with the Skill tool, because it starts its own sub-agents
#         (sub-agents cannot start sub-agents) or because it is the CEO's own close.
# "delegate": the CEO hands it to one sub-agent with a brief.
DEPARTMENTS = [
    ("board", "board.md", [], "main"),
    ("competitors", "competitors.md", [], "delegate"),
    ("consumer", "panel/results.json", ["competitors"], "main"),
    ("pricing", "pricing.md", ["consumer", "competitors"], "delegate"),
    ("offer", "offer.md", ["board", "consumer", "pricing"], "main"),
    ("cfo", "cfo.md", ["pricing", "offer"], "delegate"),
    ("marketing", "marketing.md", ["competitors", "consumer", "pricing", "offer", "cfo"], "delegate"),
    ("ops", "ops.md", ["offer", "cfo"], "delegate"),
    ("brand", "brand.md", ["marketing"], "delegate"),
    ("launch", "launch.md", ["marketing", "brand", "ops"], "delegate"),
    ("plan", "business-plan.md", ["board", "competitors", "consumer", "pricing", "offer", "cfo",
                                   "marketing", "ops", "brand", "launch"], "main"),
]
NAMES = [d[0] for d in DEPARTMENTS]
# A rerun of the key that the value department started and finished after (founder-offer
# re-tests its pitch on the panel) is part of that department's work. It does not send the
# departments between them (pricing) back, or the run would loop: offer -> panel -> pricing
# -> offer. A panel rerun after the offer finished still counts.
ABSORBED = {"consumer": "offer"}
CHARTER = "ceo/charter.md"
IDEA = "idea.md"
SHORTLIST = "ideas/shortlist.md"  # written by founder-ideas


def _mtime(path):
    try:
        return os.path.getmtime(path)
    except OSError:
        return None


def survey(folder):
    """One row per department, in pack order."""
    outputs = dict((d[0], d[1]) for d in DEPARTMENTS)
    absorbed = set()
    for dep, by in ABSORBED.items():
        t_dep, t_by = _mtime(os.path.join(folder, outputs[dep])), _mtime(os.path.join(folder, outputs[by]))
        if t_dep is not None and t_by is not None and t_by >= t_dep:
            absorbed.add(dep)
    rows, fresh, stamp = [], {}, {}
    for name, out, after, how in DEPARTMENTS:
        t = _mtime(os.path.join(folder, out))
        stamp[name] = t
        deps_fresh = all(fresh[a] for a in after)
        newer_dep = [a for a in after if t is not None and stamp[a] is not None and stamp[a] > t
                     and not (a in absorbed and ABSORBED[a] != name)]
        fresh[name] = t is not None and deps_fresh and not newer_dep
        if fresh[name]:
            state = "done"
        elif deps_fresh:
            state = "redo" if t is not None else "ready"
        else:
            state = "stale" if t is not None else "waiting"
        rows.append({
            "department": name,
            "skill": "founder-" + name,
            "output": "founder/" + out,
            "after": after,
            "runs": how,
            "state": state,
            "missing": [a for a in after if not fresh[a]],
            "changed_since": newer_dep,
        })
    return rows


def next_wave(rows, folder=None):
    """What can run now. Before anything: the charter and the idea file."""
    if folder is not None:
        need = [f for f in (CHARTER, IDEA) if not os.path.exists(os.path.join(folder, f))]
        if CHARTER in need:
            return {"step": "charter", "write": ["founder/" + f for f in need], "departments": []}
        if need:  # a charter, but no idea yet: the founder writes one, or founder-ideas finds one
            shortlist = os.path.exists(os.path.join(folder, SHORTLIST))
            return {"step": "pick" if shortlist else "ideas", "write": ["founder/" + IDEA], "departments": []}
    wave = [r["department"] for r in rows if r["state"] in ("ready", "redo")]
    if not wave:
        return {"step": "finished", "write": [], "departments": []}
    return {"step": "run", "write": [], "departments": wave}


def report(folder):
    rows = survey(folder)
    return {"dir": folder, "departments": rows, "next": next_wave(rows, folder),
            "done": sum(r["state"] == "done" for r in rows), "of": len(rows)}


def render(rep):
    lines = ["# Status board", "", "%d of %d departments done (%s)" % (rep["done"], rep["of"], rep["dir"]), "",
             "| department | state | runs | output | why |", "| --- | --- | --- | --- | --- |"]
    for r in rep["departments"]:
        why = ""
        if r["changed_since"]:
            why = "rerun: " + ", ".join(r["changed_since"]) + " changed since"
        elif r["missing"] and r["state"] != "done":
            why = "after " + ", ".join(r["missing"])
        lines.append("| %s | %s | %s | %s | %s |" % (r["department"], r["state"], r["runs"], r["output"], why))
    nxt = rep["next"]
    lines.append("")
    if nxt["step"] == "charter":
        lines.append("Next: the charter. Write " + " and ".join(nxt["write"]) + " first.")
    elif nxt["step"] == "ideas":
        lines.append("Next: no idea yet. Take it from the founder, or run founder-ideas to find one.")
    elif nxt["step"] == "pick":
        lines.append("Next: the founder picks from founder/ideas/shortlist.md; write founder/idea.md for the pick.")
    elif nxt["step"] == "finished":
        lines.append("Next: nothing. Every department is done; write the CEO report.")
    else:
        by = {r["department"]: r["runs"] for r in rep["departments"]}
        lines.append("Next wave: " + ", ".join("%s (%s)" % (d, by[d]) for d in nxt["departments"]))
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- the status page

DIVISIONS = [  # (division, departments), left to right as on the org chart
    ("New business", ["ideas"]),
    ("Strategy", ["board"]),
    ("Research", ["competitors"]),
    ("Customer", ["consumer"]),
    ("Finance", ["pricing", "offer", "cfo"]),
    ("Go to market", ["marketing", "ops", "brand", "launch"]),
    ("Close", ["plan"]),
]
WAVES = [("0", ["ideas"]), ("1", ["board", "competitors"]), ("2", ["consumer"]), ("3", ["pricing"]),
         ("4", ["offer"]), ("5", ["cfo"]), ("6", ["marketing", "ops"]), ("7", ["brand"]),
         ("8", ["launch"]), ("9", ["plan"])]
# state -> (label, icon, css class). Status colours always travel with an icon and a word.
STATES = {
    "done": ("Done", "\u2713", "good"),
    "ready": ("Next", "\u25b6", "next"),
    "redo": ("Redo", "\u21bb", "warning"),
    "stale": ("Stale", "!", "serious"),
    "waiting": ("Waiting", "\u25cb", "idle"),
    "skipped": ("Not needed", "\u2013", "idle"),
    "running": ("Running", "\u2026", "next"),
}
PENDING = "pending founder"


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


def _title(folder):
    try:
        with open(os.path.join(folder, IDEA), encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("# "):
                    return line[2:].strip()
    except OSError:
        pass
    return "New business"


def _ideas_row(folder):
    done = os.path.exists(os.path.join(folder, SHORTLIST))
    has_idea = os.path.exists(os.path.join(folder, IDEA))
    state = "done" if done else ("skipped" if has_idea else "ready")
    return {"department": "ideas", "skill": "founder-ideas", "output": "founder/" + SHORTLIST,
            "runs": "main", "state": state, "missing": [], "changed_since": []}


def render_html(rep, refresh=0, running=()):
    """The status page. `running`: departments the CEO has started and not yet gated."""
    folder = rep["dir"]
    e = html.escape
    rows = {r["department"]: dict(r) for r in rep["departments"]}
    rows["ideas"] = _ideas_row(folder)
    for d in running:
        if d in rows and rows[d]["state"] != "done":
            rows[d]["state"] = "running"
    log = decisions(folder)
    pending = [d for d in log if d["by"].lower().startswith(PENDING)]
    made = [d for d in log if not d["by"].lower().startswith(PENDING)]
    nxt = rep["next"]
    if running:
        next_text = "Running: " + ", ".join(running)
    elif nxt["step"] == "run":
        next_text = "Next wave: " + ", ".join(nxt["departments"])
    elif nxt["step"] == "finished":
        next_text = "Every department is done"
    else:
        next_text = {"charter": "Next: the charter", "ideas": "Next: find the idea (founder-ideas)",
                     "pick": "Next: the founder picks an idea"}[nxt["step"]]

    def chip(state):
        label, icon, cls = STATES[state]
        return '<span class="chip %s"><span aria-hidden="true">%s</span> %s</span>' % (cls, icon, label)

    def link(path):
        # the page lives in founder/ceo/, outputs in founder/
        rel = os.path.relpath(path.replace("founder/", "", 1), "ceo")
        return '<a href="%s">%s</a>' % (e(rel), e(os.path.basename(path)))

    cells = "".join('<span class="seg %s" title="%s: %s"></span>' % (
        STATES[rows[d]["state"]][2], e(d), STATES[rows[d]["state"]][0]) for d in NAMES)
    divs = []
    for name, depts in DIVISIONS:
        cards = []
        for d in depts:
            r = rows[d]
            why = ""
            if r["changed_since"]:
                why = "rerun: " + ", ".join(r["changed_since"]) + " changed"
            elif r["missing"] and r["state"] != "done":
                why = "after " + ", ".join(r["missing"])
            cards.append('<div class="card"><div class="dept">%s</div>%s<div class="meta">%s \u00b7 %s</div>%s</div>' % (
                e(d), chip(r["state"]), link(r["output"]), "CEO runs it" if r["runs"] == "main" else "sub-agent",
                '<div class="why">%s</div>' % e(why) if why else ""))
        divs.append('<section class="div"><h3>%s</h3>%s</section>' % (e(name), "".join(cards)))
    waves = []
    for w, depts in WAVES:
        states = [rows[d]["state"] for d in depts]
        agg = "done" if all(s in ("done", "skipped") for s in states) else (
            "skipped" if all(s == "skipped" for s in states) else next(
                s for s in ("running", "redo", "stale", "ready", "waiting") if s in states))
        if all(s == "skipped" for s in states):
            agg = "skipped"
        waves.append('<li class="wave %s"><span class="wn">Wave %s</span>%s<span class="wd">%s</span></li>' % (
            STATES[agg][2], w, chip(agg), e(" + ".join(depts))))

    def dtable(items, cols):
        if not items:
            return '<p class="empty">None.</p>'
        head = "".join("<th>%s</th>" % c for c in cols)
        body = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % e(d[k.lower()]) for k in cols) for d in items)
        return '<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (head, body)

    refresh_tag = '<meta http-equiv="refresh" content="%d">' % refresh if refresh else ""
    return PAGE % {
        "refresh": refresh_tag, "title": e(_title(folder)), "done": rep["done"], "of": rep["of"],
        "pct": round(100.0 * rep["done"] / rep["of"]), "cells": cells, "next": e(next_text),
        "npending": len(pending), "divisions": "".join(divs), "waves": "".join(waves),
        "pending": dtable(pending, ["Where", "Decision", "Why"]),
        "log": dtable(list(reversed(made)), ["Date", "Where", "Decision", "By", "Why"]),
        "dir": e(folder),
    }


PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">%(refresh)s
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s: status</title>
<style>
:root { color-scheme: light; --bg:#f6f6f6; --surface:#ffffff; --text:#191919; --text2:#666666;
  --line:rgba(11,11,11,0.10); --good:#0aac23; --warning:#fbb315; --serious:#f18a59; --critical:#dc3c3d;
  --next:#257de0; --idle:#c2c2c2; --ink-on:#ffffff; }
@media (prefers-color-scheme: dark) { :root { color-scheme: dark; --bg:#111111; --surface:#191919;
  --text:#efefef; --text2:#9c9c9c; --line:rgba(255,255,255,0.10); --next:#338ced; --idle:#474747; } }
* { box-sizing: border-box; }
body { margin:0; background:var(--bg); color:var(--text); font:14px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif; }
main { max-width:1180px; margin:0 auto; padding:24px 20px 48px; }
h1 { font-size:22px; margin:0 0 2px; } h2 { font-size:15px; margin:28px 0 10px; }
h3 { font-size:12px; text-transform:uppercase; letter-spacing:.04em; color:var(--text2); margin:0 0 8px; }
.sub { color:var(--text2); margin:0 0 16px; }
.panel { background:var(--surface); border:1px solid var(--line); border-radius:10px; padding:16px; }
.top { display:grid; grid-template-columns: 1fr auto auto; gap:24px; align-items:end; }
.hero { font-size:34px; font-weight:650; line-height:1; } .hero small { font-size:14px; color:var(--text2); font-weight:400; }
.kpi .v { font-size:20px; font-weight:600; } .kpi .l { color:var(--text2); font-size:12px; }
.meter { display:flex; gap:2px; margin-top:14px; } .seg { flex:1; height:10px; background:var(--idle); }
.seg:first-child { border-radius:4px 0 0 4px; } .seg:last-child { border-radius:0 4px 4px 0; }
.seg.good { background:var(--good); } .seg.next { background:var(--next); } .seg.warning { background:var(--warning); }
.seg.serious { background:var(--serious); }
.org { display:grid; grid-template-columns: repeat(7, minmax(0,1fr)); gap:10px; }
.div { background:var(--surface); border:1px solid var(--line); border-radius:10px; padding:12px; }
.card { border-top:1px solid var(--line); padding:10px 0 4px; } .card:first-of-type { border-top:0; padding-top:0; }
.dept { font-weight:600; margin-bottom:4px; } .meta { color:var(--text2); font-size:12px; margin-top:4px; }
.why { color:var(--text2); font-size:12px; font-style:italic; }
a { color:inherit; text-decoration:underline; text-decoration-color:var(--line); text-underline-offset:2px; }
td:first-child { white-space:nowrap; }
.chip { white-space:nowrap; display:inline-flex; gap:4px; align-items:center; font-size:12px; font-weight:600; padding:1px 8px;
  border-radius:999px; color:var(--ink-on); background:var(--idle); }
.chip.good { background:var(--good); } .chip.next { background:var(--next); }
.chip.warning { background:var(--warning); color:#0b0b0b; } .chip.serious { background:var(--serious); }
.chip.idle { background:transparent; color:var(--text2); border:1px solid var(--line); }
.waves { list-style:none; margin:0; padding:0; display:grid; grid-template-columns: repeat(10, minmax(0,1fr)); gap:6px; }
.wave { background:var(--surface); border:1px solid var(--line); border-radius:8px; padding:8px; display:flex; flex-direction:column; gap:6px; }
.wave.good { border-top:3px solid var(--good); } .wave.next { border-top:3px solid var(--next); }
.wave.warning { border-top:3px solid var(--warning); } .wave.serious { border-top:3px solid var(--serious); }
.wn { font-size:12px; color:var(--text2); } .wd { font-size:12px; }
table { width:100%%; border-collapse:collapse; background:var(--surface); border:1px solid var(--line); border-radius:10px; overflow:hidden; }
th, td { text-align:left; vertical-align:top; padding:8px 10px; border-bottom:1px solid var(--line); font-size:13px; }
th { font-size:12px; color:var(--text2); font-weight:600; } tr:last-child td { border-bottom:0; }
.pending table { border-left:4px solid var(--warning); }
.empty { color:var(--text2); }
footer { color:var(--text2); font-size:12px; margin-top:28px; }
@media (max-width: 900px) { .org { grid-template-columns: repeat(2, minmax(0,1fr)); }
  .waves { grid-template-columns: repeat(5, minmax(0,1fr)); } .top { grid-template-columns:1fr; } }
</style></head>
<body><main>
<h1>%(title)s</h1>
<p class="sub">The company's status board, written by founder-ceo from <code>%(dir)s</code>.</p>
<div class="panel">
  <div class="top">
    <div><div class="hero">%(done)d <small>of %(of)d departments done (%(pct)d%%)</small></div></div>
    <div class="kpi"><div class="v">%(next)s</div><div class="l">what the CEO is on</div></div>
    <div class="kpi"><div class="v">%(npending)d</div><div class="l">decisions waiting for the founder</div></div>
  </div>
  <div class="meter" role="img" aria-label="%(done)d of %(of)d departments done">%(cells)s</div>
</div>
<h2>The org chart</h2>
<div class="org">%(divisions)s</div>
<h2>The waves</h2>
<ol class="waves">%(waves)s</ol>
<h2>Waiting for the founder</h2>
<div class="pending">%(pending)s</div>
<h2>Decisions made (newest first)</h2>
%(log)s
<footer>Done: the output is newer than everything it reads. Redo: something it reads changed since it ran.
Stale: it ran, but a department upstream has to rerun first. The panel is simulated buyers and the numbers are projections.</footer>
</main></body></html>
"""


def main(argv=None):
    p = argparse.ArgumentParser(description="founder-ceo status board")
    p.add_argument("--dir", default="founder", help="the founder folder (default ./founder)")
    p.add_argument("--json", action="store_true", help="print JSON instead of a table")
    p.add_argument("--html", metavar="PATH", help="also write the status page, e.g. founder/ceo/status.html")
    p.add_argument("--refresh", type=int, default=0, help="with --html: reload the page every N seconds")
    p.add_argument("--running", default="", help="with --html: departments started and not yet gated, e.g. marketing,ops")
    a = p.parse_args(argv)
    rep = report(a.dir)
    if a.html:
        os.makedirs(os.path.dirname(os.path.abspath(a.html)), exist_ok=True)
        with open(a.html, "w", encoding="utf-8") as fh:
            fh.write(render_html(rep, a.refresh, [x.strip() for x in a.running.split(",") if x.strip()]))
    sys.stdout.write(json.dumps(rep, indent=2) + "\n" if a.json else render(rep))
    return 0


if __name__ == "__main__":
    sys.exit(main())
