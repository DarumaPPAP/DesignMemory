"""Fragment navigation fixture: real-mode allowlisted anchors and cookie safety."""
import argparse,json
from pathlib import Path
from playwright.sync_api import sync_playwright
from web_state_graph import run_graph
from cdp_graph_real import GraphNoticeSession
from capture_quality import probe

URL="https://fragment-fixture.invalid/main"
HTML="""<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{margin:0}a,button{display:block;margin:8px}#notice{position:fixed;bottom:0;left:0;background:white;z-index:100}</style>
<a href="/main#news">News</a><a href="/main#home">Home</a><a href="/main#outside">Excluded</a>
<main id="content">Home content</main>
<div id="notice">Cookieを利用しています<button id="ok">確認</button></div>
<script>
document.querySelector('#ok').onclick=()=>document.querySelector('#notice').remove();
function update(){document.querySelector('#content').id=location.hash==='#news'?'news-content':'content'}
window.addEventListener('hashchange',()=>{const el=document.querySelector('main');el.id=location.hash==='#news'?'news-content':'content'});
</script>"""
PROTECTED="""<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<div role="dialog" style="position:fixed;inset:0">年齢確認 Cookieを利用しています<button id="ok">確認</button></div>"""
REJECT="""<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<div style="position:fixed;bottom:0">Cookieを利用しています<button id="ok">確認</button><button id="reject">Reject All</button></div>
<script>document.querySelector('#reject').onclick=()=>document.querySelector('#reject').textContent='Rejected'</script>"""

def run(device):
    with sync_playwright() as p:
        b=p.chromium.launch()
        try:
            def configure(ctx):
                ctx.route("**/*",lambda r:r.fulfill(status=200,content_type="text/html",body=HTML)
                          if r.request.url==URL and r.request.is_navigation_request() else r.abort())
            def ready(page):
                state=probe(page)
                if state["cookie"]:
                    notice=GraphNoticeSession("auto")
                    # Test the scope and priority without sleeping in the fixture.
                    notice.cookie_seen=0
                    if not notice.resolve(page,state) or notice.cookie!="accepted":
                        raise ValueError("scoped fixture cookie not resolved")
            g=run_graph(b,p,device,URL,{"fixture":False,"hosts":{"fragment-fixture.invalid"},
                        "paths":{"/main","/main#news","/main#home"},"semantic_replay":True,
                        "interaction_gate":True},configure,ready)
            page=b.new_page()
            page.set_content(PROTECTED)
            n=GraphNoticeSession("auto");n.cookie_seen=0
            protected=not n.resolve(page,probe(page)) and page.locator("#ok").count()==1
            page.set_content(REJECT)
            n=GraphNoticeSession("auto");n.cookie_seen=0
            rejection=n.resolve(page,probe(page)) and n.cookie=="rejected"
            page.close()
        finally:b.close()
    checks={"three_explicit_url_states":{n["url"] for n in g["nodes"]}=={URL,URL+"#news",URL+"#home"},
            "no_unverified_edges":bool(g["edges"]) and all(e["status"]!="unverified" for e in g["edges"]),
            "outside_fragment_not_operated":all(e["action"]["destination"]!=URL+"#outside" for e in g["edges"]),
            "same_document_event":any(any(x["event"]=="Page.navigatedWithinDocument" for x in e.get("evidence",{}).get("events",[])) for e in g["edges"]),
            "protected_dialog_untouched":protected,"reject_priority":rejection,
            "frontier_exhausted":g["frontier_exhausted"]}
    g["checks"]=checks;g["status"]="PASS" if all(checks.values()) else "FAIL";return g

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--device",choices=("pc","mobile"),required=True);p.add_argument("--output",type=Path,required=True)
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=False);g=run(a.device)
    (a.output/"graph.json").write_text(json.dumps(g,indent=2,ensure_ascii=False),encoding="utf-8")
    print(json.dumps({"device":a.device,"status":g["status"],"checks":g["checks"],"initial_error":g["initial_error"],
       "nodes":len(g["nodes"]),"edges":len(g["edges"]),"edge_errors":[e.get("reason") for e in g["edges"] if e["status"]=="unverified"]}))
    raise SystemExit(0 if g["status"]=="PASS" else 1)
