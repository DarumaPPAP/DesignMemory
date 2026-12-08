"""Read-only public site graph smoke; fixed allowlist, no arbitrary URL input."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright
from capture_web import public_network
from capture_quality import VIEWPORT, NoticeSession, wait_ready, choose_button
from designmemory import public_url
from web_state_graph import run_graph, safe_url

SITES={
 "gakuen":("https://gakuen.idolmaster-official.jp/",{"gakuen.idolmaster-official.jp"},{ "","/system","/idol","/media","/introduction"}),
 "bluearchive":("https://bluearchive.jp/",{"bluearchive.jp","www.bluearchive.jp"},{"","/news","/help"}),
}

class GraphNoticeSession(NoticeSession):
    """PoC only: exact observed rejection label, same existing scoped predicate."""
    def resolve(self,page,state):
        if super().resolve(page,state):
            return True
        if self.policy!="reject" or not state["cookie"] or self.cookie is not None:
            return False
        if "Reject All" not in state["controls"]:
            return False
        candidates=choose_button(page,("Reject All",),"cookie",state["controls"])
        if len(candidates)!=1:
            return False
        candidates[0].click(timeout=3000)
        self.cookie="rejected"
        return True


def run(site,device,diagnose=False):
    url,hosts,paths=SITES[site]
    policy={"fixture":False,"hosts":hosts,"paths":paths}
    blocked={"non_public_or_unsafe":0,"navigation":0,"non_read":0,"websocket":0,"media":0}
    with sync_playwright() as p:
        browser=p.chromium.launch()
        try:
            def configure(context):
                checked={}
                def route(r):
                    req=r.request
                    try:
                        if req.method not in ("GET","HEAD"):
                            blocked["non_read"]+=1
                            r.abort()
                            return
                        u=urlsplit(req.url)
                        if req.is_navigation_request() and not safe_url(req.url,hosts,paths):
                            blocked["navigation"]+=1
                            r.abort()
                            return
                        if u.scheme!="https" or u.username or u.password or u.port not in (None,443):
                            raise ValueError("unsafe request")
                        if req.resource_type=="media":
                            blocked["media"]+=1
                            r.abort()
                            return
                        if u.netloc not in checked:
                            public_network(req.url)
                            checked[u.netloc]=True
                        r.continue_()
                    except Exception:
                        blocked["non_public_or_unsafe"]+=1
                        r.abort()
                context.route("**/*",route)
                def ws(route):
                    blocked["websocket"]+=1
                    route.close()
                context.route_web_socket("**/*",ws)
                # A separate page should not execute arbitrary actions.
            def ready(page):
                if not safe_url(page.url,hosts,paths):
                    raise ValueError("URL outside scope")
                wait_ready(page,VIEWPORT[device],public_url(page.url),public_url,
                           notices=GraphNoticeSession("reject"),timeout=8)
            if diagnose:
                from cdp_graph_diagnostics import run_diagnostic
                g=run_diagnostic(browser,p,device,url,policy,configure,ready)
                g["site"]=site
                g["blocked_requests"]=blocked
                return g
            g=run_graph(browser,p,device,url,policy,configure,ready,
                        max_depth=2,max_states=5,max_edges=5,max_seconds=110)
        finally:
            browser.close()
    g["site"]=site
    g["blocked_requests"]=blocked
    g["limitations"]=["public navigation anchors only; no arbitrary button clicks",
                      "no official captures or motion analysis; media requests blocked",
                      "no general Recall ground truth; readiness heuristic not visual approval",
                      "DNS guard is not a network sandbox; CI isolated context, fixed sites",
                      "bounded sample, duplicates by destination not design equivalence"]
    g["status"]="BLOCKED" if g["initial_error"] else (
        "OBSERVED" if any(e["to"] and e["from"]!=e["to"] for e in g["edges"]) else "INCONCLUSIVE")
    return g

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--site",choices=tuple(SITES),required=True)
    p.add_argument("--device",choices=("pc","mobile"),required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--diagnose",action="store_true")
    a=p.parse_args()
    a.output.mkdir(parents=True,exist_ok=False)
    try:
        g=run(a.site,a.device,a.diagnose)
    except Exception as exc:
        g={"site":a.site,"device":a.device,"status":"BLOCKED","initial_error":type(exc).__name__+": "+str(exc)[:180],"nodes":[],"edges":[]}
    if a.diagnose:
        (a.output/"diagnostics.json").write_text(json.dumps(g,ensure_ascii=False,indent=2),encoding="utf-8")
        print(json.dumps({"diagnostics":g},ensure_ascii=False))
        raise SystemExit(0)
    (a.output/"graph.json").write_text(json.dumps(g,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"site":a.site,"device":a.device,"status":g["status"],
                      "initial_error":g.get("initial_error"),"nodes":len(g["nodes"]),"edges":len(g["edges"]),
                      "edge_statuses":[e["status"] for e in g["edges"]],
                      "urls":[n["url"] for n in g["nodes"]],
                      "elapsed_seconds":g.get("elapsed_seconds"),
                      "blocked_requests":g.get("blocked_requests")},ensure_ascii=False))
    # A blocked real site is a recorded limitation, not a passing capability test.
