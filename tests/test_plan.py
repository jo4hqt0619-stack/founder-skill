import math
import unittest

from _load import load

plan = load("us-stock-desk", "plan")


def rows_from(closes, spread=0.01):
    return [{"date": "2026-%02d-%02d" % (1 + i // 28, 1 + i % 28), "open": c, "high": c * (1 + spread),
             "low": c * (1 - spread), "close": c, "volume": 1000} for i, c in enumerate(closes)]


def uptrend_then_dip():
    closes = [100 + i * 0.5 for i in range(240)]
    top = closes[-1]
    closes += [top - 1.2 * k for k in range(1, 8)]  # a 7-day pullback towards the 20-day line
    return closes


class Plan(unittest.TestCase):
    def test_pullback_plan(self):
        p = plan.make_plan(rows_from(uptrend_then_dip()), account=30000, risk_pct=1.0)
        self.assertEqual(p["setup"], "pullback")
        self.assertLess(p["stop"], p["entry"])
        self.assertLessEqual(p["stop"], p["entry"] - p["atr14"] + 1e-9)  # never tighter than 1 ATR
        self.assertAlmostEqual(p["t1"], p["entry"] + 2 * p["risk_per_share"])
        self.assertGreaterEqual(p["rr_t2"], 2.0)
        self.assertLessEqual(p["loss_at_stop"], 300 + 1e-6)
        self.assertLessEqual(p["position"], 30000 * 0.20 + 1e-6)

    def test_breakout_plan_has_trigger_above_close(self):
        # a choppy climb: close near the highs, RSI well under 75
        closes = [100 + i * 0.3 + (2.0 if i % 2 else -2.0) for i in range(260)]
        p = plan.make_plan(rows_from(closes))
        self.assertEqual(p["setup"], "breakout")
        self.assertGreater(p["trigger"], max(c * 1.01 for c in closes[-21:-1]) - 1e-9)
        self.assertLess(p["stop"], p["trigger"])
        self.assertNotIn("shares", p)  # no account given, no share count

    def test_downtrend_has_no_plan(self):
        p = plan.make_plan(rows_from([300 - i for i in range(260)]))
        self.assertEqual(p["setup"], "none")
        self.assertIn("下降", p["reason"])

    def test_short_history_has_no_plan(self):
        p = plan.make_plan(rows_from([100 + i for i in range(40)]))
        self.assertEqual(p["setup"], "none")

    def test_position_cap(self):
        p = plan.make_plan(rows_from(uptrend_then_dip(), spread=0.001), account=30000, risk_pct=5.0,
                           max_position_pct=10.0)
        self.assertEqual(p["setup"], "pullback")
        self.assertTrue(p["capped"])
        self.assertLessEqual(p["position"], 3000 + 1e-6)

    def test_report_lists_plans_and_skips(self):
        text = plan.report([("UP", plan.make_plan(rows_from(uptrend_then_dip()), account=10000)),
                            ("DN", plan.make_plan(rows_from([300 - i for i in range(260)])))],
                           account=10000)
        self.assertIn("| UP |", text)
        self.assertIn("プランなし", text)
        self.assertIn("DN", text)


if __name__ == "__main__":
    unittest.main()
