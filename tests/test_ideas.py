import json
import os
import shutil
import tempfile
import unittest

from _load import load

ideas = load("founder-ideas", "ideas")


def idea(i, pain=4, pay=4, reach=3, fit=3, edge=2, startup=5000, days=14, lens="problems"):
    return {"id": i, "name": "Idea " + i, "one_liner": "does a thing", "customer": "someone",
            "money": "$20 a month", "lens": lens, "startup_estimate": startup, "days_to_first_test": days,
            "evidence": [], "scores": {"pain": pain, "pay": pay, "reach": reach, "fit": fit, "edge": edge},
            "why": {"pain": "they complain"}, "kill": "nobody switches"}


class Ideas(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.f = os.path.join(self.d, "ideas.json")

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_total_is_weighted_out_of_100(self):
        self.assertEqual(ideas.total(idea("I01", 5, 5, 5, 5, 5)), 100.0)
        self.assertEqual(ideas.total(idea("I01", 1, 1, 1, 1, 1)), 20.0)
        # pain and pay weigh 3, the rest 2: (3*4 + 3*4 + 2*3 + 2*3 + 2*2) / 60
        self.assertEqual(ideas.total(idea("I01")), 66.7)

    def test_rank_orders_by_score_then_cheaper_faster_test(self):
        kept, out = ideas.rank([idea("I01", pain=3), idea("I02", days=20), idea("I03", days=7)])
        self.assertEqual([r["id"] for r in kept], ["I03", "I02", "I01"])
        self.assertEqual(out, [])

    def test_hard_limits(self):
        kept, out = ideas.rank([idea("I01", startup=60000), idea("I02", days=90), idea("I03", pay=1), idea("I04")],
                               budget=40000, max_days=30)
        self.assertEqual([r["id"] for r in kept], ["I04"])
        reasons = {r["id"]: r["out"] for r in out}
        self.assertIn("startup about $60,000, budget $40,000", reasons["I01"])
        self.assertIn("90 days to a first test, limit 30", reasons["I02"])
        self.assertIn("pay scored 1", reasons["I03"])

    def test_check_finds_problems(self):
        bad = idea("I01", pain=6)
        bad["lens"] = "vibes"
        del bad["kill"]
        found = ideas.problems([bad, idea("I01")])
        text = "\n".join(found)
        self.assertIn("I01: missing kill", text)
        self.assertIn("I01: lens must be one of", text)
        self.assertIn("I01: score pain must be a whole number 1 to 5", text)
        self.assertIn("I01: duplicate id", text)
        with self.assertRaises(ideas.IdeaError):
            ideas.rank([bad])

    def test_unscored_scout_file_reports_missing_scores(self):
        raw = idea("I01")
        del raw["scores"]
        self.assertIn("I01: missing scores", ideas.problems([raw]))

    def test_cli_writes_the_shortlist(self):
        with open(self.f, "w") as fh:
            json.dump({"ideas": [idea("I%02d" % n, pain=1 + n % 5, startup=1000 * n) for n in range(1, 8)]}, fh)
        out = os.path.join(self.d, "shortlist.md")
        self.assertEqual(ideas.main(["check", "--file", self.f]), 0)
        self.assertEqual(ideas.main(["rank", "--file", self.f, "--budget", "6000", "--top", "2", "--out", out]), 0)
        with open(out) as fh:
            text = fh.read()
        self.assertIn("7 ideas screened, 5 inside the limits (budget $6,000)", text)
        self.assertEqual(text.count("\n### "), 2)
        self.assertIn("## Out (broke a limit)", text)
        self.assertIn("Evidence: none yet (an assumption to test)", text)

    def test_currency(self):
        self.assertEqual(ideas.money(500000, "\u5186"), "500,000\u5186")
        self.assertEqual(ideas.money(500000, "\u00a5"), "\u00a5500,000")
        self.assertEqual(ideas.money(40000), "$40,000")
        kept, out = ideas.rank([idea("I01", startup=800000)], budget=500000, cur="\u5186")
        self.assertEqual(out[0]["out"], ["startup about 800,000\u5186, budget 500,000\u5186"])

    def test_japanese_shortlist(self):
        kept, out = ideas.rank([idea("I01"), idea("I02", startup=900000), idea("I03", pay=1)],
                               budget=500000, max_days=30, cur="\u5186", lang="ja")
        text = ideas.render(kept, out, 3, 500000, 30, "\u5186", "ja")
        for part in ("# アイデア候補リスト", "3案を審査し、条件内に残ったのは1案（予算 500,000円、最初のテストは30日以内）",
                     "初期費用 約900,000円（予算 500,000円）", "支払い意欲が1点", "見つけた視点: 不満の声",
                     "まだなし（検証すべき仮説）", "## 除外（条件を外れた案）"):
            self.assertIn(part, text)

    def test_no_time_for_money(self):
        hourly, product, unmarked = idea("I01"), idea("I02"), idea("I03")
        hourly["time_for_money"], product["time_for_money"] = True, False
        kept, out = ideas.rank([hourly, product, unmarked])
        self.assertEqual(len(kept), 3)  # off unless asked
        kept, out = ideas.rank([hourly, product, unmarked], no_hourly=True)
        self.assertEqual([r["id"] for r in kept], ["I02"])
        self.assertEqual([r["out"] for r in out],
                         [["paid for the founder's time"], ["not marked as income that outgrows the founder's time"]])
        bad = idea("I04")
        bad["time_for_money"] = "no"
        self.assertEqual(ideas.problems([bad]), ["I04: time_for_money must be true or false"])
        json.dump({"ideas": [hourly, product]}, open(self.f, "w"))
        out_md = os.path.join(self.d, "s.md")
        ideas.main(["rank", "--file", self.f, "--no-time-for-money", "--lang", "ja", "--out", out_md])
        text = open(out_md, encoding="utf-8").read()
        self.assertIn("（時間を対価にしない）", text)
        self.assertIn("時間を対価にする稼ぎ方", text)

    def test_missing_file_is_an_error_not_a_crash(self):
        self.assertEqual(ideas.main(["check", "--file", os.path.join(self.d, "nope.json")]), 1)


if __name__ == "__main__":
    unittest.main()
