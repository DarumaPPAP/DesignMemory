import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from web_state_graph import digest,safe_url,semantic_signature,state_difference


class GraphTests(unittest.TestCase):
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
