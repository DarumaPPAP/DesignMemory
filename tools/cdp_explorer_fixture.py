"""Independent expected outcomes for a richer synthetic site.

The explorer receives the URL/device only. Ground truth is consulted AFTER exploration.
No fixture action or target list is supplied to the explorer.
"""
import argparse
import json
import time
from pathlib import Path

from playwright.sync_api import sync_playwright
from capture_quality import context_options
from web_explore import explore

URL = "https://designmemory-explore.invalid/"
FRAME = URL + "embedded"
HTML = """<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
* {box-sizing:border-box}
body {margin:0;font:16px sans-serif;background:#fff}
main {padding:12px}
button, .tile, canvas {display:block;width:160px;height:42px;margin:6px 0;background:#245;color:white}
#p71 {transition:transform 90ms ease-out}
@media(hover:hover){#p71:hover{transform:scale(1.08)} #q82:hover{background-color:rgb(190,70,30)}
#r93:hover::after{opacity:1}}
#r93::after {content:"!";opacity:0;transition:opacity 80ms}
#initial {position:fixed;inset:0;background:#ccc;z-index:9;animation:arrival 140ms linear}
@keyframes arrival {to{opacity:0}}
#reveal {opacity:0;transition:opacity 90ms}
#reveal.visible {opacity:1}
[hidden] {display:none !important}
iframe {width:200px;height:85px;border:0}
</style></head><body><div id="initial">Loading</div><main>
<button id="p71">First</button><div id="q82" class="tile">Color</div>
<button id="r93">Pseudo</button><div id="s14" class="tile">Pointer</div>
<div id="group"><button id="t25">Menu</button></div><div id="menu" hidden>Menu open</div>
<button id="u36">Next</button><canvas id="v47" width="160" height="42"></canvas>
<div id="host"></div><iframe src="/embedded"></iframe>
<button id="w58">No effect</button>
<button>Idless challenge</button><div id="challenge" hidden>Idless result</div>
<div style="height:1050px"></div><div id="reveal" class="tile">Scroll reveal</div>
<div style="height:400px"></div></main>
<script>
const q=s=>document.querySelector(s);
q('#initial').addEventListener('animationend',e=>e.target.remove(),{once:true});
q('#s14').addEventListener('pointerenter',e=>e.target.style.backgroundColor='rgb(200, 70, 30)');
q('#s14').addEventListener('pointerleave',e=>e.target.style.backgroundColor='');
q('#group').addEventListener('click',e=>{if(e.target.id==='t25')q('#menu').hidden=false;});
q('#u36').addEventListener('click',()=>{history.pushState({},'','#detail');});
let c=q('#v47'), g=c.getContext('2d');
function paint(color){g.fillStyle=color;g.fillRect(0,0,c.width,c.height)}
paint('#224455');c.addEventListener('click',()=>paint('#ff7700'));
c.addEventListener('pointermove',()=>{if(matchMedia('(hover:hover)').matches)paint('#bb2222')});
c.addEventListener('pointerleave',()=>paint('#224455'));
let shadow=q('#host').attachShadow({mode:'open'});
shadow.innerHTML='<button id="x69" style="height:42px;width:160px">Shadow</button><div id="shadow-result" hidden>Open</div>';
shadow.querySelector('button').addEventListener('click',()=>shadow.querySelector('div').hidden=false);
document.querySelector('button:not([id])').addEventListener('click',()=>q('#challenge').hidden=false);
new IntersectionObserver(entries=>{for(const e of entries) if(e.isIntersecting)e.target.classList.add('visible')}).observe(q('#reveal'));
</script></body></html>"""
FRAME_HTML = """<!doctype html><html><body style="margin:0"><button id="y70">Frame</button>
<div id="frame-result" hidden>Open</div><script>document.querySelector('button').onclick=()=>document.querySelector('div').hidden=false;</script></body></html>"""

# Scoring only; not used to discover candidates or choose actions.
CORE = {("t25","activate"): "delegated menu", ("u36","activate"): "SPA URL",
        ("v47","activate"): "canvas", ("x69","activate"): "open shadow",
        ("y70","activate"): "same-origin iframe", ("@page","scroll"): "scroll reveal"}
PC = {("p71","hover"): "CSS transform", ("q82","hover"): "CSS only hover",
      ("r93","hover"): "pseudo element", ("s14","hover"): "JS pointer",
      ("v47","hover"): "canvas pointer"}
CHALLENGE = {("@idless-button","activate"): "idless button"}
NEGATIVE = {("w58","activate"), ("w58","hover")}


def evaluate(report, device):
    expected = {**CORE, **(PC if device=="pc" else {})}
    probes = report["probes"]
    observed = {(p["target"], p["action"]) for p in probes if p["status"]=="observed"}
    actual = {(p["target"], p["action"]): p for p in probes}
    # Verify the effect-specific evidence, not merely any unrelated change.
    def correct(key):
        p = actual.get(key, {})
        if p.get("status") != "observed":
            return False
        name = expected[key]
        if name == "delegated menu": return "menu" in p["changed_ids"]
        if name == "SPA URL": return p["url_changed"]
        if name in ("canvas", "canvas pointer"): return (p["canvas_pixel_ratio"] or 0) > 0.02
        if name == "open shadow": return "shadow-result" in p["changed_ids"]
        if name == "same-origin iframe": return "frame-result" in p["changed_ids"]
        if name == "scroll reveal": return "reveal" in p["changed_ids"] and p["scroll_delta"] > 0
        if name == "CSS transform": return ":transform" in p["style_changes"]
        if name == "CSS only hover": return ":background-color" in p["style_changes"]
        if name == "pseudo element": return "::after:opacity" in p["style_changes"]
        if name == "JS pointer": return ":background-color" in p["style_changes"]
        return False
    passed = {key for key in expected if correct(key)}
    # Unexpected effects are not silently treated as false positives: e.g. hover can
    # occur as part of a click, and must be reviewed against the action definition.
    challenge_hits = {k for k in observed if k[0].startswith("@path:") and k[1]=="activate"
                      and "challenge" in actual[k]["changed_ids"]}
    challenge_pass = len(challenge_hits)==1
    unexpected = observed - passed - challenge_hits
    negatives = NEGATIVE if device=="pc" else {("w58","activate")}
    negative_pass = all(actual.get(k,{}).get("status")=="no_change_observed" for k in negatives)
    initial = any(e.get("animation_name")=="arrival" for e in report["initial"]["events"])
    unverified = [p for p in probes if p["status"]=="unverified"]
    limited = any(report["discovery"][k] for k in ("omitted_nodes","omitted_actions","omitted_stylesheets","duplicate_id_rows","idless_unresolved"))
    errors = len(report["initial"]["errors"]) + sum(len(p.get("protocol_errors",[])) for p in probes)
    dropped = report["initial"]["dropped_events"] + sum(p.get("dropped_events",0) for p in probes)
    cases = [{"target": k[0], "action": k[1], "effect": v, "pass": k in passed}
             for k,v in expected.items()]
    return {"core_pass": len(passed), "core_total":len(expected),
            "all_known_pass":len(passed)+int(challenge_pass), "all_known_total":len(expected)+len(CHALLENGE),
            "cases":cases, "challenge_pass":challenge_pass,
            "challenge_matches":[list(k) for k in sorted(challenge_hits)],
            "challenge_misses":[] if challenge_pass else [{"target":k[0],"action":k[1],"effect":v} for k,v in CHALLENGE.items()],
            "negative_pass":negative_pass,"initial_animation":initial,
            "unexpected_observations":[list(k) for k in sorted(unexpected)],
            "unverified":len(unverified), "protocol_errors":errors,"dropped_events":dropped,
            "status":"PASS" if len(passed)==len(expected) and challenge_pass and negative_pass and initial and
                     not unverified and not limited and not errors and not dropped else "FAIL"}


def run(device, executable=None):
    start=time.monotonic()
    with sync_playwright() as p:
        browser=p.chromium.launch(**({"executable_path":executable} if executable else {}))
        try:
            context=browser.new_context(**context_options(p,device))
            try:
                def route(r):
                    if r.request.is_navigation_request() and r.request.url in (URL,FRAME):
                        r.fulfill(status=200,content_type="text/html",
                                  body=HTML if r.request.url==URL else FRAME_HTML)
                    else:
                        r.abort()
                context.route("**/*",route)
                result=explore(context,device,URL)
                result["device"]=device
                result["browser_version"]=browser.version
                result["evaluation"]=evaluate(result,device)
                result["elapsed_seconds"]=round(time.monotonic()-start,3)
                return result
            finally:
                context.close()
        finally:
            browser.close()


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--device",choices=("pc","mobile"),required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--chromium-executable")
    args=p.parse_args()
    args.output.mkdir(parents=True,exist_ok=False)
    report=run(args.device,args.chromium_executable)
    path=args.output/"evidence.json"
    path.write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    print(json.dumps({"device":args.device,"evaluation":report["evaluation"],
                      "candidates":len(report["probes"]),"elapsed_seconds":report["elapsed_seconds"],
                      "bytes":path.stat().st_size},ensure_ascii=False))
    raise SystemExit(0 if report["evaluation"]["status"]=="PASS" else 1)
