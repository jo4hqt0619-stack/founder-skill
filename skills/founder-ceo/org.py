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
    python3 org.py --html founder/ceo/status.html [--refresh 30] [--running cfo] [--lang ja]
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

def _page():
    """status_page.py sits next to this file."""
    import importlib.util
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "status_page.py")
    spec = importlib.util.spec_from_file_location("founder_ceo_status_page", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def decisions(folder):
    return _page().decisions(folder)


def render_html(rep, refresh=0, running=(), lang="en"):
    """The status page, drawn as diagrams (see status_page.py)."""
    return _page().render(rep, {"names": NAMES, "idea": IDEA, "shortlist": SHORTLIST},
                          refresh=refresh, running=list(running), lang=lang)


def write_html(path, text):
    """Write the page whole, so a browser reloading it never sees half a file."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.replace(tmp, path)


def watch(folder, path, every, refresh, running=(), lang="en", rounds=None):
    """Rewrite the page every `every` seconds, so a meeting shows while it runs.
    The page reloads itself every `refresh` seconds. Stops on Ctrl-C (or after `rounds`, for tests)."""
    import time
    n = 0
    try:
        while rounds is None or n < rounds:
            write_html(path, render_html(report(folder), refresh, running, lang))
            n += 1
            if rounds is None or n < rounds:
                time.sleep(every)
    except KeyboardInterrupt:
        pass
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description="founder-ceo status board")
    p.add_argument("--dir", default="founder", help="the founder folder (default ./founder)")
    p.add_argument("--json", action="store_true", help="print JSON instead of a table")
    p.add_argument("--html", metavar="PATH", help="also write the status page, e.g. founder/ceo/status.html")
    p.add_argument("--refresh", type=int, default=0, help="with --html: reload the page every N seconds")
    p.add_argument("--running", default="", help="with --html: departments started and not yet gated, e.g. marketing,ops")
    p.add_argument("--lang", default="en", choices=["en", "ja"], help="with --html: the page's language")
    p.add_argument("--watch", type=int, default=0, metavar="N",
                   help="with --html: keep rewriting the page every N seconds until stopped (run it in the background)")
    a = p.parse_args(argv)
    running = [x.strip() for x in a.running.split(",") if x.strip()]
    if a.watch:
        if not a.html:
            p.error("--watch needs --html")
        return watch(a.dir, a.html, a.watch, a.refresh or a.watch, running, a.lang)
    rep = report(a.dir)
    if a.html:
        write_html(a.html, render_html(rep, a.refresh, running, a.lang))
    sys.stdout.write(json.dumps(rep, indent=2) + "\n" if a.json else render(rep))
    return 0


if __name__ == "__main__":
    sys.exit(main())
