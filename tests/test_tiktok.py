import csv
import os
import re
import tempfile
import unittest

from _load import SKILLS_DIR, example, load

tm = load("founder-tiktok", "tiktok_metrics")
EXAMPLE = example("founder-tiktok", "videos.example.csv")


def write_csv(header, rows):
    d = tempfile.mkdtemp()
    path = os.path.join(d, "v.csv")
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
    return path


class Numbers(unittest.TestCase):
    def test_parses_export_formats(self):
        self.assertEqual(tm.number("1,234"), 1234)
        self.assertEqual(tm.number("12.5K"), 12500)
        self.assertEqual(tm.number("1.2M"), 1200000)
        self.assertAlmostEqual(tm.number("45%"), 0.45)
        self.assertEqual(tm.number("0:15"), 15)
        self.assertEqual(tm.number("1:05"), 65)
        self.assertEqual(tm.number("15s"), 15)

    def test_blank_and_junk_are_missing_not_zero(self):
        for v in ("", None, "-", "n/a", "abc", "-5"):
            self.assertIsNone(tm.number(v), v)


class Metrics(unittest.TestCase):
    def test_example_report(self):
        videos, dropped, cols = tm.read(EXAMPLE)
        self.assertEqual(len(videos), 10)
        self.assertEqual(dropped, 0)
        res = tm.analyse(videos, dropped, cols)
        self.assertEqual(res["total_views"], 120600)
        self.assertEqual(res["median"]["views"], 10650)
        self.assertEqual(res["top_views"][0]["name"], "Iced matcha at home: the 3 mistakes")
        self.assertEqual([v["name"] for v in res["breakouts"]], ["Iced matcha at home: the 3 mistakes"])
        self.assertEqual(len(res["weak"]), 3)
        self.assertEqual(res["weak"][0]["name"], "Our menu in 3 drinks")
        self.assertIn("first 2 seconds", res["weak"][0]["diagnosis"][0])
        self.assertEqual(res["formats"][0]["format"], "tutorial")
        self.assertEqual(res["skipped_metrics"], [])
        self.assertFalse(res["small_sample"])
        text = tm.render(res)
        self.assertIn("## By format", text)
        self.assertIn("2026-W46", text)

    def test_rates_are_exact(self):
        path = write_csv(["Video title", "Video views", "Likes", "Comments", "Shares", "Saves",
                          "Average watch time", "Duration", "New followers"],
                         [["a", "1000", "50", "10", "20", "20", "0:06", "0:12", "5"]])
        videos, _, _ = tm.read(path)
        v = tm.analyse(videos)["all"][0]
        self.assertAlmostEqual(v["engagement"], 0.1)
        self.assertAlmostEqual(v["share_rate"], 0.02)
        self.assertAlmostEqual(v["watch_share"], 0.5)
        self.assertAlmostEqual(v["follows_per_1k"], 5.0)

    def test_missing_columns_are_skipped_not_guessed(self):
        path = write_csv(["title", "views"], [["a", "100"], ["b", "200"]])
        videos, _, _ = tm.read(path)
        res = tm.analyse(videos)
        self.assertIn("share_rate", res["skipped_metrics"])
        self.assertIn("watch_share", res["skipped_metrics"])
        self.assertTrue(res["small_sample"])
        self.assertEqual(res["weak"], [])
        self.assertIsNone(res["all"][0]["engagement"])
        self.assertIn("Skipped (columns missing)", tm.render(res))

    def test_rows_without_views_are_dropped(self):
        path = write_csv(["title", "views"], [["a", "100"], ["b", ""], ["c", "0"]])
        videos, dropped, _ = tm.read(path)
        self.assertEqual(len(videos), 1)
        self.assertEqual(dropped, 2)

    def test_no_views_column_is_an_error(self):
        path = write_csv(["title", "likes"], [["a", "5"]])
        with self.assertRaises(tm.MetricsError):
            tm.read(path)

    def test_completion_as_percent_or_fraction(self):
        path = write_csv(["title", "views", "completion"], [["a", "10", "40"], ["b", "10", "0.4"]])
        videos, _, _ = tm.read(path)
        self.assertAlmostEqual(videos[0]["completion"], 0.4)
        self.assertAlmostEqual(videos[1]["completion"], 0.4)

    def test_cli_writes_report(self):
        out = os.path.join(tempfile.mkdtemp(), "sub", "report.md")
        self.assertEqual(tm.main([EXAMPLE, "--out", out]), 0)
        with open(out, encoding="utf-8") as fh:
            self.assertTrue(fh.read().startswith("# TikTok metrics"))


class Team(unittest.TestCase):
    def test_ten_employees(self):
        with open(os.path.join(SKILLS_DIR, "founder-tiktok", "team.md"), encoding="utf-8") as fh:
            text = fh.read()
        ids = re.findall(r"^## (E\d\d) ", text, re.M)
        self.assertEqual(ids, ["E%02d" % i for i in range(1, 11)])


if __name__ == "__main__":
    unittest.main()
