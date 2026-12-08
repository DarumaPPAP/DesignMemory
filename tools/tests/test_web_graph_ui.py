import sys
import unittest
from pathlib import Path

from PIL import Image

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from web_graph_scroll_transition import navigation_kind
from web_graph_visual import compare


class ScrollEvidenceTests(unittest.TestCase):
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
