import sys
import unittest
from pathlib import Path
from PIL import Image, ImageChops
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from markdown_format import run_capture_state, representative_names
from visual_layout import rail_slots, diagrams, map_preview, preview_box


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

    def test_preview_recipe4_keeps_coordinates_and_readable_labels(self):
        source=Image.new("RGB",(390,4732),"white")
        regions=[{"box":[0,0,390,100],"kind":"heading"},
                 {"box":[1,2000,389,4000],"kind":"content"},
                 {"box":[389,4731,390,4732],"kind":"action"}]
        preview=map_preview(source)
        self.assertEqual(preview.size,(131,1600))
        self.assertEqual(preview_box(regions[-1]["box"],source.size,preview.size),[130,1599,131,1600])
        layout,wire=diagrams(source,regions,4)
        self.assertLess(layout.height,source.height)
        self.assertEqual(layout.size,wire.size)
        self.assertGreaterEqual(layout.width-preview.width,56)
        self.assertEqual(regions[1]["box"],[1,2000,389,4000])
        self.assertEqual(diagrams(source,regions,3)[0].height,4732)

    def test_dense_rail(self):
        slots=rail_slots([{"box":[0,98,10,100]} for _ in range(24)],436,14,18,2)
        self.assertGreaterEqual(slots[0],2)
        self.assertLessEqual(slots[-1]+14,434)
        self.assertTrue(all(b-a>=18 for a,b in zip(slots,slots[1:])))
