import json
import os
import shutil
import tempfile
import time
import unittest

from _load import load

meetings = load("founder-ceo", "meetings")
org = load("founder-ceo", "org")


class Meetings(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.t = time.time() - 1000

    def tearDown(self):
        shutil.rmtree(self.d)

    def write(self, rel, text="x", at=0):
        path = os.path.join(self.d, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text if isinstance(text, str) else json.dumps(text))
        os.utime(path, (self.t + at, self.t + at))

    def states(self, m):
        return [(s["name"], s["state"]) for s in m["steps"]]

    def test_nothing_started(self):
        self.assertEqual(meetings.meetings(self.d), [])

    def test_board_members_run_side_by_side(self):
        self.write("board/brief.md")
        m = meetings.board(self.d)
        self.assertEqual(self.states(m), [("brief", "done"), ("product", "running"), ("offers", "running"),
                                          ("monopoly", "running"), ("chair", "waiting")])
        self.write("board/product.md", "# Product lens\nScore: 6/10 | Vote: FUND IF\n", at=10)
        m = meetings.board(self.d)
        self.assertEqual(m["steps"][1]["note"], "6/10, FUND IF")
        self.assertEqual((m["state"], m["done"], m["of"]), ("running", 2, 5))
        for lens in ("offers", "monopoly"):
            self.write("board/%s.md" % lens, at=10)
        self.assertEqual(meetings.board(self.d)["steps"][-1]["state"], "running")
        self.write("board.md", at=20)
        self.assertEqual(meetings.board(self.d)["state"], "done")

    def test_a_memo_from_before_the_brief_is_an_earlier_round(self):
        self.write("board/product.md", at=0)
        self.write("board/brief.md", at=10)
        self.assertEqual(self.states(meetings.board(self.d))[1:3], [("product", "stale"), ("offers", "running")])

    def test_panel_counts_answers_and_buyers(self):
        self.write("panel/panel.json", {"n": 4})
        self.write("panel/answers/P001.json", {"buys": True}, at=10)
        self.write("panel/answers/P002.json", {"buys": False}, at=10)
        self.write("panel/answers/P003.json", {"buys": True}, at=-50)  # from an earlier round
        m = meetings.panel(self.d)
        ans = m["steps"][1]
        self.assertEqual((ans["state"], ans["note"], ans["buys"]), ("running", "2/4", 1))
        self.assertEqual(m["steps"][2]["state"], "waiting")
        for i in (3, 4):
            self.write("panel/answers/P00%d.json" % i, {"buys": True}, at=20)
        self.assertEqual(self.states(meetings.panel(self.d))[1:], [("answers", "done"), ("tally", "running")])
        self.write("panel/results.json", {}, at=30)
        self.assertEqual(meetings.panel(self.d)["state"], "done")

    def test_ideas_meeting(self):
        self.write("ideas/brief.md")
        self.write("ideas/scout-problems.json", {"ideas": [{}, {}]}, at=10)
        m = meetings.ideas(self.d)
        scouts = [s for s in m["steps"] if s["key"] == "scout"]
        self.assertEqual([(s["name"], s["state"], s["note"]) for s in scouts[:2]],
                         [("problems", "done", "2"), ("edge", "running", "")])
        self.write("ideas/scout-edge2.json", {"ideas": [{}]}, at=10)  # an extra round keeps its own row
        self.assertIn("edge2", [s["name"] for s in meetings.ideas(self.d)["steps"]])
        for lens in ("edge", "adjacent", "shifts", "proven-elsewhere"):
            self.write("ideas/scout-%s.json" % lens, {"ideas": [{}]}, at=10)
        self.write("ideas/ideas.json", {"ideas": [{"scores": {"pain": 3}}, {}, {}]}, at=20)
        scr = [s for s in meetings.ideas(self.d)["steps"] if s["key"] == "screener"][0]
        self.assertEqual((scr["state"], scr["note"]), ("running", "1/3"))
        self.write("ideas/ideas.json", {"ideas": [{"scores": {"pain": 3}}]}, at=20)
        self.write("ideas/shortlist.md", at=30)
        self.assertEqual(self.states(meetings.ideas(self.d))[-2:], [("rank", "done"), ("pick", "running")])
        self.write("idea.md", at=40)
        self.assertEqual(meetings.ideas(self.d)["state"], "done")

    def test_status_page_shows_meetings_and_marks_the_department_running(self):
        self.write("ceo/charter.md")
        self.write("idea.md")
        self.write("board/brief.md", at=10)
        self.write("board/product.md", "Score: 6/10 | Vote: FUND IF\n", at=20)
        page = org.render_html(org.report(self.d), lang="ja")
        for part in ("会議の様子", "取締役会", "役員 (3)", "プロダクト担当", "6/10, FUND IF", "議長のまとめ", "進行中",
                     "実行中: 取締役会"):
            self.assertIn(part, page)
        self.write("board.md", at=30)  # the meeting is over
        self.assertNotIn("実行中: 取締役会", org.render_html(org.report(self.d), lang="ja"))

    def test_results_and_links(self):
        self.write("ceo/charter.md")
        self.write("idea.md", "# Moss Matcha Bar\n")
        self.write("board/brief.md", at=10)
        for lens in ("product", "offers", "monopoly"):
            self.write("board/%s.md" % lens, "Score: 5/10 | Vote: FUND IF\n", at=20)
        self.write("board.md", "# The board\n\n## The vote\n\n3 FUND IF, 0 FUND, 0 PASS.\n", at=30)
        self.write("panel/panel.json", {"n": 2}, at=40)
        self.write("panel/answers/P001.json", {"buys": True}, at=50)
        self.write("panel/answers/P002.json", {"buys": False}, at=50)
        self.write("panel/results.json", {"buys": 1, "answered": 2}, at=60)
        self.write("panel/results.md", at=60)
        res = {m["key"]: m.get("result") for m in meetings.meetings(self.d)}
        self.assertEqual(res["board"]["text"], "3 FUND IF, 0 FUND, 0 PASS.")
        self.assertEqual((res["consumer"]["buys"], res["consumer"]["of"]), (1, 2))
        page = org.render_html(org.report(self.d), lang="ja")
        for part in ("3 FUND IF, 0 FUND, 0 PASS.", "2人中1人が買う（50%）", "結果を開く", 'href="../board.md"',
                     'href="../board/product.md"', 'href="../panel/results.md"', 'href="../panel/answers"'):
            self.assertIn(part, page)

    def test_ideas_result_is_the_top_idea_then_the_pick(self):
        self.write("ideas/brief.md")
        self.write("ideas/ideas.json", {"ideas": [{"scores": {"pain": 3}}]}, at=10)
        self.write("ideas/shortlist.md", "# Shortlist\n\n### 1. Tool rental shed (63.3)\n", at=20)
        r = meetings.ideas(self.d)["result"]
        self.assertEqual((r["kind"], r["text"]), ("top", "Tool rental shed (63.3)"))
        self.write("idea.md", "# Tool rental shed\n", at=30)
        r = meetings.ideas(self.d)["result"]
        self.assertEqual((r["kind"], r["text"]), ("pick", "Tool rental shed"))
        self.write("ceo/charter.md")
        self.assertIn("Picked: Tool rental shed", org.render_html(org.report(self.d)))

    def test_no_meetings_no_section(self):
        self.write("ceo/charter.md")
        self.write("idea.md")
        self.assertNotIn("Meetings", org.render_html(org.report(self.d)))

    def test_watch_rewrites_the_page(self):
        self.write("ceo/charter.md")
        self.write("idea.md")
        path = os.path.join(self.d, "ceo", "status.html")
        self.assertEqual(org.watch(self.d, path, 0, 5, rounds=2), 0)
        with open(path, encoding="utf-8") as fh:
            self.assertIn('content="5"', fh.read())
        self.assertFalse(os.path.exists(path + ".tmp"))
        with self.assertRaises(SystemExit):
            org.main(["--dir", self.d, "--watch", "5"])  # needs --html


if __name__ == "__main__":
    unittest.main()
