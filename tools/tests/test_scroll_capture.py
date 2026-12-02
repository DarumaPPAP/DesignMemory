import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scroll_capture import traverse,coverage,capture_full_after_scroll


class FakePage:
    def __init__(self,height,viewport,blocked=False):
        self.height=height
        self.viewport=viewport
        self.y=0
        self.blocked=blocked

    def evaluate(self,script,arg=None):
        if script.startswith("() =>"):
            return {"y":self.y,"document_height":self.height,"width":20,"height":self.viewport}
        if not self.blocked:
            self.y=min(arg or 0,self.height-self.viewport)

    def wait_for_timeout(self,ms):
        pass


class ScrollTest(unittest.TestCase):
    def test_long_page_overlap_and_bottom(self):
        shots=[]
        traverse(FakePage(31,10),"mobile",lambda role,g:shots.append((role,g)))
        self.assertEqual([x[1]["y"] for x in shots],[0,8,16,21])
        self.assertEqual([x[0] for x in shots],["mobile","mobile-scroll-001","mobile-scroll-002","mobile-scroll-003"])

    def test_short_page_and_bounded_capture(self):
        shots=[]
        traverse(FakePage(10,10),"desktop",lambda role,g:shots.append(role))
        self.assertEqual(shots,["desktop"])
        with self.assertRaisesRegex(ValueError,"frame limit"):
            traverse(FakePage(100,10),"desktop",lambda role,g:None,max_frames=2)
        with self.assertRaisesRegex(ValueError,"did not advance"):
            traverse(FakePage(100,10,True),"desktop",lambda role,g:None)

    def test_different_document_heights_never_complete(self):
        assets=[{"role":"desktop","path":"a","viewport":{"width":20,"height":10}},
                {"role":"desktop-scroll-001","path":"b","viewport":{"width":20,"height":10}}]
        geometry={"a":{"y":0,"document_height":18},"b":{"y":8,"document_height":18}}
        self.assertEqual(coverage(assets,geometry)["desktop"]["state"],"complete")
        geometry["a"]["document_height"]=15
        self.assertEqual(coverage(assets,geometry)["desktop"]["state"],"partial")


    def test_full_page_after_traversal(self):
        p=FakePage(31,10)
        shots=[]
        bottom=traverse(p,"mobile",lambda role,g:shots.append((role,g)))
        self.assertEqual(bottom["y"],21)
        status=capture_full_after_scroll(p,"mobile",bottom,lambda role,g,full:shots.append((role,g,full)))
        self.assertEqual(status,"captured")
        self.assertEqual(shots[-1],("mobile-full",{"y":0,"document_height":31,"width":20,"height":10},True))
        self.assertEqual(p.y,0)

    def test_short_page_does_not_duplicate_full(self):
        p=FakePage(10,10)
        bottom=traverse(p,"desktop",lambda role,g:None)
        self.assertEqual(capture_full_after_scroll(p,"desktop",bottom,lambda *a:self.fail("duplicate screenshot")),
                         "viewport-equivalent")

    def test_full_page_budget_and_changed_geometry(self):
        p=FakePage(40000,10)
        bottom={"y":39990,"height":10,"document_height":40000,"width":20}
        with self.assertRaisesRegex(ValueError,"pixel/edge budget"):
            capture_full_after_scroll(p,"desktop",bottom,lambda *a:self.fail("oversized capture"))
        p=FakePage(31,10)
        bottom=traverse(p,"desktop",lambda role,g:None)
        p.height=32
        with self.assertRaisesRegex(ValueError,"geometry changed"):
            capture_full_after_scroll(p,"desktop",bottom,lambda *a:self.fail("unstable capture"))
        with self.assertRaisesRegex(ValueError,"completed traversal"):
            capture_full_after_scroll(p,"desktop",dict(bottom,y=0),lambda *a:self.fail("partial capture"))
