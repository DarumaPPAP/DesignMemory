import sys
import unittest
from pathlib import Path
from PIL import Image, ImageChops
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from markdown_format import run_capture_state, representative_names
from visual_layout import rail_slots, diagrams


class NavigationQualityTest(unittest.TestCase):
    def test_capture_states(self):
        resource={"latest_capture":["a"],"capture_reviews":{"a":{}}}
        run=lambda *paths:{"evidence":[{"path":p} for p in paths]}
        self.assertEqual(run_capture_state(run("a"),resource),"current")
        self.assertEqual(run_capture_state(run("a","b"),resource),"mixed")
        self.assertEqual(run_capture_state(run("b"),resource),"historical")
        self.assertEqual(run_capture_state(run("a"),{}),"unknown")

    def test_specific_names(self):
        records=[{"state":"current","names":["Header","Profile"]},
                 {"state":"current","names":["Header","Accordion"]},
                 {"state":"historical","names":["Old popup"]}]
        self.assertEqual(representative_names(records,2),["Profile","Accordion"])

    def test_distributed_rail(self):
        regions=[{"box":[5,10,100,40],"kind":"content"},
                 {"box":[5,1800,100,1900],"kind":"content"}]
        slots=rail_slots(regions,2000,14,18,2)
        self.assertGreater(slots[1],1750)
        self.assertLess(slots[0],50)
        source=Image.new("RGB",(120,2000),"white")
        old=diagrams(source,regions)[1]
        new=diagrams(source,regions,3)[1]
        self.assertEqual(old.size,new.size)
        self.assertIsNotNone(ImageChops.difference(old,new).getbbox())
        self.assertIsNone(ImageChops.difference(old,diagrams(source,regions,2)[1]).getbbox())

    def test_dense_rail(self):
        slots=rail_slots([{"box":[0,98,10,100]} for _ in range(24)],436,14,18,2)
        self.assertGreaterEqual(slots[0],2)
        self.assertLessEqual(slots[-1]+14,434)
        self.assertTrue(all(b-a>=18 for a,b in zip(slots,slots[1:])))
