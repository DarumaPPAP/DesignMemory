import io
import os
import sys
import unittest
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from capture_quality import (VIEWPORT, context_options, geometry_issue, known_blocker,
                             checked_png, wait_ready, reject_cookies, probe, check_after_capture,
                             NoticeSession, cookie_action, full_page_conflicts)
from scroll_capture import traverse, CaptureGeometryChanged, measure
from capture_composition import compose, digest


def png(size):
    out=io.BytesIO()
    Image.new("RGB",size,"white").save(out,format="PNG")
    return out.getvalue()


class CaptureQualityTest(unittest.TestCase):
    def test_actual_png_dimensions(self):
        g={"width":390,"height":844,"y":0,"document_height":1433}
        checked_png(png((390,844)),"mobile",g,20*1024*1024)
        checked_png(png((390,1433)),"mobile-full",g,20*1024*1024)
        with self.assertRaisesRegex(ValueError,"PNG size differs"):
            checked_png(png((1280,1433)),"mobile-full",g,20*1024*1024)
        with self.assertRaisesRegex(ValueError,"size limit"):
            checked_png(png((390,844)),"mobile",g,1)
        with self.assertRaises(Exception):
            checked_png(b"not an image","mobile",g,1024)

    def test_full_page_conflict_gate(self):
        from PIL import ImageDraw
        full=Image.new("RGB",(390,1688),"white")
        detail=Image.new("RGB",(390,844),"white")
        ImageDraw.Draw(detail).rectangle((40,130,350,680),fill="black")
        def encode(im):
            out=io.BytesIO()
            im.save(out,format="PNG")
            return out.getvalue()
        self.assertEqual(full_page_conflicts(encode(full),[("mobile-scroll-001",844,encode(detail))]),["mobile-scroll-001"])
        full.paste(detail,(0,844))
        self.assertEqual(full_page_conflicts(encode(full),[("mobile-scroll-001",844,encode(detail))]),[])
        ImageDraw.Draw(detail).rectangle((0,0,389,50),fill="red")
        self.assertEqual(full_page_conflicts(encode(full),[("mobile-scroll-001",844,encode(detail))]),[])
        with self.assertRaisesRegex(ValueError,"geometry"):
            full_page_conflicts(encode(full),[("mobile-scroll-001",900,encode(detail))])

    def test_width_and_scale(self):
        expected=VIEWPORT["mobile"]
        s={"geometry":{"width":390,"height":844},"documentWidth":1280,
           "visualWidth":390,"scale":1,"scrollX":0}
        self.assertIn("horizontal overflow",geometry_issue(s,expected))
        s["documentWidth"]=390
        self.assertIsNone(geometry_issue(s,expected))
        s["scale"]=0.5
        self.assertIn("scale",geometry_issue(s,expected))

    def test_cookie_gate(self):
        self.assertIn("OK",known_blocker({"cookie":True,"controls":["OK"],"modal":False}))
        self.assertIsNone(known_blocker({"cookie":False,"controls":[],"modal":False}))

    def test_document_change_does_not_mix_generations(self):
        class Page:
            def __init__(self):
                self.y=0
                self.h=18
            def evaluate(self,script,arg=None):
                if script.startswith("() =>"):
                    return {"width":20,"height":10,"document_height":self.h,"y":self.y}
                self.y=min(arg or 0,self.h-10)
            def wait_for_timeout(self,ms):
                pass
        page=Page()
        shots=[]
        def ready(p):
            if shots:
                p.h=25
            return measure(p)
        with self.assertRaisesRegex(CaptureGeometryChanged,"restart"):
            traverse(page,"desktop",lambda r,g:shots.append(r),settle_fn=ready)
        self.assertEqual(shots,["desktop"])


@unittest.skipUnless(os.environ.get("DESIGNMEMORY_BROWSER_TESTS")=="1","browser fixture opt-in")
class BrowserCaptureQualityTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from playwright.sync_api import sync_playwright
        cls.p=sync_playwright().start()
        cls.browser=cls.p.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.p.stop()

    def setUp(self):
        self.ctx=self.browser.new_context(**context_options(self.p,"mobile"))
        self.addCleanup(self.ctx.close)
        self.page=self.ctx.new_page()

    def content(self,body):
        self.page.set_content('<meta name="viewport" content="width=device-width, initial-scale=1"><style>body{margin:0}</style>'+body)

    def ready(self,**kwargs):
        return wait_ready(self.page,VIEWPORT["mobile"],"about:blank",lambda x:x,timeout=8,**kwargs)

    def test_native_full_page_does_not_represent_scroll_state(self):
        self.content('<main style="height:1688px;background:white"><div id="subject" style="position:absolute;top:1000px;left:30px;width:330px;height:500px;background:black;visibility:hidden"></div></main><script>addEventListener("scroll",()=>{document.querySelector("#subject").style.visibility=scrollY>400?"visible":"hidden"})</script>')
        self.page.evaluate("window.scrollTo(0,844)")
        self.page.wait_for_timeout(200)
        detail=self.page.screenshot(scale="css")
        self.page.evaluate("window.scrollTo(0,0)")
        self.page.wait_for_timeout(200)
        full=self.page.screenshot(full_page=True,scale="css")
        self.assertEqual(full_page_conflicts(full,[("mobile-scroll-001",844,detail)]),["mobile-scroll-001"])

    def test_composition_preserves_scroll_dependent_subject(self):
        self.content('<main style="height:1500px;background:white"><div id="subject" style="position:absolute;top:1000px;left:30px;width:330px;height:400px;background:black;visibility:hidden"></div></main><script>addEventListener("scroll",()=>{document.querySelector("#subject").style.visibility=scrollY>400?"visible":"hidden"})</script>')
        frames=[]
        def emit(role,g):
            self.page.wait_for_timeout(200)
            data=self.page.screenshot(scale="css")
            frames.append({"role":role,"viewport":{"width":g["width"],"height":g["height"]},
                           "scroll":{"y":g["y"],"document_height":g["document_height"]},
                           "sha256":digest(data),"data":data})
        traverse(self.page,"mobile",emit)
        canvas,cuts=compose(frames,lambda a:a["data"])
        self.assertEqual(canvas.size,(390,1500))
        self.assertEqual(canvas.getpixel((100,1200)),(0,0,0))
        self.assertTrue(cuts)

    def test_actual_mobile_profile_and_delayed_loader(self):
        self.content('<div id="loading">NOW LOADING</div><main hidden>Ready</main><script>setTimeout(()=>{document.querySelector("#loading").remove();document.querySelector("main").hidden=false},1800)</script>')
        self.assertIn("Mobile",self.page.evaluate("navigator.userAgent"))
        g=self.ready(initial=True,ready_selector="main",loading_selector="#loading")
        self.assertEqual((g["width"],g["height"]),(390,844))
        self.assertFalse(probe(self.page)["loader"])
        checked_png(self.page.screenshot(scale="css"),"mobile",g,20*1024*1024)

    def test_cookie_reject_click_only_explicit_choice(self):
        self.content('<main>Normal</main><div style="position:fixed;bottom:0">Cookie consent <button onclick="this.parentElement.remove()">Reject all</button><button>OK</button></div>')
        self.assertTrue(probe(self.page)["cookie"])
        self.assertTrue(reject_cookies(self.page))
        self.assertFalse(probe(self.page)["cookie"])
        self.ready()
        self.content('<main>Normal</main><div style="position:fixed;bottom:0">Cookie consent <button onclick="this.parentElement.remove()">OK</button></div>')
        self.assertFalse(reject_cookies(self.page))
        self.assertTrue(probe(self.page)["cookie"])
        with self.assertRaisesRegex(ValueError,"cookie notice unresolved"):
            wait_ready(self.page,VIEWPORT["mobile"],"about:blank",lambda x:x,timeout=1,notices=NoticeSession("reject"))

    def test_default_auto_cookie_ok_and_preference(self):
        self.content('<main>Normal</main><div style="position:fixed;bottom:0">Cookie consent <button onclick="this.parentElement.remove()">OK</button></div>')
        session=NoticeSession()
        self.ready(notices=session)
        self.assertEqual(session.cookie,"accepted")
        self.assertFalse(probe(self.page)["cookie"])
        self.content('<main>Normal</main><div style="position:fixed;bottom:0">Cookie consent <button onclick="this.parentElement.remove()">Necessary only</button><button onclick="this.parentElement.remove()">OK</button></div>')
        session=NoticeSession()
        self.ready(notices=session)
        self.assertEqual(session.cookie,"necessary-only")
        self.content('<main>Normal</main><div style="position:fixed;bottom:0">Cookie consent <button>Reject all</button><button onclick="this.parentElement.remove()">OK</button></div>')
        self.assertEqual(cookie_action(self.page,"auto",allow_accept=True),"rejected")
        self.assertTrue(probe(self.page)["cookie"])

    def test_reject_or_ok_only_acknowledges_a_single_cookie_choice(self):
        for controls,expected in (
            ('<button>Accept all</button>',None),
            ('<button>Settings</button><button>OK</button>',None),
            ('<a href="#settings">Manage cookies</a><button>OK</button>',None),
            ('<input type="checkbox"><button>OK</button>',None),
            ('<button disabled>Reject all</button><button>OK</button>',None),
            ('<button>Necessary only</button><button>OK</button>',"necessary-only"),
            ('<button>Reject all</button><button>OK</button>',"rejected"),
            ('<a href="/privacy">詳細確認</a><button>OK</button>',"accepted"),
        ):
            with self.subTest(controls=controls):
                self.content('<div style="position:fixed;bottom:0">Cookie consent '+controls+'</div>')
                self.assertEqual(cookie_action(self.page,"reject-or-ok",allow_accept=True),expected)

    def test_auto_cookie_does_not_click_protected_or_ambiguous_controls(self):
        for notice in (
            '<div role="dialog" style="position:fixed;bottom:0">Cookie consent and terms of service <button onclick="this.parentElement.remove()">OK</button></div>',
            '<div role="dialog" style="position:fixed;bottom:0">ログイン <button onclick="this.parentElement.remove()">OK</button></div>',
            '<div style="position:fixed;bottom:0">Cookie consent <button onclick="this.parentElement.remove()">OK</button><button>OK</button></div>',
            '<div style="position:fixed;bottom:0">Cookie consent <button disabled>Reject all</button><button onclick="this.parentElement.remove()">OK</button></div>',
        ):
            with self.subTest(notice=notice):
                self.content('<main>Normal</main>'+notice)
                self.assertIsNone(cookie_action(self.page,"auto",allow_accept=True))
                self.assertTrue(self.page.get_by_role("button",name="OK",exact=True).first.is_visible())
        self.content('<main>Normal</main><div style="position:fixed;bottom:0">Cookie consent <button onclick="this.parentElement.remove()">OK</button></div>')
        self.assertIsNone(cookie_action(self.page,"manual",allow_accept=True))
        self.assertTrue(probe(self.page)["cookie"])

    def test_reject_choice_after_eight_other_controls(self):
        extras="".join(f'<button>Details {i}</button>' for i in range(9))
        self.content('<main>Normal</main><div style="position:fixed;bottom:0">Cookie consent <button onclick="this.parentElement.remove()">OK</button>'+extras+'<button onclick="this.parentElement.remove()">Reject all</button></div>')
        self.assertEqual(cookie_action(self.page,"auto",allow_accept=True),"rejected")
        self.assertFalse(probe(self.page)["cookie"])

    def test_nested_cookie_cannot_override_protected_dialog(self):
        self.content('<main>Normal</main><div role="dialog" style="position:fixed;bottom:0">Terms of service <div style="position:absolute;bottom:0">Cookie consent <button onclick="this.parentElement.remove()">OK</button></div></div>')
        self.assertIsNone(cookie_action(self.page,"auto",allow_accept=True))
        self.assertTrue(self.page.get_by_role("button",name="OK",exact=True).is_visible())
        self.assertTrue(probe(self.page)["modal"])

    def test_auto_dismiss_only_nonessential_promotion(self):
        self.content('<main>Normal</main><div role="dialog" style="position:fixed;bottom:0">キャンペーン <button onclick="this.parentElement.remove()">閉じる</button></div>')
        session=NoticeSession()
        self.ready(notices=session)
        self.assertTrue(session.promotion)
        self.assertFalse(probe(self.page)["modal"])
        self.content('<main>Normal</main><div role="dialog" style="position:fixed;bottom:0">年齢確認 キャンペーン <button onclick="this.parentElement.remove()">閉じる</button></div>')
        with self.assertRaisesRegex(ValueError,"modal dialog unresolved"):
            wait_ready(self.page,VIEWPORT["mobile"],"about:blank",lambda x:x,timeout=1,notices=NoticeSession())
        self.assertTrue(self.page.get_by_role("button",name="閉じる",exact=True).is_visible())

    def test_actual_horizontal_overflow(self):
        self.content('<main style="width:1280px;height:1400px">Wide page</main>')
        self.assertIsNotNone(geometry_issue(probe(self.page),VIEWPORT["mobile"]))
        with self.assertRaisesRegex(ValueError,"viewport|overflow"):
            wait_ready(self.page,VIEWPORT["mobile"],"about:blank",lambda x:x,timeout=1)

    def test_late_rejection_and_selector_recheck(self):
        self.content('<main>Normal</main><div style="position:fixed;bottom:0">Cookie consent <button>OK</button><script>setTimeout(()=>{const b=document.createElement("button");b.textContent="Reject all";b.onclick=()=>b.parentElement.remove();document.querySelector("main+div").append(b)},1000)</script></div>')
        g=self.ready(notices=NoticeSession("reject"),ready_selector="main")
        self.assertFalse(probe(self.page)["cookie"])
        self.page.locator("main").evaluate("e=>e.hidden=true")
        with self.assertRaisesRegex(ValueError,"unready"):
            check_after_capture(self.page,g,VIEWPORT["mobile"],"about:blank",lambda x:x,ready_selector="main")

    def test_hidden_loading_parent_is_not_a_blocker(self):
        self.content('<main>Normal</main><div style="opacity:0"><span>NOW LOADING</span></div>')
        self.assertFalse(probe(self.page)["loader"])
        self.ready()

    def test_full_document_and_detail_geometry(self):
        self.content('<main style="height:1600px">Full page</main>')
        g=self.ready(full=True)
        checked_png(self.page.screenshot(full_page=True,scale="css"),"mobile-full",g,20*1024*1024)
