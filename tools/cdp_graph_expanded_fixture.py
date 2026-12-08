"""Ground truth only for scoring full document scan and non-link hover."""
import argparse,json
from pathlib import Path
from playwright.sync_api import sync_playwright
from web_state_graph import run_graph,digest
from web_graph_discovery import write_log

URL="https://expanded-fixture.invalid/"
HTML="""<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{margin:0}main{padding:12px}.tile{width:180px;height:80px;background:#eee}
#tile:hover{background:#aca}#child{display:none;height:24px;width:120px;position:relative;margin-top:65px}#tile:hover #child{display:block}
#child:hover{background:#aac}#grandchild{display:none;position:absolute;left:125px;top:0;width:80px}#child:hover #grandchild{display:block}
#portal{width:120px;height:40px;background:#ccc}#portal:hover{background:#dca}
#portal-trigger{width:120px;height:40px;background:#ddd}#late{display:none}#late.shown{display:block} [hidden]{display:none!important}</style>
<main><div id="tile" class="tile" style="height:120px">Hover<div id="child" role="button">New target<span id="grandchild" role="button">Nested</span></div></div>
<div id="portal-trigger" role="button">Portal trigger</div>
<div id="portal" role="button" hidden>Floating sibling</div>
<div id="listener-only">Listener only</div>
<div style="height:1650px"></div><div id="marker" style="height:100px">Marker</div>
<div id="late" class="tile" role="button">Lazy candidate</div><div style="height:400px"></div></main>
<script>const trigger=document.querySelector('#portal-trigger'), portal=document.querySelector('#portal');
trigger.addEventListener('mouseenter',()=>{portal.hidden=false});
portal.addEventListener('mouseleave',()=>{portal.hidden=true});
document.querySelector('#listener-only').addEventListener('click',()=>{document.body.dataset.activated='yes'});
new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting))document.querySelector('#late').classList.add('shown')}).observe(document.querySelector('#marker'));</script>"""

FIXED_HTML="""<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<style>html,body{margin:0;height:100%;overflow:hidden;touch-action:none}main{height:100%}
[hidden]{display:none!important}</style>
<main><div id="first" role="button">First panel</div><div id="second" role="button" hidden>Second panel</div><div id="third" role="button" hidden>Third panel</div></main>
<script>const panels=[...document.querySelectorAll('main > div')];let active=0;
function advance(){panels[active].hidden=true;active=(active+1)%panels.length;const panel=panels[active];panel.hidden=false;
  panel.animate([{transform:'translateX(12px)'},{transform:'translateX(0)'}],{duration:1800})}
addEventListener('wheel',advance);addEventListener('touchend',advance);</script>"""

SCROLLPORT_HTML="""<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
body{margin:0}main{padding:10px}
button{display:block;height:50px}
.outer{width:280px;height:310px;overflow-y:auto;overscroll-behavior:contain;background:#eee}
.strip{display:flex;width:250px;height:90px;overflow-x:auto;overscroll-behavior:contain;scroll-snap-type:x mandatory}
.strip button{flex:0 0 250px;scroll-snap-align:start}
.spacer{height:390px}
</style>
<main><div class="outer">
<div class="strip"><button>First slide</button><button id="last-slide">Last slide</button></div>
<div class="spacer"></div><button id="bottom-control">Bottom control</button>
</div>
<iframe width="32" height="32" srcdoc="<button id='frame-button'>Frame</button>"></iframe>
<iframe width="32" height="32" sandbox srcdoc="<button id='opaque-button'>Opaque</button>"></iframe>
<div id="shadow"></div><canvas width="32" height="32"></canvas>
</main>
<script>document.querySelector('#shadow').attachShadow({mode:'open'}).innerHTML='<button id="shadow-button">Shadow</button>';</script>"""

def supplemental_run(device, html, *, fixed=False):
    with sync_playwright() as p:
        b=p.chromium.launch()
        try:
            def configure(ctx):
                ctx.route("**/*",lambda r:r.fulfill(status=200,content_type="text/html",body=html)
                          if r.request.url==URL and r.request.is_navigation_request() else r.abort())
            return run_graph(b,p,device,URL,{"fixture":False,"hosts":{"expanded-fixture.invalid"},"paths":{""},
                   "semantic_replay":True,"interaction_gate":True,"probe_fixed_viewport":fixed},configure,
                   lambda page:page.wait_for_timeout(100),expanded_scan=True)
        finally:b.close()

def run(device):
    with sync_playwright() as p:
        b=p.chromium.launch()
        try:
            def configure(ctx):
                ctx.route("**/*",lambda r:r.fulfill(status=200,content_type="text/html",body=HTML)
                          if r.request.url==URL and r.request.is_navigation_request() else r.abort())
            # Real-mode policy prevents activation of arbitrary role=button.
            g=run_graph(b,p,device,URL,{"fixture":False,"hosts":{"expanded-fixture.invalid"},"paths":{""},
                   "semantic_replay":True,"interaction_gate":True},configure,
                   lambda page:page.wait_for_timeout(100),expanded_scan=True)
        finally:b.close()
    s=g["expanded_scan"]
    cs=s.get("candidates",[])
    late=[c for c in cs if c["id_hash"]==digest("late")]
    checks={"bottom_reached":s.get("scroll_status")=="bottom_reached",
            "scroll_discovered_lazy_target":len(late)==1 and late[0]["first_scroll_y"]>0,
            "no_arbitrary_activation":len(g["edges"])==0 and len(g["nodes"])==1,
            "listener_only_candidate":any(p["id_hash"]==digest("listener-only") and
                                          p["signals"]==["cdp_is_clickable"]
                                          for p in g["nodes"][0].get("candidate_observations",[])),
            "evidence_captured":s.get("evidence_status")=="captured",
            "verified_root_context":s.get("source")=="verified_initial_context" and s.get("source_key")==g["nodes"][0]["key"],
            "initial_evidence_frozen":s.get("event_start_index")==g["initial_evidence"]["event_count"] and
                                      s["evidence"]["event_count"]>=s["event_start_index"],
            "viewport_coverage":len(s.get("viewports",[]))>1,
            "no_probe_failures":not any(p["status"]=="unverified" for p in s.get("hover_probes",[]))}
    if device=="pc":
        hits=[p for p in s.get("hover_probes",[]) if cs[p["candidate_index"]]["id_hash"]==digest("tile")]
        checks["non_link_css_hover"]=len(hits)==1 and hits[0]["status"]=="observed" and ":background-color" in hits[0]["style_changes"]
        checks["hover_new_target"]=len(hits)==1 and any(x["id_hash"]==digest("child") for x in hits[0]["newly_visible_candidates"])
        nested=s.get("nested_hover_probes",[])
        children=[p for p in nested if p["target"]["id_hash"]==digest("child")]
        checks["nested_hover_child"]=len(children)==1 and children[0]["status"]=="observed" and ":background-color" in children[0]["style_changes"]
        checks["nested_hover_grandchild"]=any(p["target"]["id_hash"]==digest("grandchild") and p["status"]!="unverified" for p in nested)
        checks["non_descendant_hover"]=any(p["target"]["id_hash"]==digest("portal") and p["relation"]=="non_descendant" and p["status"]=="observed" and not p.get("source_hover_after") for p in nested)
    else:checks["no_desktop_hover"]=not s.get("hover_probes") and not s.get("nested_hover_probes")
    fixed=supplemental_run(device,FIXED_HTML,fixed=True)
    f=fixed["expanded_scan"]
    g["fixed_viewport_fixture"]=fixed
    checks["fixed_viewport_not_complete"]=f.get("scroll_status")=="fixed_viewport_unverified" and not f.get("coverage_complete")
    checks["fixed_viewport_gesture_discovered_panel"]=any(c["id_hash"]==digest("second") for c in f.get("candidates",[]))
    checks["fixed_viewport_no_arbitrary_activation"]=len(fixed["edges"])==0
    checks["fixed_viewport_discovered_third_panel"]=any(c["id_hash"]==digest("third") for c in f.get("candidates",[]))
    checks["fixed_viewport_detected_revisit"]=any(p.get("stop_reason")=="visible_structure_revisited"
                                                   for p in f.get("fixed_viewport_probes",[]))
    panel_selectors={c["selector"] for c in f.get("candidates",[]) if c["id_hash"]==digest("second")}
    checks["fixed_viewport_motion_readback"]=any(
        a["selector"] in panel_selectors and a["play_state"]=="running" and a["progress"] is not None
        for probe in f.get("fixed_viewport_probes",[]) if "after_index" in probe
        for a in (f["viewports"][probe["after_index"]].get("animations") or []))
    checks["fixed_viewport_discovery_handoff"]=all(
        any(d["phenomenon"]==kind and d["disposition"]=="pending_plan_review"
            for d in fixed.get("discoveries",[]))
        for kind in ("fixed_viewport_input_change","viewport_animation_sample"))
    scrollports=supplemental_run(device,SCROLLPORT_HTML)
    g["scrollports_fixture"]=scrollports
    sp=scrollports["expanded_scan"]
    checks["nested_scrollports_both_axes"]=all(
        any(s["target"]["axis"]==axis and s["status"]=="forward_boundary_reached"
            and s["starts_at_origin"] and any(x.get("before")!=x.get("after") and "after" in x for x in s["gestures"])
            for s in sp.get("scroll_surfaces",[])) for axis in ("x","y"))
    checks["nested_scrolling_discovered_controls"]=all(
        any(c["id_hash"]==digest(id_value) for c in sp.get("candidates",[]))
        for id_value in ("last-slide","bottom-control"))
    checks["nested_scrolling_is_not_document_movement"]=all(v["scroll_y"]==0 for v in sp.get("viewports",[]))
    checks["unexplored_surfaces_are_reported"]=all(
        expected in (sp.get("unexplored_surface_types") or [])
        for expected in ("same_origin_frame","opaque_or_unavailable_frame","open_shadow","canvas"))
    boundary_candidates=[c for v in sp.get("viewports",[]) for c in v.get("boundary_candidates",[])]
    checks["accessible_boundary_candidates"]=all(
        any(c["chain"][-1]["kind"]==kind and c["id_hash"]==digest(id_value) for c in boundary_candidates)
        for kind,id_value in (("same_origin_frame","frame-button"),("open_shadow","shadow-button")))
    checks["opaque_boundary_not_read"]=not any(c["id_hash"]==digest("opaque-button") for c in boundary_candidates)
    g["checks"]=checks;g["status"]="PASS" if all(checks.values()) else "FAIL";return g

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--device",choices=("pc","mobile"),required=True);p.add_argument("--output",type=Path,required=True)
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=False);g=run(a.device)
    (a.output/"graph.json").write_text(json.dumps(g,indent=2,ensure_ascii=False),encoding="utf-8")
    write_log(g,a.output)
    s=g["expanded_scan"]
    print(json.dumps({"device":a.device,"status":g["status"],"checks":g["checks"],"scroll_status":s.get("scroll_status"),
      "reason":s.get("reason"),"viewports":len(s.get("viewports",[])),"candidates":len(s.get("candidates",[])),
      "hover_probes":[{"status":x["status"],"reason":x.get("reason"),"newly_visible":len(x.get("newly_visible_candidates",[]))} for x in s.get("hover_probes",[])],
      "nested_hover_probes":[{"status":x["status"],"reason":x.get("reason"),"path":x["path"]} for x in s.get("nested_hover_probes",[])],
      "elapsed_seconds":g["elapsed_seconds"]}))
    raise SystemExit(0 if g["status"]=="PASS" else 1)
