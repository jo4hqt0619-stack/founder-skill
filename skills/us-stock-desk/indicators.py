#!/usr/bin/env python3
"""Technical indicators for us-stock-desk. Standard library only, no network.

Reads daily price history (CSV) for one or more US stocks and reports the
numbers the desk's technical analyst and screener work from: moving averages,
RSI, distance from the 52-week high, volume against its average, returns, ATR,
and rule-based setup labels (uptrend pullback, breakout, overbought, ...).

    python3 indicators.py market/prices/AAPL.csv
    python3 indicators.py market/prices/*.csv --out market/2026-12-19/technicals.md
    python3 indicators.py market/prices/NVDA.csv --json

JSON input (file ending .json): a list of daily bars with date and close, as
Tiingo's end-of-day prices endpoint returns; adjClose/adjHigh/adjLow/adjVolume
are used when present.

CSV columns (header names, any case): Date and Close are required; High, Low
and Volume are used when present. "Adj Close" is preferred over Close when both
exist ("timestamp" is accepted for Date). Most daily-history CSV downloads
(data vendors' APIs, broker exports) work as they are. Rows must
be one per trading day; they are sorted by date, and rows with no close are
dropped. The ticker is taken from the file name (AAPL.csv, aapl.us.csv -> AAPL).

The labels are mechanical rules, not advice. Every number traces to the CSV.
"""

import argparse
import csv
import json
import os
import sys


class IndicatorError(Exception):
    pass


def _f(v):
    try:
        x = float(str(v).replace(",", "").strip())
    except (TypeError, ValueError):
        return None
    return x


def ticker_from(path):
    base = os.path.basename(path)
    name = base.rsplit(".", 1)[0] if base.lower().endswith(".csv") else base
    name = name.split(".")[0]
    return name.upper()


def _from_records(records, path):
    """Rows from a JSON list of daily bars (e.g. Tiingo's end-of-day prices)."""
    rows = []
    for r in records:
        if not isinstance(r, dict):
            continue
        k = {str(key).lower(): v for key, v in r.items()}
        c = _f(k.get("adjclose", k.get("close")))
        d = str(k.get("date") or k.get("timestamp") or "")[:10]
        if c is None or c <= 0 or not d:
            continue
        rows.append({"date": d, "close": c,
                     "high": _f(k.get("adjhigh", k.get("high"))),
                     "low": _f(k.get("adjlow", k.get("low"))),
                     "volume": _f(k.get("adjvolume", k.get("volume")))})
    return rows


def read(path):
    """Return a list of dicts with date, close, high, low, volume, oldest first.

    CSV (header row) or JSON (a list of daily bars). Adjusted prices are used
    when the source gives them, so splits do not break the moving averages."""
    if path.lower().endswith(".json"):
        with open(path, encoding="utf-8") as fh:
            try:
                data = json.load(fh)
            except json.JSONDecodeError as e:
                raise IndicatorError("%s: not valid JSON (%s)" % (path, e))
        if isinstance(data, dict):
            raise IndicatorError("%s: expected a list of daily bars, got an object: %s"
                                 % (path, str(data)[:200]))
        rows = _from_records(data, path)
        rows.sort(key=lambda r: r["date"])
        if len(rows) < 15:
            raise IndicatorError("%s: %d usable rows, need at least 15" % (path, len(rows)))
        return rows
    with open(path, encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        if not reader.fieldnames:
            raise IndicatorError("%s: empty file" % path)
        cols = {c.strip().lower(): c for c in reader.fieldnames if c}
        if "date" not in cols and "timestamp" in cols:   # Alpha Vantage style
            cols["date"] = cols["timestamp"]
        if "date" not in cols or ("close" not in cols and "adj close" not in cols):
            raise IndicatorError("%s: needs Date and Close columns, found %s" % (path, reader.fieldnames))
        ckey = cols.get("adj close") or cols.get("adjclose") or cols["close"]
        rows = []
        for r in reader:
            c = _f(r.get(ckey))
            d = (r.get(cols["date"]) or "").strip()
            if c is None or c <= 0 or not d:
                continue
            rows.append({
                "date": d,
                "close": c,
                "high": _f(r.get(cols["high"])) if "high" in cols else None,
                "low": _f(r.get(cols["low"])) if "low" in cols else None,
                "volume": _f(r.get(cols["volume"])) if "volume" in cols else None,
            })
    rows.sort(key=lambda r: r["date"])
    if len(rows) < 15:
        raise IndicatorError("%s: %d usable rows, need at least 15" % (path, len(rows)))
    return rows


def sma(values, n):
    if len(values) < n:
        return None
    return sum(values[-n:]) / float(n)


def rsi(closes, n=14):
    """Wilder's RSI on the whole series; None if too short."""
    if len(closes) < n + 1:
        return None
    gains, losses = 0.0, 0.0
    for i in range(1, n + 1):
        ch = closes[i] - closes[i - 1]
        gains += max(ch, 0)
        losses += max(-ch, 0)
    ag, al = gains / n, losses / n
    for i in range(n + 1, len(closes)):
        ch = closes[i] - closes[i - 1]
        ag = (ag * (n - 1) + max(ch, 0)) / n
        al = (al * (n - 1) + max(-ch, 0)) / n
    if al == 0:
        return 100.0
    return 100.0 - 100.0 / (1.0 + ag / al)


def atr(rows, n=14):
    if any(r["high"] is None or r["low"] is None for r in rows[-(n + 1):]) or len(rows) < n + 1:
        return None
    trs = []
    for i in range(len(rows) - n, len(rows)):
        h, l, pc = rows[i]["high"], rows[i]["low"], rows[i - 1]["close"]
        trs.append(max(h - l, abs(h - pc), abs(l - pc)))
    return sum(trs) / float(n)


def ret(closes, n):
    if len(closes) <= n:
        return None
    return closes[-1] / closes[-1 - n] - 1.0


def analyse(rows):
    closes = [r["close"] for r in rows]
    last = closes[-1]
    window = rows[-252:]
    highs = [r["high"] if r["high"] is not None else r["close"] for r in window]
    lows = [r["low"] if r["low"] is not None else r["close"] for r in window]
    hi52, lo52 = max(highs), min(lows)
    vols = [r["volume"] for r in rows if r["volume"] is not None]
    vol_ratio = None
    if len(vols) >= 21 and rows[-1]["volume"] is not None:
        avg = sum(vols[-21:-1]) / 20.0
        vol_ratio = rows[-1]["volume"] / avg if avg > 0 else None
    out = {
        "date": rows[-1]["date"],
        "bars": len(rows),
        "close": last,
        "sma20": sma(closes, 20),
        "sma50": sma(closes, 50),
        "sma200": sma(closes, 200),
        "rsi14": rsi(closes),
        "atr14": atr(rows),
        "high_52w": hi52,
        "low_52w": lo52,
        "from_high": last / hi52 - 1.0,
        "vol_ratio": vol_ratio,
        "ret_1d": ret(closes, 1),
        "ret_5d": ret(closes, 5),
        "ret_20d": ret(closes, 20),
        "short_history": len(rows) < 252,
    }
    out["trend"] = trend(out)
    out["labels"] = labels(out)
    return out


def trend(m):
    c, s50, s200 = m["close"], m["sma50"], m["sma200"]
    if s50 is None or s200 is None:
        return "unknown"
    if c > s50 > s200:
        return "up"
    if c < s50 < s200:
        return "down"
    return "mixed"


def labels(m):
    out = []
    r, c = m["rsi14"], m["close"]
    if m["trend"] == "up":
        near = [s for s in (m["sma20"], m["sma50"]) if s and abs(c / s - 1.0) <= 0.03]
        # a pullback means the stock has cooled off: never while RSI is still high
        if r is not None and r <= 55 and (r >= 35 or near):
            out.append("pullback-in-uptrend")
    if m["from_high"] >= -0.02 and (m["vol_ratio"] or 0) >= 1.5:
        out.append("breakout-on-volume")
    elif m["from_high"] >= -0.02:
        out.append("near-52w-high")
    if r is not None and r >= 70:
        out.append("overbought")
    if r is not None and r <= 30:
        out.append("oversold")
    if m["trend"] == "down":
        out.append("downtrend")
    if m["sma200"] is not None and m["sma50"] is not None and c < m["sma200"] and m["trend"] != "down":
        out.append("below-200d")
    if (m["vol_ratio"] or 0) >= 2.0:
        out.append("unusual-volume")
    return out


def _p(x, money=False):
    if x is None:
        return "n/a"
    return ("%.2f" % x) if money else ("%+.1f%%" % (100 * x))


def report(results, errors=()):
    lines = ["# Technicals", "",
             "Computed by indicators.py from the CSVs given. Labels are mechanical rules, not advice.", "",
             "| ticker | date | close | 1d | 5d | 20d | vs 52w high | RSI14 | vol x avg | trend | labels |",
             "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |"]
    for t, m in results:
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            t, m["date"], _p(m["close"], True), _p(m["ret_1d"]), _p(m["ret_5d"]), _p(m["ret_20d"]),
            _p(m["from_high"]), "n/a" if m["rsi14"] is None else "%.0f" % m["rsi14"],
            "n/a" if m["vol_ratio"] is None else "%.1f" % m["vol_ratio"], m["trend"],
            ", ".join(m["labels"]) or "-"))
    lines += ["", "| ticker | SMA20 | SMA50 | SMA200 | ATR14 | 52w low | 52w high | bars |",
              "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for t, m in results:
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %d%s |" % (
            t, _p(m["sma20"], True), _p(m["sma50"], True), _p(m["sma200"], True), _p(m["atr14"], True),
            _p(m["low_52w"], True), _p(m["high_52w"], True), m["bars"],
            " (under a year: 52w figures cover what is there)" if m["short_history"] else ""))
    if errors:
        lines += ["", "## Skipped", ""] + ["- %s" % e for e in errors]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("csv", nargs="+", help="daily price CSV or JSON file(s), one per ticker")
    ap.add_argument("--out", help="write the markdown report here")
    ap.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    a = ap.parse_args(argv)
    results, errors = [], []
    for path in a.csv:
        try:
            results.append((ticker_from(path), analyse(read(path))))
        except (IndicatorError, OSError) as e:
            errors.append(str(e))
    if not results:
        print("\n".join(errors) or "no input", file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps({"results": {t: m for t, m in results}, "skipped": errors}, indent=2))
    else:
        text = report(results, errors)
        if a.out:
            os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
            with open(a.out, "w", encoding="utf-8") as fh:
                fh.write(text)
            print("wrote %s" % a.out)
        else:
            print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
