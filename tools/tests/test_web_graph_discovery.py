import sys
import unittest
import tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from web_graph_motion import event_window
from web_graph_discovery import collect, write_log


class DiscoveryTests(unittest.TestCase):
    def test_handoff_exposes_unverified_and_unattempted_work(self):
        graph={"device":"pc","nodes":[{"ui_observations":[{"status":"protected_control"}],
                                      "ui_observation_omissions":["cross_origin_or_opaque_frame"]}],
               "edges":[{"status":"unverified"}],"unexpanded":[{"remaining":2}],
               "expanded_scan":{"scroll_status":"blocked"},"active_motion":True}
        with tempfile.TemporaryDirectory() as tmp:
            output=Path(tmp)
            (output/"graph.json").write_text("{}")
            write_log(graph,output)
            markdown=(output/"design-discovery-log.md").read_text()
        for text in ("未確定操作 1件","未実行操作 2件","候補 1件","観測省略 1件",
                     "graph.json#/expanded_scan","graph.json#/unexpanded_motion","サイト全体のカバレッジは未判定"):
            self.assertIn(text,markdown)

    def test_handoff_exposes_startup_block(self):
        with tempfile.TemporaryDirectory() as tmp:
            output=Path(tmp)
            (output/"graph.json").write_text("{}")
            write_log({"device":"mobile","initial_error":"root readiness timeout"},output)
            self.assertIn("graph.json#/initial_error",(output/"design-discovery-log.md").read_text())

    def graph(self):
        norm=lambda v:{"id":"footer_link","canonical_hash":"canonical","href_hash":v}
        return {"device":"pc","root":"s0","nodes":[{"id":"s0","normalizations":[norm("a")]}],
                "edges":[{"from":"s0","to":None,"status":"unverified","action":{"target":"button"},
                          "source_normalizations":[norm("b")],"state_difference":{"added":[]}}]}

    def test_variant_and_engineering_independent(self):
        data=collect(self.graph())
        variant=next(x for x in data if x["phenomenon"]=="normalized_link_variant")
        issue=next(x for x in data if x["phenomenon"]=="state_replay_difference")
        self.assertEqual(variant["discovery"],"candidate")
        self.assertEqual({e["detail"]["href_hash"] for e in variant["evidence"]},{"a","b"})
        self.assertEqual(issue["engineering"],"issue")
        self.assertEqual(issue["discovery"],"undetermined")
        self.assertTrue(all(x["disposition"]=="pending_plan_review" for x in data))
        self.assertIn("selection algorithm",variant["unknown"])

    def test_single_variant_not_discovery(self):
        g=self.graph()
        g["edges"]=[]
        self.assertEqual(collect(g),[])

    def test_event_window_indexes(self):
        events=[{"event":"Animation.animationStarted"},{"event":"Network.loadingFinished"},
                {"event":"Animation.animationStarted"},{"event":"Animation.animationStarted"}]
        self.assertEqual(event_window(events,1,3)["animation_event_indexes"],[2])
        self.assertEqual(event_window(events,1,2)["status"],"no_animation_event_observed")
