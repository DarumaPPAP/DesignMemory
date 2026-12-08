import sys
import unittest
from pathlib import Path
from unittest.mock import Mock,patch

from PIL import Image

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from web_graph_scroll_transition import navigation_kind
from web_graph_visual import compare
from web_graph_readiness import ExplorationReadinessTimeout, wait_exploration_ready
from web_state_graph import destination_matches


class ScrollEvidenceTests(unittest.TestCase):
    def test_exact_scope_for_observed_destination_aliases(self):
        url="https://fixture.invalid/guide"
        policy={"destination_aliases":{url+".html":url}}
        self.assertTrue(destination_matches(url+".html",url,policy))
        self.assertFalse(destination_matches(url+".html?x=1",url,policy))
        self.assertFalse(destination_matches(url+".html#unknown",url,policy))
        self.assertFalse(destination_matches(url+"-other.html",url,policy))

    def test_navigation_scope_and_event_type(self):
        url="https://fixture.invalid/"
        frame="main"
        fragment={"event":"Page.navigatedWithinDocument","frame_id":frame,"navigation_type":"fragment"}
        history={**fragment,"navigation_type":"historyApi"}
        document={"event":"Page.frameNavigated","main_frame":True}
        cases=[
            (url+"#next",[fragment],True,"fragment"),
            (url+"next",[history],True,"history_api"),
            (url+"next",[document],True,"same_origin_document"),
            (url+"next",[history],False,"outside_allowed_scope"),
            ("https://outside.invalid/",[document],False,"external_origin"),
            (url+"next",[{**history,"frame_id":"child"}],True,"unconfirmed_navigation"),
            (url,[],True,"none"),
        ]
        for destination,events,allowed,expected in cases:
            with self.subTest(expected=expected):
                self.assertEqual(navigation_kind(url,destination,events,frame,allowed),expected)

    def test_visual_comparison_separates_idle_region(self):
        idle1=Image.new("RGB",(2,1))
        idle2=idle1.copy()
        idle2.putpixel((0,0),(150,0,0))
        after=idle1.copy()
        after.putpixel((1,0),(0,150,0))
        result=compare((idle1,0),(idle2,0),(after,0))
        self.assertEqual(result["pixel_counts"],{"idle":1,"post_input":2,"overlap":1,"outside_idle":1})
        self.assertFalse(result["source_images_saved"])


class ReadinessBatchTests(unittest.TestCase):
    def run_batch(self,elapsed,readings):
        page=Mock(url="https://fixture.invalid/")
        observations=[{"geometry":{},"ready":True,"same_url":True,"browser_batch_elapsed_ms":v}
                      for v in readings]
        with (patch("web_graph_readiness.browser_batch",return_value=observations),
              patch("web_graph_readiness.quality",return_value=(None,None,None)),
              patch("web_graph_readiness.time.monotonic",side_effect=[0,elapsed,9])):
            return wait_exploration_ready(page,{},page.url,lambda url:url,
                                          notices=Mock(),batch=True)

    def test_preserves_readiness_interval_and_count(self):
        self.assertTrue(self.run_batch(2,[0,501,1002])["batch_used"])
        with self.assertRaises(ExplorationReadinessTimeout):
            self.run_batch(2,[0,499,1000])
        with self.assertRaises(ExplorationReadinessTimeout):
            self.run_batch(2,[0,501])

    def test_eligible_samples_outside_deadline_do_not_approve(self):
        with self.assertRaises(ExplorationReadinessTimeout):
            self.run_batch(9,[0,501,1002])
