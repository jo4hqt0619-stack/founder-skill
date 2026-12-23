#!/usr/bin/env python3
"""TikTok video metrics for founder-tiktok. Standard library only.

Reads one row per video (a TikTok Studio export, or a sheet you typed) and says
what worked, measured against the account's own medians, never against numbers
from the internet.

    python3 tiktok_metrics.py videos.csv
    python3 tiktok_metrics.py videos.csv --out founder/tiktok/metrics/report.md
    python3 tiktok_metrics.py videos.csv --json

Columns (header names are matched loosely, case and punctuation ignored):

    views            required
    title or id      a name for the video
    posted           date posted, YYYY-MM-DD (time after it is ignored)
    likes, comments, shares, saves
    avg_watch_s      average watch time, seconds or m:ss
    length_s         video length, seconds or m:ss
    completion       share who watched the full video, 0 to 100 or 0 to 1
    new_followers    followers gained from the video
    format           your own tag: tutorial, behind the scenes, reply...
    qualified_views  Creator Rewards qualified views
    earnings         rewards earned by the video, any currency

With --creator (or --followers / --views-30d) it also reports progress to the
Creator Rewards thresholds and which videos are long enough to earn:

    python3 tiktok_metrics.py videos.csv --creator --followers 4200 --views-30d 61000

Numbers may be written 1,234 or 12.5K or 1.2M or 45%. A blank cell is missing,
not zero. A row without views (or with 0 views) is dropped and counted. Metrics
whose columns are absent are skipped and named in the report.

The diagnosis for weak videos is a rule of thumb, not a law: low watch share
points at the opening, held attention with few shares points at the payoff, many
shares with few follows points at a missing reason to follow.
"""

import argparse
import csv
import datetime
import json
import re
import sys

ALIASES = {
    "title": ("title", "video title", "name", "caption", "description"),
    "id": ("id", "video id", "video_id", "video link", "link", "url"),
    "posted": ("posted", "date", "date posted", "post date", "post time", "posted at",
               "publish time", "published", "create time"),
    "views": ("views", "video views", "plays", "total views", "total play"),
    "likes": ("likes", "total likes"),
    "comments": ("comments", "total comments"),
    "shares": ("shares", "total shares"),
    "saves": ("saves", "favorites", "favourites", "bookmarks", "add to favorites"),
    "avg_watch_s": ("avg watch s", "avg watch time", "average watch time", "avg watch time s",
                    "average watch time s", "avg time watched", "average time watched"),
    "length_s": ("length s", "length", "duration", "video duration", "video length", "duration s"),
    "completion": ("completion", "completion rate", "watched full video", "full video watch rate",
                   "finish rate", "watched full video rate"),
    "new_followers": ("new followers", "followers gained", "followers", "new follower"),
    "format": ("format", "tag", "series", "pillar", "type"),
    "qualified_views": ("qualified views", "qualified for you views", "qualified fyf views",
                        "eligible views", "qualified video views"),
    "earnings": ("earnings", "rewards", "estimated rewards", "estimated earnings", "revenue",
                 "creator rewards"),
}

NUMERIC = ("views", "likes", "comments", "shares", "saves", "avg_watch_s", "length_s",
           "completion", "new_followers", "qualified_views", "earnings")

LONG_S = 60  # Creator Rewards pays only on videos longer than one minute


class MetricsError(Exception):
    pass


def _norm(h):
    return " ".join(re.sub(r"[^a-z0-9]+", " ", str(h).lower()).split())


def _header_map(headers):
    lookup = {}
    for key, names in ALIASES.items():
        for n in names:
            lookup.setdefault(_norm(n), key)
    out = {}
    for h in headers:
        key = lookup.get(_norm(h))
        if key and key not in out.values():
            out[h] = key
    return out


def number(v):
    """Parse 1,234 / 12.5K / 1.2M / 45% / 0:15 / 15s. Blank or junk is None."""
    if v is None:
        return None
    s = str(v).strip().lower().replace(",", "").replace(" ", "")
    for sym in ("$", "\u00a5", "\uffe5", "\u20ac", "\u00a3", "\u5186", "jpy", "usd"):
        s = s.replace(sym, "")
    if not s or s in ("-", "n/a", "na", "none"):
        return None
    if ":" in s:
        parts = s.split(":")
        try:
            total = 0.0
            for p in parts:
                total = total * 60 + float(p)
            return total
        except ValueError:
            return None
    pct = s.endswith("%")
    s = s.rstrip("%")
    if s.endswith("s") and not s.endswith("ss"):
        s = s[:-1]
    mult = 1.0
    if s[-1:] in ("k", "m", "b"):
        mult = {"k": 1e3, "m": 1e6, "b": 1e9}[s[-1]]
        s = s[:-1]
    try:
        x = float(s) * mult
    except ValueError:
        return None
    if x < 0:
        return None
    return x / 100.0 if pct else x


def _date(v):
    if not v:
        return None
    m = re.search(r"(\d{4})-(\d{1,2})-(\d{1,2})", str(v))
    if not m:
        return None
    try:
        return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return None


def read(path):
    """Return (videos, dropped, columns_found)."""
    try:
        fh = open(path, newline="", encoding="utf-8-sig")
    except OSError as e:
        raise MetricsError("cannot open %s: %s" % (path, e))
    with fh:
        reader = csv.DictReader(fh)
        if not reader.fieldnames:
            raise MetricsError("%s has no header row" % path)
        hmap = _header_map(reader.fieldnames)
        if "views" not in hmap.values():
            raise MetricsError("no views column found (headers: %s)" % ", ".join(reader.fieldnames))
        videos, dropped = [], 0
        for i, row in enumerate(reader, 1):
            v = {}
            for h, key in hmap.items():
                v[key] = row.get(h)
            for key in NUMERIC:
                if key in v:
                    v[key] = number(v[key])
            if not v.get("views"):
                dropped += 1
                continue
            c = v.get("completion")
            if c is not None and c > 1:
                v["completion"] = c / 100.0
            v["posted"] = _date(v.get("posted"))
            v["name"] = (v.get("title") or v.get("id") or "video %d" % i).strip()
            v["format"] = (v.get("format") or "").strip() or None
            videos.append(v)
    return videos, dropped, sorted(set(hmap.values()))


def median(xs):
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return None
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2.0


def _rate(v, key):
    x = v.get(key)
    return None if x is None else x / v["views"]


def enrich(v):
    parts = [v.get(k) for k in ("likes", "comments", "shares", "saves")]
    present = [p for p in parts if p is not None]
    v["engagement"] = sum(present) / v["views"] if present else None
    v["share_rate"] = _rate(v, "shares")
    v["save_rate"] = _rate(v, "saves")
    v["comment_rate"] = _rate(v, "comments")
    w, L = v.get("avg_watch_s"), v.get("length_s")
    v["watch_share"] = w / L if (w is not None and L) else None
    f = v.get("new_followers")
    v["follows_per_1k"] = f / v["views"] * 1000 if f is not None else None
    e, q = v.get("earnings"), v.get("qualified_views")
    v["rpm"] = e / q * 1000 if (e is not None and q) else None
    v["earn_per_1k_views"] = e / v["views"] * 1000 if e is not None else None
    v["long"] = None if L is None else L > LONG_S
    return v


METRICS = ("views", "engagement", "share_rate", "save_rate", "comment_rate", "watch_share",
           "completion", "follows_per_1k", "rpm", "earn_per_1k_views")


def diagnose(v, med):
    """Rules of thumb for a video below the account's median views."""
    out = []
    ws, mws = v.get("watch_share"), med.get("watch_share")
    if ws is not None and mws and ws < 0.8 * mws:
        out.append("viewers left early: rework the first 2 seconds (hook, first image, on-screen text)")
    sr, msr = v.get("share_rate"), med.get("share_rate")
    if ws is not None and mws and ws >= mws and sr is not None and msr and sr < 0.8 * msr:
        out.append("held attention but few shares: sharpen the payoff or make it useful to send to someone")
    fk, mfk = v.get("follows_per_1k"), med.get("follows_per_1k")
    if sr is not None and msr and sr >= msr and fk is not None and mfk and fk < 0.8 * mfk:
        out.append("shared but few follows: give a reason to follow (a series, a part 2, a clear promise)")
    if not out:
        out.append("no single weak signal against the account's medians: try a different topic or format")
    return out


def creator_income(videos, creator=None):
    """Earnings, RPM, the one-minute rule and progress to the program's thresholds.

    creator: dict with followers, views_30d, follower_goal, views_goal, as_of (date),
    or None. Thresholds differ by country and change: the defaults are the commonly
    published 10,000 followers and 100,000 views in 30 days; pass your market's.
    """
    has_earn = any(v.get("earnings") is not None for v in videos)
    known_len = [v for v in videos if v.get("long") is not None]
    if not has_earn and not known_len and not creator:
        return None
    out = {"has_earnings": has_earn}
    if has_earn:
        ev = [v for v in videos if v.get("earnings") is not None]
        out["total_earnings"] = sum(v["earnings"] for v in ev)
        q = sum(v["qualified_views"] for v in ev if v.get("qualified_views"))
        e_q = sum(v["earnings"] for v in ev if v.get("qualified_views"))
        out["rpm"] = e_q / q * 1000 if q else None
        out["earn_per_1k_views"] = out["total_earnings"] / sum(v["views"] for v in ev) * 1000
        out["top_earners"] = sorted(ev, key=lambda v: -v["earnings"])[:3]
    if known_len:
        longs = [v for v in known_len if v["long"]]
        out["long_videos"] = len(longs)
        out["known_length"] = len(known_len)
        tot = sum(v["views"] for v in known_len)
        out["long_view_share"] = sum(v["views"] for v in longs) / tot if tot else None
        out["short_with_views"] = sorted([v for v in known_len if not v["long"]],
                                         key=lambda v: -v["views"])[:3]
        out["median_views_long"] = median(v["views"] for v in longs)
        out["median_views_short"] = median(v["views"] for v in known_len if not v["long"])
    if creator:
        fg = creator.get("follower_goal") or 10000
        vg = creator.get("views_goal") or 100000
        v30, approx = creator.get("views_30d"), False
        if v30 is None:
            dated = [v for v in videos if v["posted"]]
            if dated:
                as_of = creator.get("as_of") or max(v["posted"] for v in dated)
                start = as_of - datetime.timedelta(days=30)
                v30 = sum(v["views"] for v in dated if start < v["posted"] <= as_of)
                approx = True
        fl = creator.get("followers")
        out["eligibility"] = {
            "followers": fl, "follower_goal": fg,
            "views_30d": v30, "views_goal": vg, "views_30d_approx": approx,
            "followers_ok": None if fl is None else fl >= fg,
            "views_ok": None if v30 is None else v30 >= vg,
        }
    return out


def analyse(videos, dropped=0, columns=(), creator=None):
    if not videos:
        raise MetricsError("no videos with views to analyse")
    for v in videos:
        enrich(v)
    med = {m: median(v.get(m) for v in videos) for m in METRICS}
    earns = any(v.get("earnings") is not None for v in videos)
    skipped = [m for m in METRICS if med[m] is None
               and (earns or m not in ("rpm", "earn_per_1k_views"))]
    by_views = sorted(videos, key=lambda v: -v["views"])
    for v in videos:
        v["vs_median_views"] = v["views"] / med["views"] if med["views"] else None
        v["breakout"] = bool(med["views"]) and len(videos) >= 3 and v["views"] >= 2 * med["views"]
    below = [v for v in videos if v["views"] < med["views"]]
    weak = sorted(below, key=lambda v: v["views"])[:3] if len(videos) >= 3 else []
    for v in weak:
        v["diagnosis"] = diagnose(v, med)

    formats = {}
    for v in videos:
        if v["format"]:
            formats.setdefault(v["format"], []).append(v)
    fmt_rows = []
    for name, vs in formats.items():
        fmt_rows.append({
            "format": name, "videos": len(vs),
            "median_views": median(x["views"] for x in vs),
            "median_engagement": median(x["engagement"] for x in vs),
            "median_watch_share": median(x["watch_share"] for x in vs),
            "median_rpm": median(x["rpm"] for x in vs),
        })
    fmt_rows.sort(key=lambda r: -(r["median_views"] or 0))

    weeks = {}
    for v in videos:
        if v["posted"]:
            y, w, _ = v["posted"].isocalendar()
            k = "%d-W%02d" % (y, w)
            wk = weeks.setdefault(k, {"week": k, "videos": 0, "views": 0.0})
            wk["videos"] += 1
            wk["views"] += v["views"]
    week_rows = [weeks[k] for k in sorted(weeks)]

    def top(metric, n=3):
        vs = [v for v in videos if v.get(metric) is not None]
        return sorted(vs, key=lambda v: -v[metric])[:n]

    return {
        "videos": len(videos),
        "dropped": dropped,
        "columns": list(columns),
        "skipped_metrics": skipped,
        "small_sample": len(videos) < 8,
        "median": med,
        "total_views": sum(v["views"] for v in videos),
        "top_views": by_views[:3],
        "top_shares": top("share_rate"),
        "top_saves": top("save_rate"),
        "breakouts": [v for v in by_views if v["breakout"]],
        "weak": weak,
        "formats": fmt_rows,
        "weeks": week_rows,
        "all": by_views,
        "creator": creator_income(videos, creator),
    }


def _pct(x):
    return "-" if x is None else "%.1f%%" % (x * 100)


def _n(x):
    if x is None:
        return "-"
    return "{:,.0f}".format(x)


def _f1(x):
    return "-" if x is None else "%.1f" % x


def _money(x):
    return "-" if x is None else "{:,.2f}".format(x)


def render_creator(c):
    if not c:
        return []
    L = ["", "## Creator income", ""]
    el = c.get("eligibility")
    if el:
        f = "-" if el["followers"] is None else _n(el["followers"])
        L.append("- Followers: %s of %s %s" % (f, _n(el["follower_goal"]),
                 {True: "(met)", False: "(not yet)", None: "(give --followers)"}[el["followers_ok"]]))
        L.append("- Views, last 30 days: %s of %s %s%s" % (
            _n(el["views_30d"]), _n(el["views_goal"]),
            {True: "(met)", False: "(not yet)", None: "(give --views-30d)"}[el["views_ok"]],
            " (approximate: lifetime views of videos posted in the window; use the number in "
            "TikTok Studio)" if el["views_30d_approx"] else ""))
        L.append("- Thresholds differ by country and change. Check the current Creator Rewards "
                 "terms for your market.")
    if "long_videos" in c:
        L.append("- Videos over 1 minute: %d of %d (%s of views). Only these can earn rewards." % (
            c["long_videos"], c["known_length"], _pct(c["long_view_share"])))
        L.append("- Median views: over 1 minute %s, 1 minute or less %s" % (
            _n(c["median_views_long"]), _n(c["median_views_short"])))
        if c["short_with_views"]:
            L.append("- Short videos that drew views but cannot earn (candidates to remake longer): "
                     + "; ".join("%s (%s)" % (v["name"], _n(v["views"])) for v in c["short_with_views"]))
    if c["has_earnings"]:
        L.append("- Earnings in this export: %s" % _money(c["total_earnings"]))
        L.append("- RPM (earnings per 1,000 qualified views): %s" % _money(c["rpm"]))
        L.append("- Earnings per 1,000 views (all views): %s" % _money(c["earn_per_1k_views"]))
        L.append("- Top earners: " + "; ".join("%s (%s)" % (v["name"], _money(v["earnings"]))
                                              for v in c["top_earners"]))
    return L


def render(res):
    m = res["median"]
    L = ["# TikTok metrics", ""]
    L.append("%d videos, %s views in total.%s" % (
        res["videos"], _n(res["total_views"]),
        " %d rows dropped (no views)." % res["dropped"] if res["dropped"] else ""))
    if res["small_sample"]:
        L.append("")
        L.append("Fewer than 8 videos: too few to call a pattern. Read this as what happened, not why.")
    if res["skipped_metrics"]:
        L.append("")
        L.append("Skipped (columns missing): %s." % ", ".join(res["skipped_metrics"]))
    L += ["", "## Account medians", "",
          "| metric | median |", "| --- | --- |",
          "| views | %s |" % _n(m["views"]),
          "| engagement (likes+comments+shares+saves / views) | %s |" % _pct(m["engagement"]),
          "| share rate | %s |" % _pct(m["share_rate"]),
          "| save rate | %s |" % _pct(m["save_rate"]),
          "| comment rate | %s |" % _pct(m["comment_rate"]),
          "| watch share (avg watch / length) | %s |" % _pct(m["watch_share"]),
          "| completion | %s |" % _pct(m["completion"]),
          "| follows per 1,000 views | %s |" % _f1(m["follows_per_1k"])]

    def block(title, vs, metric, fmt):
        out = ["", "## " + title, ""]
        if not vs:
            return out + ["(no data)"]
        for i, v in enumerate(vs, 1):
            out.append("%d. %s: %s" % (i, v["name"], fmt(v.get(metric))))
        return out

    L += block("Top by views", res["top_views"], "views", _n)
    L += block("Top by share rate", res["top_shares"], "share_rate", _pct)
    L += block("Top by save rate", res["top_saves"], "save_rate", _pct)
    if res["breakouts"]:
        L += ["", "## Breakouts (2x median views or more)", ""]
        for v in res["breakouts"]:
            L.append("- %s: %s views, %.1fx median" % (v["name"], _n(v["views"]), v["vs_median_views"]))
    L += ["", "## Weakest, with a likely cause", ""]
    if not res["weak"]:
        L.append("(needs 3 or more videos)")
    for v in res["weak"]:
        L.append("- **%s**: %s views, watch share %s, share rate %s" % (
            v["name"], _n(v["views"]), _pct(v.get("watch_share")), _pct(v.get("share_rate"))))
        for d in v["diagnosis"]:
            L.append("  - likely: %s" % d)
    if res["formats"]:
        rpm = any(r["median_rpm"] is not None for r in res["formats"])
        L += ["", "## By format", "",
              "| format | videos | median views | median engagement | median watch share |"
              + (" median RPM |" if rpm else ""),
              "| --- | --- | --- | --- | --- |" + (" --- |" if rpm else "")]
        for r in res["formats"]:
            L.append("| %s | %d | %s | %s | %s |" % (
                r["format"], r["videos"], _n(r["median_views"]),
                _pct(r["median_engagement"]), _pct(r["median_watch_share"]))
                + (" %s |" % _money(r["median_rpm"]) if rpm else ""))
    if res["weeks"]:
        L += ["", "## By week posted", "", "| week | videos | views |", "| --- | --- | --- |"]
        for w in res["weeks"]:
            L.append("| %s | %d | %s |" % (w["week"], w["videos"], _n(w["views"])))
    L += ["", "## Every video", "",
          "| video | posted | views | x median | engagement | shares | saves | watch share | follows/1k |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for v in res["all"]:
        L.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            v["name"], v["posted"] or "-", _n(v["views"]),
            "-" if v["vs_median_views"] is None else "%.2f" % v["vs_median_views"],
            _pct(v["engagement"]), _pct(v["share_rate"]), _pct(v["save_rate"]),
            _pct(v["watch_share"]), _f1(v["follows_per_1k"])))
    L += render_creator(res.get("creator"))
    L += ["", "Measured against this account's own medians. The causes are rules of thumb: "
          "test the fix on the next video before believing it.", ""]
    return "\n".join(L)


def _jsonable(res):
    def clean(v):
        return {k: (str(x) if isinstance(x, datetime.date) else x) for k, x in v.items()}
    out = dict(res)
    for k in ("top_views", "top_shares", "top_saves", "breakouts", "weak", "all"):
        out[k] = [clean(v) for v in res[k]]
    if res.get("creator"):
        c = dict(res["creator"])
        for k in ("top_earners", "short_with_views"):
            if k in c:
                c[k] = [clean(v) for v in c[k]]
        out["creator"] = c
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("csv")
    ap.add_argument("--out", help="write the markdown report here")
    ap.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    ap.add_argument("--creator", action="store_true",
                    help="report progress to Creator Rewards thresholds")
    ap.add_argument("--followers", type=float, help="current follower count")
    ap.add_argument("--views-30d", type=float, help="views in the last 30 days, from TikTok Studio")
    ap.add_argument("--follower-goal", type=float, default=10000,
                    help="follower threshold in your market (default 10000)")
    ap.add_argument("--views-goal", type=float, default=100000,
                    help="30-day views threshold in your market (default 100000)")
    a = ap.parse_args(argv)
    try:
        videos, dropped, cols = read(a.csv)
        creator = None
        if a.creator or a.followers is not None or a.views_30d is not None:
            creator = {"followers": a.followers, "views_30d": a.views_30d,
                       "follower_goal": a.follower_goal, "views_goal": a.views_goal}
        res = analyse(videos, dropped, cols, creator)
    except MetricsError as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps(_jsonable(res), indent=2))
        return 0
    text = render(res)
    if a.out:
        import os
        d = os.path.dirname(a.out)
        if d:
            os.makedirs(d, exist_ok=True)
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print("wrote %s" % a.out)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
