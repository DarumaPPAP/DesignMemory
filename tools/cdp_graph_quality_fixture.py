"""Independent quality regression: delayed navigation and failed replay evidence.

All pages are synthetic, fulfilled locally; no website DOM mutation.
"""
import argparse
import json
from collections import Counter
from pathlib import Path
from playwright.sync_api import sync_playwright
from web_state_graph import run_graph

URL="https://quality-fixture.invalid/"
DEST=URL+"next"
HTML="""<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<header><a href="/next" onclick="event.preventDefault();setTimeout(()=>location.href='/next',700)">Next</a></header>"""
NEXT="""<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<main><a href="/">Home</a><h1>Destination</h1></main>"""


def complete_report(e):
    r=e.get("evidence",{})
    return (e.get("evidence_status")=="captured" and
            r.get("event_count")==len(r.get("events",[])) and
            r.get("event_counts")==dict(Counter(x["event"] for x in r.get("events",[]))) and
            r.get("event_count",0)>0)


def run(device):
    policy={"fixture":False,"hosts":{"quality-fixture.invalid"},"paths":{"","/next"},
            "semantic_replay":True,"interaction_gate":True}
    with sync_playwright() as p:
        browser=p.chromium.launch()
        try:
            def configure(ctx):
                ctx.route("**/*",lambda r:r.fulfill(status=200,content_type="text/html",
                          body=HTML if r.request.url==URL else NEXT)
                          if r.request.url in (URL,DEST) and r.request.is_navigation_request() else r.abort())
            def ready(page):
                if page.url not in (URL,DEST):raise ValueError("outside fixture")
            g=run_graph(browser,p,device,URL,policy,configure,ready)
            # Independent failure in the middle of a replay. First edge reaches next;
            # following edge opens root again and the replay readiness fails.
            count={"dest":0}
            def fail_replay(page):
                ready(page)
                if page.url==DEST:
                    count["dest"]+=1
                    if count["dest"]>=2:raise ValueError("injected replay readiness failure")
            failed=run_graph(browser,p,device,URL,policy,configure,fail_replay)
            def fail_root(page):
                raise ValueError("injected root readiness failure")
            initial=run_graph(browser,p,device,URL,policy,configure,fail_root)
        finally:
            browser.close()
    failures=[e for e in failed["edges"] if e["status"]=="unverified"]
    checks={
        "delayed_navigation_success":len(g["nodes"])==2 and len(g["edges"])==2 and
            all(e["status"] in ("new_state","existing_state") for e in g["edges"]),
        "successful_evidence_consistent":len(g["edges"])==2 and all(complete_report(e) for e in g["edges"]),
        "failed_replay_not_committed":len(failures)==1 and failures[0]["to"] is None and
            failures[0]["stage"]=="replay_transition",
        "failed_replay_evidence_consistent":len(failures)==1 and complete_report(failures[0]),
        "root_failure_evidence_consistent":initial["initial_error"] is not None and
            complete_report({**initial["initial_attempt"],"evidence":initial.get("initial_evidence")}),
    }
    return {"device":device,"status":"PASS" if all(checks.values()) else "FAIL",
            "checks":checks,"success":g,"failed_replay":failed,"failed_root":initial}

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--device",choices=("pc","mobile"),required=True);p.add_argument("--output",type=Path,required=True)
    a=p.parse_args();result=run(a.device);a.output.mkdir(parents=True,exist_ok=False)
    (a.output/"quality.json").write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding="utf-8")
    print(json.dumps({"device":a.device,"checks":result["checks"],"status":result["status"]}))
    raise SystemExit(0 if result["status"]=="PASS" else 1)
