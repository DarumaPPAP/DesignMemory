"""Independent state/motion fixture; truth consulted only after exploration."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from web_state_graph import run_graph,digest
from web_graph_discovery import write_log

URL="https://motion-fixture.invalid/"
HTML="""<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
body{margin:0;font:16px sans-serif}button{display:block;margin:12px;padding:14px}
[hidden]{display:none!important}
#arrival{animation:arrival .1s linear}
@keyframes arrival{from{opacity:0}to{opacity:1}}
#motion{transition:transform .08s ease}
@media(hover:hover){#motion:hover{transform:scale(1.1)}}
#reveal{opacity:0;transition:opacity .08s linear}
#reveal.shown{opacity:1}
#panel.flash{animation:flash .1s linear}
@keyframes flash{from{opacity:.4}to{opacity:1}}
</style>
<div id="arrival">Initial</div>
<button id="menu" aria-expanded="false">Menu</button>
<div id="panel" hidden><button id="motion">Hover target</button></div>
<button id="noop">No change</button>
<div style="height:1000px"></div><div id="reveal" style="height:60px">Reveal</div>
<div style="height:800px"></div>
<script>
const menu=document.querySelector('#menu'),panel=document.querySelector('#panel');
menu.onclick=()=>{panel.hidden=!panel.hidden;menu.setAttribute('aria-expanded',String(!panel.hidden));panel.classList.toggle('flash',!panel.hidden)};
new IntersectionObserver(entries=>{for(const e of entries) if(e.isIntersecting)e.target.classList.add('shown')}).observe(document.querySelector('#reveal'));
</script>"""

def run(device):
    with sync_playwright() as p:
        b=p.chromium.launch()
        try:
            def configure(ctx):
                ctx.route("**/*",lambda r:r.fulfill(status=200,content_type="text/html",body=HTML)
                          if r.request.url==URL and r.request.is_navigation_request() else r.abort())
            graph=run_graph(b,p,device,URL,{"fixture":True,"semantic_replay":True,"interaction_gate":True},
                            configure,lambda page:page.wait_for_timeout(150),active_motion=True)
        finally:b.close()
    root=graph["root"]
    opened=next((n["id"] for n in graph["nodes"] if n["depth"]==1),None)
    probes=graph["motion_probes"]
    def matches(n,act,ident=None):
        return [p for p in probes if p["from"]==n and p["action"]["action"]==act
                and (ident is None or p["action"]["id"]==ident)]
    def observed(p):
        return p["status"]=="observed"
    initial=graph.get("initial_motion",{})
    checks={
        "persistent_states_only":len(graph["nodes"])==2 and graph["frontier_exhausted"],
        "initial_animation":bool(initial.get("animation_event_indexes")),
        "click_animation":any(e["action"]["id"]=="menu" and e["from"]==root and
                              e.get("motion",{}).get("animation_event_indexes") for e in graph["edges"]),
        "motion_frontier_exhausted":graph["motion_frontier_exhausted"],
        "scroll_input_observed":bool(matches(root,"scroll")) and all(
            p.get("scroll_delta",0)>0 for p in matches(root,"scroll")),
        "scroll_reveal_observed":any(p["status"]=="observed" and any(
            d["before"] and d["after"] and d["after"]["id_hash"]==digest("reveal")
            and d["before"]["styles"]["opacity"]!=d["after"]["styles"]["opacity"]
            for s in p["samples"] for d in s["style_deltas"]) for p in matches(root,"scroll")),
        "no_unverified_motion":all(p["status"]!="unverified" for p in probes),
        "all_probe_evidence":bool(probes) and all(p["evidence_status"]=="captured" and
            p["evidence"]["event_count"]==len(p["evidence"]["events"]) for p in probes),
        "discovery_export":any(x["phenomenon"]=="initial_animation_event" for x in graph["discoveries"]) and
            any(x["phenomenon"]=="action_window_animation_event" for x in graph["discoveries"]),
    }
    if device=="pc":
        h=matches(opened,"hover","motion")
        checks["nested_hover"]=len(h)==1 and observed(h[0]) and ":transform" in h[0]["target_style_changes"]
        checks["noop_hover"]=all(p["status"]=="no_change_observed" for p in matches(root,"hover","noop")) and bool(matches(root,"hover","noop"))
    else:
        checks["no_desktop_hover"]=not any(p["action"]["action"]=="hover" for p in probes)
    graph["checks"]=checks
    graph["status"]="PASS" if all(checks.values()) else "FAIL"
    return graph

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--device",choices=("pc","mobile"),required=True);p.add_argument("--output",type=Path,required=True)
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=False);g=run(a.device)
    (a.output/"graph.json").write_text(json.dumps(g,indent=2,ensure_ascii=False),encoding="utf-8")
    write_log(g,a.output)
    print(json.dumps({"device":a.device,"status":g["status"],"checks":g["checks"],"nodes":len(g["nodes"]),
                      "edges":len(g["edges"]),"probes":[{"state":p["from"],"target":p["action"]["id"],
                      "action":p["action"]["action"],"status":p["status"],"reason":p.get("reason"),
                      "scroll_delta":p.get("scroll_delta")} for p in g["motion_probes"]],
                      "discoveries":len(g["discoveries"]),"elapsed_seconds":g["elapsed_seconds"]}))
    raise SystemExit(0 if g["status"]=="PASS" else 1)
