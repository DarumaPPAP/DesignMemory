import os
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from web_explore import diff, changed_pixels
from PIL import Image


class ExplorerUnitTests(unittest.TestCase):
    def test_semantic_diff(self):
        self.assertEqual(diff({"a":[1],"b":[2]}, {"a":[1],"b":[3],"c":[4]}), ["b","c"])

    def test_canvas_pixel_difference(self):
        a=Image.new("RGB",(10,10),"black")
        b=a.copy()
        b.putpixel((1,1),(255,0,0))
        self.assertAlmostEqual(changed_pixels(a,b),0.01)
        self.assertEqual(changed_pixels(a,a),0)


@unittest.skipUnless(os.environ.get("DESIGNMEMORY_EXPLORE_TESTS")=="1", "browser fixture opt-in")
class ExplorerBrowserTests(unittest.TestCase):
    def test_devices(self):
        from cdp_explorer_fixture import run
        for device in ("pc","mobile"):
            with self.subTest(device=device):
                result=run(device)
                self.assertEqual(result["evaluation"]["status"],"PASS",result["evaluation"])
                self.assertGreater(result["discovery"]["idless_semantic_rows"],0)
                self.assertEqual(result["discovery"]["idless_unresolved"],0)
                self.assertTrue(result["evaluation"]["challenge_pass"])
