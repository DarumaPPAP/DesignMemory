"""Independently score real input, protected targets and multi-step UI replay."""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright
from web_state_graph import run_graph

URL="https://ui-fixture.invalid/"
BODY="""<!doctype html><meta name="viewport" content="width=device-width, initial-scale=1">
<style>[hidden]{display:none!important} button,summary,[role=button]{padding:8px}</style>"""
CONTROLS=BODY+"""
<details><summary>Menu</summary>
  <div role="tablist"><button id="first" role="tab" aria-controls="a" aria-selected="true">First</button>
  <button id="second" role="tab" aria-controls="b" aria-selected="false">Second</button></div>
  <section id="a" role="tabpanel">Home</section>
  <section id="b" role="tabpanel" hidden>
    <div role="button" tabindex="0" aria-expanded="false" aria-controls="child">More options</div>
    <section id="child" hidden>Open content</section>
  </section>
</details>
<form><button aria-controls="child" aria-expanded="false">Purchase</button></form>
<button>Unknown action</button>
<script>
document.body.addEventListener('click',event=>{
  if(event.target.id==='second'||event.target.id==='first'){
    first.setAttribute('aria-selected',event.target.id==='first');
    second.setAttribute('aria-selected',event.target.id==='second');
    a.hidden=event.target.id!=='first'; b.hidden=event.target.id!=='second';
    child.hidden=true;
    document.querySelector('[role=button]').setAttribute('aria-expanded','false');
  }
  if(event.target.getAttribute('role')==='button'){
    child.hidden=!child.hidden;event.target.setAttribute('aria-expanded',!child.hidden);
    fetch('/changed', {method:'POST'}).catch(()=>{});
  }
});
</script>"""
FRAME=BODY+"""<iframe src='/nested'></iframe>
<iframe sandbox srcdoc="<details><summary>Opaque</summary></details>"></iframe>"""
SHADOW=BODY+"""<div id="host"></div><script>
host.attachShadow({mode:'open'}).innerHTML='<details><summary>Open tools</summary><p>Internal panel</p></details>';
</script>"""
PORTAL=BODY+"""
<nav><button id="trigger" aria-expanded="false" aria-controls="portal">View slides</button></nav>
<section id="portal" hidden>
  <div role="region" aria-roledescription="carousel">
    <button id="next" aria-label="Next slide" aria-controls="slides">Next</button>
    <div id="slides"><p aria-current="true">First slide</p><p aria-current="false" hidden>Second slide</p></div>
  </div>
  <button id="help" aria-describedby="hint">Help</button><div id="hint" role="tooltip" hidden>Slide navigation</div>
</section>
<script>
trigger.onclick=()=>{portal.hidden=!portal.hidden;trigger.setAttribute('aria-expanded',!portal.hidden);
  trigger.textContent=portal.hidden?'View slides':'Hide slides'};
next.onclick=()=>{for(const slide of slides.children){slide.hidden=!slide.hidden;slide.setAttribute('aria-current',!slide.hidden)}};
help.onpointerenter=()=>{hint.hidden=false};help.onpointerleave=()=>{hint.hidden=true};
</script>"""
REPLACEMENT=BODY+"""
<button id="toggle" aria-expanded="false" aria-controls="result">Show details</button>
<section id="result" hidden>Details</section>
<script>toggle.onclick=()=>{
  const other=toggle.cloneNode(true);
  other.textContent='Hide details';other.setAttribute('aria-expanded','true');
  toggle.replaceWith(other);document.getElementById('result').hidden=false;
};</script>"""
ALIAS=BODY+"""
<a id="link" href="/article">Article</a>
<script>link.onclick=e=>{e.preventDefault(); history.pushState({},'','/article.html')};</script>"""
SCROLL=BODY+"""
<style>html,body{margin:0;height:100%;overflow:hidden;touch-action:none}canvas{width:100vw;height:85vh}</style>
<canvas id="surface" width="320" height="240"></canvas>
<details hidden id="tools"><summary>View details</summary><p>Content</p></details>
<script>
const ctx=surface.getContext('2d');let paint=false;
function draw(side,r,g,b) {
  ctx.fillStyle='rgb('+[r,g,b].map(x=>Math.round(255*x)).join(',')+')';
  ctx.fillRect(side*160,0,160,240);
}
let phase=0;
setInterval(()=>draw(1,0,phase++%2?.3:.6,0),200);
function advance(){
  if(!surface.classList.contains('primed')){surface.classList.add('primed');return}
  if(!location.hash){history.pushState({},'', '#section');tools.hidden=false;return}
  paint=!paint;draw(0,paint?1:0,0,0);
}
window.addEventListener('wheel',advance);
window.addEventListener('touchend',advance);
</script>"""
WEBGL=SCROLL.replace(
    """const ctx=surface.getContext('2d');let paint=false;
function draw(side,r,g,b) {
  ctx.fillStyle='rgb('+[r,g,b].map(x=>Math.round(255*x)).join(',')+')';
  ctx.fillRect(side*160,0,160,240);
}""",
    """const ctx=surface.getContext('webgl',{preserveDrawingBuffer:true});let paint=false;
function draw(side,r,g,b) {
  ctx.enable(ctx.SCISSOR_TEST);ctx.scissor(side*160,0,160,240);
  ctx.clearColor(r,g,b,1);ctx.clear(ctx.COLOR_BUFFER_BIT);
}""")


def exercise(browser,playwright,device,html,**options):
    locked=set()
    blocked=[]
    def configure(ctx):
        def route(r):
            if ctx in locked:
                blocked.append(r.request.method)
                r.abort()
            elif r.request.url==URL:
                r.fulfill(status=200,content_type="text/html",body=html)
            elif r.request.url==URL+"nested":
                r.fulfill(status=200,content_type="text/html",body=SHADOW)
            else:
                r.abort()
        ctx.route("**/*",route)
        ctx.on("close",lambda _:locked.discard(ctx))
    policy={"fixture":False,"hosts":{"ui-fixture.invalid"},"paths":{"","/nested","#section"},
            "semantic_replay":True,"interaction_gate":True,"safe_ui":True,
            "ui_network_guard":lambda page:locked.add(page.context)}
    expanded_scan=options.pop("expanded_scan",False)
    policy.update(options)
    graph=run_graph(browser,playwright,device,URL,policy,configure,lambda _:None,max_seconds=90,
                    expanded_scan=expanded_scan)
    graph["network_blocked_after_input"]=blocked
    return graph


def run(device):
    with sync_playwright() as playwright:
        browser=playwright.chromium.launch()
        try:
            main=exercise(browser,playwright,device,CONTROLS)
            frame=exercise(browser,playwright,device,FRAME)
            portal=exercise(browser,playwright,device,PORTAL)
            replacement=exercise(browser,playwright,device,REPLACEMENT)
            scroll=exercise(browser,playwright,device,SCROLL,scroll_navigation=True,visual_motion=True,
                            expanded_scan=True,probe_fixed_viewport=True)
            webgl=exercise(browser,playwright,device,WEBGL,scroll_navigation=True,visual_motion=True,
                           expanded_scan=True,probe_fixed_viewport=True)
            alias=exercise(browser,playwright,device,ALIAS,safe_ui=False,paths={"","/article","/article.html"},
                           destination_aliases={URL+"article.html":URL+"article"})
        finally:
            browser.close()
    paths=[(n,[step["action"]["ui"]["kind"] for step in n["path"]]) for n in main["nodes"]]
    deep={n["id"] for n,kinds in paths
          if kinds==["native_disclosure","tab","controlled_disclosure"]}
    valid=[e for e in main["edges"] if e["to"]]
    gestures=[e for e in scroll["edges"] if e["action"]["action"]=="scroll_navigation"]
    canvas=[e for e in gestures if e.get("interaction",{}).get("visual_motion") and e["status"]=="same_state"]
    gl_motion=[e["interaction"]["visual_motion"] for e in webgl["edges"]
               if e["status"]=="same_state" and e.get("interaction",{}).get("visual_motion")]
    checks={
        "native_details":any(e["action"]["ui"]["kind"]=="native_disclosure" for e in valid),
        "tab_selection":any(e["action"]["ui"]["kind"]=="tab" for e in valid),
        "delegated_disclosure":bool(deep),
        "independent_three_step_replay":any(e["from"] in deep and e["to"] and
                                          len(e["replay_steps"])==3 for e in valid),
        "cycle":any(e["status"]=="existing_state" for e in valid),
        "protected_form_and_unknown":bool(main["nodes"]) and
          {"protected_control","unclassified_intent"}<={r["status"] for r in main["nodes"][0]["ui_observations"]},
        "not_activated":all(e["action"]["ui"]["status"]=="classified" for e in main["edges"]),
        "blocked_post": "POST" in main["network_blocked_after_input"],
        "nested_frame_shadow_input":any(e["to"] and e["action"]["ui"]["frame"]
                                        and len(e["action"]["ui"]["selector"])==2 for e in frame["edges"]),
        "nested_frame_shadow_replay":any(e["to"] and e["replay_steps"] for e in frame["edges"]),
        "opaque_frame_excluded":bool(frame["nodes"]) and
          "cross_origin_or_opaque_frame" in frame["nodes"][0]["ui_observation_omissions"],
        "complete_fixture_exploration":main["frontier_exhausted"] and frame["frontier_exhausted"],
        "natural_scroll_history_transition":any(e["to"] and e.get("interaction",{}).get("navigation_kind")=="history_api"
                                                for e in gestures),
        "two_input_scroll_sequence":any(e["to"] and e.get("interaction",{}).get("navigation_kind")=="history_api"
                                        and len(e["interaction"]["scroll_steps"])==2 for e in gestures),
        "scroll_then_ui_independent_replay":any(e["to"] and e["action"]["action"]=="ui_activate" and
            any(s["action"]["action"]=="scroll_navigation" for s in e["replay_steps"]) for e in scroll["edges"]),
        "canvas_motion_without_new_state":any(e["interaction"]["visual_motion"]["pixel_counts"]["outside_idle"]>300
                                               for e in canvas),
        "webgl_motion_without_new_state":any(r["pixel_counts"]["outside_idle"]>300 for r in gl_motion),
        "portal_carousel_replay":any(e["to"] and e["action"]["ui"]["kind"]=="carousel_navigation"
                                    and e["replay_steps"] for e in portal["edges"]),
        "disclosure_label_change":any(e["to"] and e.get("interaction",{}).get("label_changed")
                                      for e in portal["edges"]),
        "replaced_disclosure_control_rejected":any(e["status"]=="unverified" and
          e.get("interaction",{}).get("reason")=="UI identity changed after input" for e in replacement["edges"]),
        "tooltip_device_input":any(e["to"] and e["action"]["ui"]["kind"]=="tooltip"
                                   and e["interaction"]["effect_verified"] for e in portal["edges"])==(device=="pc"),
        "verified_named_url_alias":any(n["url"]==URL+"article.html" for n in alias["nodes"]) and
          any(e["to"] and e["action"]["destination"]==URL+"article" for e in alias["edges"]),
    }
    return {"status":"PASS" if all(checks.values()) else "FAIL",
            "device":device,"checks":checks,"main":main,"frame":frame,"scroll":scroll,"webgl":webgl,
            "portal":portal,"alias":alias,"replacement":replacement}


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--device",choices=("pc","mobile"),required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    result=run(args.device)
    args.output.mkdir(parents=True,exist_ok=False)
    (args.output/"graph.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
    print(json.dumps({"status":result["status"],"checks":result["checks"]}))
    raise SystemExit(result["status"]!="PASS")
