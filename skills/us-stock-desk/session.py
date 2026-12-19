#!/usr/bin/env python3
"""Which US equity session is it right now? Standard library only, no network.

Since 6 December 2026 Nasdaq and NYSE Arca trade US stocks 23 hours a day, five
days a week (Sunday 9 p.m. ET to Friday 8 p.m. ET). The day splits into:

    overnight     21:00-04:00 ET  (belongs to the NEXT calendar day's trading date)
    premarket     04:00-09:30 ET
    regular       09:30-16:00 ET  (13:00 on early-close days)
    afterhours    16:00-20:00 ET  (from 13:00 on early-close days)
    pause         20:00-21:00 ET  Monday to Thursday (maintenance)
    closed        Friday 20:00 to Sunday 21:00, and exchange holidays

    python3 session.py                      # now
    python3 session.py --at 2026-12-21T14:30Z
    python3 session.py --json

ET is computed from UTC with the US daylight-saving rule (second Sunday of
March to first Sunday of November), so no tz database is needed. HOLIDAYS and
EARLY_CLOSE are the NYSE calendar; check them against the exchange each year.
How the overnight session behaves around holidays is assumed: a holiday's
trading date is closed in every session, and the evening of a holiday opens the
next date's overnight session as usual.
"""

import argparse
import datetime as dt
import json
import sys

HOLIDAYS = {
    "2026-12-25",
    "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31", "2027-06-18",
    "2027-07-05", "2027-09-06", "2027-11-25", "2027-12-24",
}
EARLY_CLOSE = {"2026-12-24", "2027-11-26"}

OPEN_SESSIONS = ("overnight", "premarket", "regular", "afterhours")


def _nth_sunday(year, month, n):
    d = dt.date(year, month, 1)
    d += dt.timedelta(days=(6 - d.weekday()) % 7)
    return d + dt.timedelta(weeks=n - 1)


def to_et(utc):
    """Naive UTC datetime -> (naive ET datetime, 'EST' or 'EDT')."""
    y = utc.year
    start = dt.datetime.combine(_nth_sunday(y, 3, 2), dt.time(7))   # 2:00 EST = 07:00 UTC
    end = dt.datetime.combine(_nth_sunday(y, 11, 1), dt.time(6))    # 2:00 EDT = 06:00 UTC
    if start <= utc < end:
        return utc - dt.timedelta(hours=4), "EDT"
    return utc - dt.timedelta(hours=5), "EST"


def is_trading_date(d):
    return d.weekday() < 5 and d.isoformat() not in HOLIDAYS


def classify(et):
    """Return (session, trading_date or None) for a naive ET datetime."""
    t, d = et.time(), et.date()
    if t >= dt.time(21):
        td = d + dt.timedelta(days=1)
        return ("overnight", td) if is_trading_date(td) else ("closed", None)
    if t < dt.time(4):
        return ("overnight", d) if is_trading_date(d) else ("closed", None)
    if not is_trading_date(d):
        return "closed", None
    close = dt.time(13) if d.isoformat() in EARLY_CLOSE else dt.time(16)
    if t < dt.time(9, 30):
        return "premarket", d
    if t < close:
        return "regular", d
    if t < dt.time(20):
        return "afterhours", d
    nxt = d + dt.timedelta(days=1)
    return ("pause", d) if is_trading_date(nxt) else ("closed", None)


def _boundary(et, step):
    """Walk in 5-minute steps (direction step=+1/-1) until the session changes."""
    s0 = classify(et)[0]
    cur = et.replace(minute=et.minute - et.minute % 5, second=0, microsecond=0)
    if step > 0:
        cur += dt.timedelta(minutes=5)
    for _ in range(12 * 24 * 5):
        if classify(cur)[0] != s0:
            return cur if step > 0 else cur + dt.timedelta(minutes=5)
        cur += dt.timedelta(minutes=5 * step)
    return None


def status(utc):
    et, zone = to_et(utc)
    session, td = classify(et)
    started = _boundary(et, -1)
    nxt = _boundary(et, +1)
    return {
        "now_et": et.strftime("%Y-%m-%d %H:%M ") + zone,
        "session": session,
        "open": session in OPEN_SESSIONS,
        "trading_date": td.isoformat() if td else None,
        "session_started_et": started.strftime("%Y-%m-%d %H:%M") if started else None,
        "minutes_into_session": int((et - started).total_seconds() // 60) if started else None,
        "next_change_et": nxt.strftime("%Y-%m-%d %H:%M") if nxt else None,
        "next_session": classify(nxt)[0] if nxt else None,
    }


def parse_at(s):
    s = s.strip().replace("Z", "+00:00")
    t = dt.datetime.fromisoformat(s)
    if t.tzinfo is not None:
        t = t.astimezone(dt.timezone.utc).replace(tzinfo=None)
    return t


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--at", help="a UTC time (ISO 8601, e.g. 2026-12-21T14:30Z) instead of now")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    utc = parse_at(a.at) if a.at else dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)
    s = status(utc)
    if a.json:
        print(json.dumps(s, indent=2))
    else:
        print("%s  session=%s  trading_date=%s  next=%s at %s ET" % (
            s["now_et"], s["session"], s["trading_date"], s["next_session"], s["next_change_et"]))
    return 0 if s["open"] else 3


if __name__ == "__main__":
    sys.exit(main())
