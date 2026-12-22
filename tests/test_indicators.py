import csv
import os
import tempfile
import unittest

from _load import load

ind = load("us-stock-desk", "indicators")


def write_csv(closes, volumes=None, name="TEST.csv"):
    d = tempfile.mkdtemp()
    path = os.path.join(d, name)
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["Date", "Open", "High", "Low", "Close", "Volume"])
        for i, c in enumerate(closes):
            v = volumes[i] if volumes else 1000
            w.writerow(["2026-%02d-%02d" % (1 + i // 28, 1 + i % 28), c, c * 1.01, c * 0.99, c, v])
    return path


class Indicators(unittest.TestCase):
    def test_tiingo_style_json(self):
        import json
        bars = [{"date": "2026-%02d-%02dT00:00:00.000Z" % (1 + i // 28, 1 + i % 28), "close": 10.0,
                 "adjClose": 100 + i * 0.5, "adjHigh": 101 + i * 0.5, "adjLow": 99 + i * 0.5,
                 "adjVolume": 1000} for i in range(260)]
        p = os.path.join(tempfile.mkdtemp(), "AVGO.json")
        with open(p, "w") as fh:
            json.dump(bars, fh)
        self.assertEqual(ind.ticker_from(p), "AVGO")
        rows = ind.read(p)
        self.assertEqual(rows[0]["date"], "2026-01-01")
        m = ind.analyse(rows)
        self.assertEqual(m["close"], 100 + 259 * 0.5)
        self.assertEqual(m["trend"], "up")

    def test_json_error_object_is_refused(self):
        p = os.path.join(tempfile.mkdtemp(), "X.json")
        with open(p, "w") as fh:
            fh.write('{"detail": "Invalid token."}')
        with self.assertRaises(ind.IndicatorError):
            ind.read(p)

    def test_steady_uptrend(self):
        closes = [100 + i * 0.5 for i in range(260)]
        m = ind.analyse(ind.read(write_csv(closes)))
        self.assertEqual(m["trend"], "up")
        self.assertGreater(m["rsi14"], 90)
        self.assertIn("overbought", m["labels"])
        self.assertNotIn("pullback-in-uptrend", m["labels"])
        self.assertAlmostEqual(m["sma20"], sum(closes[-20:]) / 20)
        self.assertFalse(m["short_history"])

    def test_downtrend_and_oversold(self):
        closes = [300 - i for i in range(260)]
        m = ind.analyse(ind.read(write_csv(closes)))
        self.assertEqual(m["trend"], "down")
        self.assertIn("downtrend", m["labels"])
        self.assertIn("oversold", m["labels"])

    def test_pullback_in_uptrend(self):
        closes = [100 + i * 0.5 for i in range(240)] + [219.5 - i * 1.0 for i in range(1, 9)]
        m = ind.analyse(ind.read(write_csv(closes)))
        self.assertEqual(m["trend"], "up")
        self.assertIn("pullback-in-uptrend", m["labels"])

    def test_breakout_on_volume(self):
        closes = [100 + i * 0.2 for i in range(260)]
        vols = [1000] * 259 + [3000]
        m = ind.analyse(ind.read(write_csv(closes, vols)))
        self.assertAlmostEqual(m["vol_ratio"], 3.0)
        self.assertIn("breakout-on-volume", m["labels"])
        self.assertIn("unusual-volume", m["labels"])

    def test_short_history_and_ticker(self):
        path = write_csv([50 + i for i in range(30)], name="nvda.us.csv")
        self.assertEqual(ind.ticker_from(path), "NVDA")
        m = ind.analyse(ind.read(path))
        self.assertIsNone(m["sma200"])
        self.assertEqual(m["trend"], "unknown")
        self.assertTrue(m["short_history"])

    def test_too_short_or_bad_header_is_refused(self):
        with self.assertRaises(ind.IndicatorError):
            ind.read(write_csv([1, 2, 3]))
        d = tempfile.mkdtemp()
        p = os.path.join(d, "X.csv")
        with open(p, "w") as fh:
            fh.write("when,price\n2026-01-01,1\n")
        with self.assertRaises(ind.IndicatorError):
            ind.read(p)

    def test_report_lists_every_ticker(self):
        a = write_csv([100 + i for i in range(60)], name="AAA.csv")
        b = write_csv([200 - i for i in range(60)], name="BBB.csv")
        out = os.path.join(tempfile.mkdtemp(), "t.md")
        self.assertEqual(ind.main([a, b, "/nonexistent.csv", "--out", out]), 0)
        with open(out) as fh:
            text = fh.read()
        self.assertIn("| AAA |", text)
        self.assertIn("| BBB |", text)
        self.assertIn("## Skipped", text)


if __name__ == "__main__":
    unittest.main()
