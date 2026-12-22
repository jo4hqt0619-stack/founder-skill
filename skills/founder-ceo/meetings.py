"""What is happening inside a meeting, read from the files it leaves behind.

Some departments are meetings: several sub-agents work on one question, then one
voice sums up. The board (three members, then the chair), the consumer panel
(many simulated buyers, then the tally) and the ideas department (five scouts,
one screener, a ranking, the founder's pick). Each member writes its own file the
moment it is done, so the files show how far a meeting has got while it runs.

meetings(folder) returns one entry per meeting that has started:

    {"key": "board", "state": "running" | "done", "done": 2, "of": 4,
     "steps": [{"key": "member", "name": "product", "state": "done", "note": "6/10, FUND IF"}, ...]}

A finished meeting also has a "result": the file to open and the one line that
sums it up (the board's vote, how many panel buyers would buy, the top idea or the
founder's pick). Every step that has a file carries its "path".

Step states: "done", "running" (the step under way; members and scouts run side by
side, so all of them at once), "waiting" (not
reached yet), "stale" (written before the meeting's brief changed, so it is from
an earlier round). Reads only names, times and a line or two of each file;
standard library only.
"""

import glob
import json
import os
import re

BOARD = ["product", "offers", "monopoly"]
SCOUTS = ["problems", "edge", "adjacent", "shifts", "proven-elsewhere"]


def _mtime(path):
    try:
        return os.path.getmtime(path)
    except OSError:
        return None


def _json(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def _ideas(data):
    if isinstance(data, dict):
        data = data.get("ideas")
    return data if isinstance(data, list) else []


def _after(path, marker, heading=False, keep=False):
    """The first line starting with `marker` (heading=True), or the first non-empty
    line after the first heading starting with `marker`. Empty if there is none."""
    try:
        with open(path, encoding="utf-8") as fh:
            lines = [ln.strip() for ln in fh.read(20000).splitlines()]
    except OSError:
        return ""
    for i, ln in enumerate(lines):
        if ln.startswith(marker):
            if heading:
                return ln if keep else ln[len(marker):].strip()
            for nxt in lines[i + 1:]:
                if nxt.startswith("#"):
                    return ""
                if nxt:
                    return nxt
    return ""


def _finish(key, steps):
    """The first step not done is under way, with every step of the same kind (members and
    scouts work in parallel). The meeting is done when every step is."""
    if not any(s["state"] == "running" for s in steps):
        first = next((s for s in steps if s["state"] != "done"), None)
        if first is not None:
            for s in steps:
                if s["key"] == first["key"] and s["state"] == "waiting":
                    s["state"] = "running"
    done = sum(1 for s in steps if s["state"] == "done")
    return {"key": key, "state": "done" if done == len(steps) else "running",
            "done": done, "of": len(steps), "steps": steps}


def _step(key, name, path, since, note=""):
    t = _mtime(path)
    if t is None:
        state = "waiting"
    elif since is not None and t < since:
        state = "stale"
    else:
        state = "done"
    return {"key": key, "name": name, "state": state, "note": note if state != "waiting" else "",
            "path": path if t is not None else ""}


def board(folder):
    brief = os.path.join(folder, "board", "brief.md")
    since = _mtime(brief)
    if since is None:
        return None
    steps = [_step("brief", "brief", brief, None)]
    for lens in BOARD:
        path = os.path.join(folder, "board", lens + ".md")
        note = ""
        try:
            with open(path, encoding="utf-8") as fh:
                head = fh.read(400)
            m = re.search(r"Score:\s*([\d.]+\s*/\s*10)\s*\|\s*Vote:\s*([A-Z ]+?)\s*$", head, re.M)
            if m:
                note = "%s, %s" % (m.group(1).replace(" ", ""), m.group(2).strip())
        except OSError:
            pass
        steps.append(_step("member", lens, path, since, note))
    steps.append(_step("chair", "chair", os.path.join(folder, "board.md"), since))
    m = _finish("board", steps)
    if m["state"] == "done":
        m["result"] = {"kind": "board", "path": os.path.join(folder, "board.md"),
                       "text": _after(os.path.join(folder, "board.md"), "## "),
                       "votes": [s["note"] for s in steps if s["key"] == "member"]}
    return m


def panel(folder):
    cfg = os.path.join(folder, "panel", "panel.json")
    since = _mtime(cfg)
    if since is None:
        return None
    n = (_json(cfg) or {}).get("n") or 0
    answers = glob.glob(os.path.join(folder, "panel", "answers", "*.json"))
    fresh = [a for a in answers if (_mtime(a) or 0) >= since]
    buys = sum(1 for a in fresh if (_json(a) or {}).get("buys") is True)
    steps = [_step("cards", "cards", cfg, None, str(n) if n else "")]
    got = len(fresh)
    steps.append({"key": "answers", "name": "answers",
                  "state": "done" if n and got >= n else ("waiting" if not got else "running"),
                  "note": "%d/%d" % (got, n), "count": got, "total": n, "buys": buys,
                  "path": os.path.join(folder, "panel", "answers") if got else ""})
    last = max([_mtime(a) or 0 for a in fresh] + [since])
    steps.append(_step("tally", "tally", os.path.join(folder, "panel", "results.json"), last))
    if steps[1]["state"] == "running" and steps[2]["state"] == "stale":
        steps[2]["state"] = "waiting"  # the tally from an earlier round; this round's is not reached yet
    m = _finish("consumer", steps)
    if m["state"] == "done":
        res = _json(os.path.join(folder, "panel", "results.json")) or {}
        md = os.path.join(folder, "panel", "results.md")
        m["result"] = {"kind": "panel", "path": md if os.path.exists(md) else os.path.join(folder, "panel", "results.json"),
                       "buys": res.get("buys", buys), "of": res.get("answered", got)}
    return m


def ideas(folder):
    base = os.path.join(folder, "ideas")
    brief = os.path.join(base, "brief.md")
    since = _mtime(brief)
    if since is None:
        return None
    steps = [_step("brief", "brief", brief, None)]
    found = {}
    for path in glob.glob(os.path.join(base, "scout-*.json")):
        lens = os.path.basename(path)[6:-5]
        found[lens] = path
    for lens in SCOUTS + sorted(set(found) - set(SCOUTS)):
        path = found.get(lens, os.path.join(base, "scout-%s.json" % lens))
        n = len(_ideas(_json(path)))
        steps.append(_step("scout", lens, path, None, str(n) if n else ""))
    pool = os.path.join(base, "ideas.json")
    items = _ideas(_json(pool))
    scored = sum(1 for i in items if isinstance(i, dict) and i.get("scores"))
    if not items:
        state, note = "waiting", ""
    elif scored < len(items):
        state, note = "running", "%d/%d" % (scored, len(items))
    else:
        state, note = "done", "%d/%d" % (scored, len(items))
    steps.append({"key": "screener", "name": "screener", "state": state, "note": note,
                  "count": scored, "total": len(items), "path": pool if items else ""})
    short = os.path.join(base, "shortlist.md")
    steps.append(_step("rank", "rank", short, _mtime(pool) if state == "done" else None))
    steps.append(_step("pick", "pick", os.path.join(folder, "idea.md"), _mtime(short)))
    m = _finish("ideas", steps)
    if steps[-1]["state"] == "done":  # the founder picked
        m["result"] = {"kind": "pick", "path": os.path.join(folder, "idea.md"),
                       "text": _after(os.path.join(folder, "idea.md"), "# ", heading=True)}
    elif steps[-2]["state"] == "done":  # ranked, waiting for the pick
        top = re.match(r"###\s*1\.\s*(.+)", _after(short, "### 1.", heading=True, keep=True) or "")
        m["result"] = {"kind": "top", "path": short, "text": top.group(1).strip() if top else ""}
    return m


def meetings(folder):
    """Every meeting that has started, the ones under way first."""
    out = [m for m in (ideas(folder), board(folder), panel(folder)) if m]
    return sorted(out, key=lambda m: m["state"] != "running")
