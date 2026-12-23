#!/usr/bin/env python3
"""Mechanical trade plans from daily prices: setup, entry, stop, targets, size.

Standard library only, Python 3.8+. Reads the same CSV or Tiingo-style JSON
files as indicators.py (one file per ticker) and, for each ticker, works out:

- setup: pullback (uptrend, at least 1 ATR off the 20-day high and near the
  20/50-day average), breakout (within 1 ATR of the 52-week or 20-day high), or none (no plan: downtrend, extended, too little data)
- entry: a zone for a pullback, a buy-stop trigger for a breakout
- stop: the tighter of a 2xATR stop and a structural stop (20-day low or
  50-day average), but never closer than 1xATR to the entry
- targets: T1 = entry + 2R, T2 = the 52-week high if it is further away than
  T1, otherwise entry + 3R
- size: shares so that a stop-out loses --risk-pct of --account, capped so the
  position is at most --max-position-pct of the account

These are rules applied to past prices, not advice. Earnings dates and news
are not known here: the desk must check them before using a plan.

    python3 plan.py market/prices/*.json --account 30000 --risk-pct 1 --out plan.md
"""

import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import indicators  # noqa: E402


def _hi(r):
    return r["high"] if r["high"] is not None else r["close"]


def _lo(r):
    return r["low"] if r["low"] is not None else r["close"]


def make_plan(rows, account=None, risk_pct=1.0, max_position_pct=20.0):
    m = indicators.analyse(rows)
    c, a, s20, s50 = m["close"], m["atr14"], m["sma20"], m["sma50"]
    p = {"date": m["date"], "close": c, "atr14": a, "trend": m["trend"],
         "rsi14": m["rsi14"], "setup": "none", "status": "", "reason": ""}
    if a is None or s20 is None or s50 is None or len(rows) < 60:
        p["reason"] = "データ不足（60日未満）"
        return p
    if m["trend"] == "down":
        p["reason"] = "下降トレンド（終値 < 50日線 < 200日線）"
        return p
    last20 = rows[-21:-1]
    high20 = max(_hi(r) for r in last20)
    low20 = min(_lo(r) for r in rows[-20:])
    hi52 = m["high_52w"]
    rsi = m["rsi14"] or 50

    pulled_back = c <= high20 - 1.0 * a  # at least 1 ATR off the 20-day high
    if (pulled_back and c > s50 and (m["sma200"] is None or s50 > m["sma200"])
            and rsi <= 60 and c <= s20 + 1.0 * a):
        p["setup"] = "pullback"
        mid = max(s20, s50) if c >= max(s20, s50) - 0.5 * a else min(s20, s50)
        lo, hi = mid - 0.25 * a, mid + 0.5 * a
        entry = (lo + hi) / 2.0
        p["entry_low"], p["entry_high"] = lo, hi
        structural = min(low20, s50) - 0.25 * a
        if c < lo:
            p["status"] = "ゾーンの下（反発の確認待ち）"
        elif c <= hi:
            p["status"] = "ゾーン内"
        else:
            p["status"] = "ゾーンまで %.1f%%" % (100 * (hi / c - 1.0))
    elif c >= min(hi52, high20) - 1.0 * a and rsi < 75 and c > s50:
        p["setup"] = "breakout"
        level = hi52 if c >= hi52 - 1.0 * a else high20
        entry = level + 0.1 * a
        p["trigger"] = entry
        p["entry_low"] = p["entry_high"] = entry
        structural = max(level - 1.5 * a, s20 - 0.25 * a)
        if c >= entry:
            p["status"] = "トリガー超え（%.1f%% 上。追いかけない）" % (100 * (c / entry - 1.0))
        else:
            p["status"] = "トリガーまで +%.1f%%" % (100 * (entry / c - 1.0))
    else:
        if rsi >= 70 or c > s20 + 1.0 * a:
            p["reason"] = "上がりすぎ（20日線 + 1ATR より上、または RSI 70 以上）。押しを待つ"
        else:
            p["reason"] = "形が出ていない（押し目でも高値ブレイク前でもない）"
        return p

    stop = max(entry - 2.0 * a, structural)
    stop = min(stop, entry - 1.0 * a)
    risk = entry - stop
    t1 = entry + 2.0 * risk
    t2 = hi52 if hi52 > t1 else entry + 3.0 * risk
    p.update({"entry": entry, "stop": stop, "risk_per_share": risk,
              "stop_pct": stop / entry - 1.0, "t1": t1, "t2": t2,
              "rr_t2": (t2 - entry) / risk})
    if account:
        by_risk = math.floor(account * risk_pct / 100.0 / risk)
        by_cap = math.floor(account * max_position_pct / 100.0 / entry)
        shares = max(0, min(by_risk, by_cap))
        p.update({"shares": shares, "position": shares * entry,
                  "loss_at_stop": shares * risk, "capped": by_cap < by_risk})
    return p


def _m(x):
    return "n/a" if x is None else "%.2f" % x


def report(plans, account=None, risk_pct=1.0, max_position_pct=20.0, errors=()):
    lines = ["# トレードプラン（機械的な計算）", "",
             "plan.py が日足から計算。決算日・ニュースはここでは見ていない。投資助言ではない。", ""]
    if account:
        lines += ["口座 %s ドル、1回の損失上限 %.1f%%（%s ドル）、1銘柄の上限 %.0f%%。" % (
            "{:,.0f}".format(account), risk_pct, "{:,.0f}".format(account * risk_pct / 100.0),
            max_position_pct), ""]
    else:
        lines += ["口座の金額が未設定のため、株数は出していない（market/settings.md）。", ""]
    lines += ["| ティッカー | 終値 | 形 | 入る位置 | 損切り | 目標1 / 目標2 | R:R | 株数 | 今の位置 |",
              "| --- | ---: | --- | --- | ---: | --- | ---: | ---: | --- |"]
    skipped = []
    for t, p in plans:
        if p["setup"] == "none":
            skipped.append("- %s（%s）: %s" % (t, _m(p["close"]), p["reason"]))
            continue
        if p["setup"] == "pullback":
            where = "%s〜%s（押し目）" % (_m(p["entry_low"]), _m(p["entry_high"]))
        else:
            where = "%s 超え（ブレイク）" % _m(p["trigger"])
        size = "-"
        if "shares" in p:
            size = "%d（%s ドル、損失 %s）%s" % (p["shares"], "{:,.0f}".format(p["position"]),
                                             "{:,.0f}".format(p["loss_at_stop"]),
                                             " 上限で調整" if p["capped"] else "")
        lines.append("| %s | %s | %s | %s | %s（%+.1f%%） | %s / %s | %.1f | %s | %s |" % (
            t, _m(p["close"]), {"pullback": "押し目", "breakout": "ブレイク"}[p["setup"]], where,
            _m(p["stop"]), 100 * p["stop_pct"], _m(p["t1"]), _m(p["t2"]), p["rr_t2"], size,
            p["status"]))
    if skipped:
        lines += ["", "## プランなし", ""] + skipped
    if errors:
        lines += ["", "## 読めなかったファイル", ""] + ["- %s" % e for e in errors]
    lines += ["", "R:R は目標2までの値幅 ÷ 損切りまでの値幅。2.0 未満は見送りが基本。",
              "前日の終値ベース。寄り付きで入る位置を大きく飛び越えたら、その日は見送る。"]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="+", help="daily price CSV or JSON file(s), one per ticker")
    ap.add_argument("--account", type=float, help="account size in USD (for share counts)")
    ap.add_argument("--risk-pct", type=float, default=1.0, help="loss at the stop, %% of account (default 1)")
    ap.add_argument("--max-position-pct", type=float, default=20.0,
                    help="largest position, %% of account (default 20)")
    ap.add_argument("--out", help="write the markdown here")
    ap.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    a = ap.parse_args(argv)
    plans, errors = [], []
    for path in a.files:
        try:
            plans.append((indicators.ticker_from(path),
                          make_plan(indicators.read(path), a.account, a.risk_pct, a.max_position_pct)))
        except (indicators.IndicatorError, OSError) as e:
            errors.append(str(e))
    if not plans:
        print("\n".join(errors) or "no input", file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps({"plans": {t: p for t, p in plans}, "skipped": errors}, indent=2, ensure_ascii=False))
        return 0
    text = report(plans, a.account, a.risk_pct, a.max_position_pct, errors)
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
