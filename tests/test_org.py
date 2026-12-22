import json
import os
import shutil
import tempfile
import unittest

from _load import load

org = load("founder-ceo", "org")


class Org(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.t = 1_000_000

    def tearDown(self):
        shutil.rmtree(self.d)

    def write(self, rel, when=None):
        path = os.path.join(self.d, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as fh:
            fh.write("x\n")
        self.t += 10
        stamp = self.t if when is None else when
        os.utime(path, (stamp, stamp))

    def dept(self, name):
        return dict((d[0], d[1]) for d in org.DEPARTMENTS)[name]

    def states(self):
        return {r["department"]: r["state"] for r in org.survey(self.d)}

    def test_empty_folder_asks_for_the_charter(self):
        nxt = org.next_wave(org.survey(self.d), self.d)
        self.assertEqual(nxt["step"], "charter")
        self.assertEqual(nxt["write"], ["founder/ceo/charter.md", "founder/idea.md"])

    def test_no_idea_points_to_founder_ideas_then_the_pick(self):
        self.write("ceo/charter.md")
        self.assertEqual(org.next_wave(org.survey(self.d), self.d),
                         {"step": "ideas", "write": ["founder/idea.md"], "departments": []})
        self.write("ideas/shortlist.md")
        self.assertEqual(org.next_wave(org.survey(self.d), self.d)["step"], "pick")
        self.assertIn("founder picks", org.render(org.report(self.d)))

    def test_first_wave_is_board_and_competitors(self):
        self.write("ceo/charter.md")
        self.write("idea.md")
        nxt = org.next_wave(org.survey(self.d), self.d)
        self.assertEqual(nxt, {"step": "run", "write": [], "departments": ["board", "competitors"]})
        self.assertEqual(self.states()["consumer"], "waiting")

    def test_departments_are_in_dependency_order(self):
        seen = set()
        for name, _, after, how in org.DEPARTMENTS:
            self.assertTrue(set(after) <= seen, name)
            self.assertIn(how, ("main", "delegate"))
            seen.add(name)

    def test_main_departments_are_the_ones_that_start_sub_agents(self):
        main = sorted(d[0] for d in org.DEPARTMENTS if d[3] == "main")
        self.assertEqual(main, ["board", "consumer", "offer", "plan"])

    def test_waves_run_in_pack_order(self):
        self.write("ceo/charter.md")
        self.write("idea.md")
        waves = []
        for _ in range(20):
            nxt = org.next_wave(org.survey(self.d), self.d)
            if nxt["step"] != "run":
                break
            waves.append(nxt["departments"])
            for d in nxt["departments"]:
                self.write(self.dept(d))
        self.assertEqual(waves, [["board", "competitors"], ["consumer"], ["pricing"], ["offer"], ["cfo"],
                                 ["marketing", "ops"], ["brand"], ["launch"], ["plan"]])
        self.assertEqual(org.next_wave(org.survey(self.d), self.d)["step"], "finished")

    def test_a_rerun_upstream_marks_downstream_redo_then_stale(self):
        for name, out, _, _ in org.DEPARTMENTS:
            self.write(out)
        self.assertTrue(all(s == "done" for s in self.states().values()))
        self.write(self.dept("offer"))  # the offer ran again
        s = self.states()
        self.assertEqual(s["pricing"], "done")
        self.assertEqual(s["offer"], "done")
        self.assertEqual(s["cfo"], "redo")
        self.assertEqual(s["ops"], "stale")
        self.assertEqual(s["plan"], "stale")
        self.assertEqual(org.next_wave(org.survey(self.d))["departments"], ["cfo"])

    def test_the_offer_retest_does_not_send_pricing_back(self):
        for name, out, _, _ in org.DEPARTMENTS:
            if name in ("offer", "cfo"):
                break
            self.write(out)
        self.write(self.dept("consumer"))  # the offer re-tests its pitch on the panel
        self.write(self.dept("offer"))     # and finishes after it
        s = self.states()
        self.assertEqual((s["pricing"], s["offer"], s["cfo"]), ("done", "done", "ready"))
        self.write(self.dept("consumer"))  # a panel rerun after the offer still counts
        s = self.states()
        self.assertEqual((s["pricing"], s["offer"]), ("redo", "stale"))

    def test_status_page(self):
        self.write("ceo/charter.md")
        self.write("idea.md")
        with open(os.path.join(self.d, "idea.md"), "w") as fh:
            fh.write("# Moss <Matcha>\n")
        self.write("board.md")
        with open(os.path.join(self.d, "ceo", "decisions.md"), "w") as fh:
            fh.write("# Decisions log\n\n"
                     "- 2026-12-20 | gate: board | Continue | by: CEO | why: no PASS\n"
                     "- 2026-12-20 | gate: cfo | Raise cash or cut costs | by: pending founder | why: cash < need\n")
        page = org.render_html(org.report(self.d), refresh=30, running=["competitors"])
        self.assertIn("Moss &lt;Matcha&gt;", page)  # escaped
        self.assertIn('content="30"', page)
        self.assertIn("1<small>of 11 departments done", page)
        self.assertIn("Running: competitors", page)
        self.assertIn("Raise cash or cut costs", page.split("Waiting for the founder")[1].split("Decisions made")[0])
        self.assertIn("no PASS", page.split("Decisions made")[1])
        self.assertIn('href="../board.md"', page)
        self.assertEqual([d["by"] for d in org.decisions(self.d)], ["CEO", "pending founder"])
        # the CFO card carries the founder's open decision, as a badge in the tree and the flow
        self.assertIn("1 for the founder", page)
        self.assertIn('class="branches"', page)
        self.assertIn("<svg class=\"flow\"", page)

    def test_status_page_in_japanese(self):
        self.write("ceo/charter.md")
        self.write("idea.md")
        self.write("board.md")
        with open(os.path.join(self.d, "ceo", "decisions.md"), "w") as fh:
            fh.write("- 2026-12-20 | gate: cfo | 資金を増やすか固定費を下げる | by: pending founder | why: 資金不足\n"
                     "- 2026-12-20 | charter | サンプルで実行 | by: founder | why: 依頼\n")
        page = org.render_html(org.report(self.d), running=["competitors"], lang="ja")
        self.assertIn('<html lang="ja">', page)
        for text in ("組織図", "仕事の流れ", "創業者の判断待ち", "決定の記録", "実行中: 競合調査", "取締役会",
                     "関門: CFO（財務）", "判断待ち 1 件", "決定者 創業者", "指示書", "段階 6", "並列"):
            self.assertIn(text, page)
        self.assertNotIn("Waiting for the founder", page)

    def test_render_and_json(self):
        self.write("ceo/charter.md")
        self.write("idea.md")
        self.write("board.md")
        text = org.render(org.report(self.d))
        self.assertIn("1 of 11 departments done", text)
        self.assertIn("Next wave: competitors (delegate)", text)
        rep = json.loads(json.dumps(org.report(self.d)))
        self.assertEqual(rep["departments"][0]["output"], "founder/board.md")


if __name__ == "__main__":
    unittest.main()
