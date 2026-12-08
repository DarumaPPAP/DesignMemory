"""Graph ground truth is consumed only after exploration."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from web_state_graph import run_graph

URL="https://designmemory-graph.invalid/"
HTML="""<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{font:16px sans-serif}button{display:block;margin:10px;padding:12px} [hidden]{display:none!important}</style>
<button id="menu" aria-expanded="false">Menu</button><div id="menu-panel" hidden>
<button id="details">Details</button><div id="detail-panel" hidden>
<button id="tab" aria-selected="false">Tab</button><div id="tab-panel" hidden>Tab panel</div>
</div></div><button id="noop">No change</button>
<script>
const q=x=>document.getElementById(x);
q('menu').onclick=()=>{let p=q('menu-panel');p.hidden=!p.hidden;q('menu').setAttribute('aria-expanded',String(!p.hidden));if(p.hidden){q('detail-panel').hidden=true;q('tab-panel').hidden=true;q('tab').setAttribute('aria-selected','false')}};
q('details').onclick=()=>{let p=q('detail-panel');p.hidden=!p.hidden;if(p.hidden){q('tab-panel').hidden=true;q('tab').setAttribute('aria-selected','false')}};
q('tab').onclick=()=>{let p=q('tab-panel');p.hidden=!p.hidden;q('tab').setAttribute('aria-selected',String(!p.hidden))};
</script>"""

def run(device):
    with sync_playwright() as p:
        browser=p.chromium.launch()
        try:
            def configure(context):
                context.route("**/*",lambda r:r.fulfill(status=200,content_type="text/html",body=HTML)
                              if r.request.url==URL and r.request.is_navigation_request() else r.abort())
            g=run_graph(browser,p,device,URL,{"fixture":True,"semantic_replay":True,"interaction_gate":True},configure,
                        lambda page:page.wait_for_timeout(100))
        finally:
            browser.close()
    nodes={n["id"]:n for n in g["nodes"]}
    paths={tuple(x["action"]["id"] for x in n["path"]):n["id"] for n in g["nodes"]}
    expected=[(),("menu",),("menu","details"),("menu","details","tab")]
    def edge(src,action,dst,status):
        return any(e["from"]==paths.get(src) and e["action"]["id"]==action and
                   e["to"]==paths.get(dst) and e["status"]==status for e in g["edges"])
    checks={"all_expected_paths":all(x in paths for x in expected),
            "same_url_distinct_states":len({n["url"] for n in nodes.values()})==1 and len(nodes)==4,
            "menu_close_cycle":edge(("menu",),"menu",(),"existing_state"),
            "details_close_cycle":edge(("menu","details"),"details",("menu",),"existing_state"),
            "noop_self_loop":edge((),"noop",(),"same_state"),
            "no_unverified":not any(e["status"] in ("unverified","state_budget") for e in g["edges"]),
            "frontier_exhausted":g["frontier_exhausted"] and not g["unexpanded"] and len(g["edges"])==13,
            "deepest_state_expanded":edge(("menu","details","tab"),"tab",("menu","details"),"existing_state"),
            "no_initial_error":g["initial_error"] is None}
    g["checks"]=checks
    g["status"]="PASS" if all(checks.values()) else "FAIL"
    return g

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--device",choices=("pc","mobile"),required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    g=run(a.device)
    a.output.mkdir(parents=True,exist_ok=False)
    (a.output/"graph.json").write_text(json.dumps(g,indent=2,ensure_ascii=False),encoding="utf-8")
    print(json.dumps({"device":a.device,"status":g["status"],"checks":g["checks"],
                      "nodes":len(g["nodes"]),"edges":len(g["edges"]),
                      "unexpanded":g["unexpanded"],"elapsed_seconds":g["elapsed_seconds"]},ensure_ascii=False))
    raise SystemExit(0 if g["status"]=="PASS" else 1)
