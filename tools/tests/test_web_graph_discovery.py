import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from web_graph_motion import event_window
from web_graph_discovery import collect


class DiscoveryTests(unittest.TestCase):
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
