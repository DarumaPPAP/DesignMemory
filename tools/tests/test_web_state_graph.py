import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from web_state_graph import digest,safe_url,semantic_signature,state_difference
from unittest.mock import patch, Mock
from web_graph_readiness import wait_exploration_ready, ExplorationReadinessTimeout
from web_graph_scan import viewport_signature


class GraphTests(unittest.TestCase):
    def test_exploration_readiness_dynamic_geometry(self):
        page=Mock()
        page.url="https://example.com/"
        states=[{"ready":True,"geometry":{"width":100,"height":100,"document_height":h,"y":0}}
                for h in (100,120,140)]
        with patch("web_graph_readiness.probe",side_effect=states), patch("web_graph_readiness.known_blocker",return_value=None), patch("web_graph_readiness.geometry_issue",return_value=None), patch("web_graph_readiness.content_issue",return_value=None):
            r=wait_exploration_ready(page,{"width":100,"height":100},page.url,lambda s:s,notices=Mock())
        self.assertFalse(r["geometry_stable"])
        self.assertFalse(r["capture_approved"])
        self.assertEqual(len(r["samples"]),3)

    def test_exploration_readiness_does_not_bypass_blockers(self):
        page=Mock()
        page.url="https://example.com/"
        notice=Mock()
        notice.resolve.return_value=False
        state={"ready":True,"geometry":{}}
        with patch("web_graph_readiness.probe",return_value=state), patch("web_graph_readiness.known_blocker",return_value="modal"), patch("web_graph_readiness.geometry_issue",return_value=None), patch("web_graph_readiness.content_issue",return_value=None), patch("web_graph_readiness.time.monotonic",side_effect=[0,0,1,2,9]):
            with self.assertRaisesRegex(ExplorationReadinessTimeout,"modal") as raised:
                wait_exploration_ready(page,{},page.url,lambda s:s,notices=notice)
        self.assertEqual(len(raised.exception.readiness_samples),3)
        self.assertTrue(all(x["blocked_by_notice"] and not x["eligible"] for x in raised.exception.readiness_samples))

    def test_late_scoped_notice_action_restarts_observation(self):
        page=Mock()
        page.url="https://example.com/"
        notice=Mock()
        notice.resolve.return_value=True
        state={"ready":True,"geometry":{}}
        clock=[0,7.6,7.9,8.0,8.5,9.0]
        with (patch("web_graph_readiness.probe",return_value=state),
              patch("web_graph_readiness.known_blocker",side_effect=["cookie",None,None,None]),
              patch("web_graph_readiness.geometry_issue",return_value=None),
              patch("web_graph_readiness.content_issue",return_value=None),
              patch("web_graph_readiness.time.monotonic",side_effect=clock)):
            result=wait_exploration_ready(page,{},page.url,lambda s:s,notices=notice)
        self.assertFalse(result["capture_approved"])
        self.assertTrue(result["samples"][0]["notice_resolved"])
        self.assertEqual([x["eligible"] for x in result["samples"]],[False,True,True,True])
        notice.resolve.assert_called_once()

    def test_viewport_signature_ignores_geometry_not_identity(self):
        def view(identity,rect):
            return {"visible":[{"selector":"a","identity_hash":identity,"rect":rect}]}
        self.assertEqual(viewport_signature(view("a",[1,2])),viewport_signature(view("a",[3,4])))
        self.assertNotEqual(viewport_signature(view("a",[1,2])),viewport_signature(view("b",[1,2])))

    def test_allowlist(self):
        hosts={"example.com"}
        paths={"","/system"}
        for url in ("https://example.com/","https://example.com/system/"):
            self.assertTrue(safe_url(url,hosts,paths))
        for url in ("https://example.com.evil.org/","https://example.com/login",
                    "https://example.com/system?token=1","https://example.com:444/",
                    "https://example.com/#x","https://user@example.com/"):
            self.assertFalse(safe_url(url,hosts,paths))

    def test_explicit_fragment_allowlist(self):
        host="example.com"
        paths={"/main","/main#news"}
        self.assertTrue(safe_url("https://example.com/main#news",{host},paths))
        self.assertTrue(safe_url("https://example.com/main",{host},paths))
        for url in ("https://example.com/main#login","https://example.com/main?token=1#news",
                    "https://example.com.evil.org/main#news","https://example.com/other#news"):
            self.assertFalse(safe_url(url,{host},paths))
        self.assertFalse(safe_url("https://example.com/main#news",{host},{"/main#news"}))

    def test_identity(self):
        self.assertEqual(digest(["a",{"a":1,"b":2}]),digest(["a",{"b":2,"a":1}]))
        self.assertNotEqual(digest(["a",False]),digest(["a",True]))


    def test_scoped_semantic_signature(self):
        policy={"hosts":{"example.com"},"paths":{"","/system"},"volatile_href_ids":("footer_link",)}
        url="https://example.com/"
        def row(ident,href,aria=None):
            return {"tag":"a","id":ident,"role":"","href":href,"aria":aria or ["","","","",""],
                    "disabled":False,"pointer":"auto","type":""}
        def sig(rows):
            return semantic_signature({"rows":rows},url,policy)[0]
        original=[row("footer_link","https://external.example/store?nonce=1"),
                  row("menu","/system")]
        changed=[row("footer_link","https://external.example/store?nonce=2"),row("menu","/system")]
        self.assertEqual(sig(original),sig(changed))
        self.assertNotEqual(digest(original),digest(changed))
        for rows in (
            [row("footer_link","https://external.example/other?nonce=2"),original[1]],
            [row("footer_link","https://another.example/store?nonce=2"),original[1]],
            [original[0],row("menu","/news")],
            [original[0],row("menu","/system",["true","","","",""])],
            list(reversed(original)),
            [row("other","https://external.example/store?nonce=2"),original[1]],
            [row("footer_link","https://example.com/system?nonce=2"),original[1]],
            [changed[0],original[1],original[0]],
        ):
            self.assertNotEqual(sig(original),sig(rows))
        self.assertNotEqual(sig([row("footer_link","https://example.com/system?nonce=1")]),
                            sig([row("footer_link","https://example.com/system?nonce=2")]))
        self.assertNotEqual(sig([original[0],original[0]]),sig([changed[0],original[0]]))
        self.assertNotEqual(sig([original[0],original[1]]),sig([original[0],{**original[1],"pointer":"none"}]))


    def test_rotating_character_is_scoped(self):
        host="gakuen.idolmaster-official.jp"
        url="https://"+host+"/"
        policy={"hosts":{host},"paths":{"","/idol"},"gakuen_rotating_footer":True}
        def row(href,ident="footer_link"):
            return {"tag":"a","id":ident,"role":"","href":href,"aria":["","","","",""],
                    "disabled":False,"pointer":"auto","type":""}
        def sig(rows,p=policy):
            return semantic_signature({"rows":rows},url,p)[0]
        a=row("/idol/ume/")
        b=row("/idol/saki/")
        self.assertEqual(sig([a]),sig([b]))
        self.assertNotEqual(digest(a),digest(b))
        for other in (row("/idol/"),row("/system/"),row("/idol/ume/?q=1"),
                      row("https://other.example/idol/ume/"),row("/idol/ume/extra/"),
                      row("/idol/saki/","other")):
            self.assertNotEqual(sig([a]),sig([other]))
        self.assertNotEqual(sig([a,a]),sig([b,a]))
        self.assertNotEqual(sig([a],{**policy,"paths":{"","/idol","/idol/ume"}}),
                            sig([b],{**policy,"paths":{"","/idol","/idol/ume"}}))
        self.assertNotEqual(sig([a],{**policy,"gakuen_rotating_footer":False}),
                            sig([b],{**policy,"gakuen_rotating_footer":False}))


    def test_state_diff_does_not_expose_arbitrary_href(self):
        def s(href):
            return {"key":digest(href),"evidence_key":digest(href),"layout_count":1,
                    "normalizations":[],"rows":[{"tag":"a","id":"footer_link","role":"","href":href,
                    "aria":["","","","",""],"disabled":False,"pointer":"auto","type":""}]}
        a,b=s("/idol/ume/"),s("#")
        d=state_difference(a,b,"https://example.com/",{"hosts":{"example.com"},"paths":{""}})
        self.assertEqual(d["added"][0]["href_kind"],"fragment")
        self.assertEqual(d["removed"][0]["href_kind"],"same_origin_outside")
        self.assertNotIn("href",d["added"][0])
        self.assertFalse(d["same_raw_multiset"])
