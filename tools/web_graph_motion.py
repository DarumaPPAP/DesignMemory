"""Motion evidence attached to a graph state, never a production recording.

Passive action windows reference the original CDP event report. Active probes
are optional, independently replayed, and use normal input only.
"""
import time
from web_explore import locator, target_style, diff
from web_inspect import normalize_snapshot, STYLES

STYLE_KEYS=("display","visibility","opacity","transform","background-color","color")
WAITS=(0,100,250)


def event_window(events,start,end):
    indexes=[i for i in range(start,end) if events[i]["event"]=="Animation.animationStarted"]
    return {"start_index":start,"end_index_exclusive":end,
            "animation_event_indexes":indexes,
            "status":"animation_event_observed" if indexes else "no_animation_event_observed",
            "time_basis":"host monotonic receipt; not recording PTS",
            "causality":"temporal association only"}


def candidates(page,actions,device):
    # Only already-authorized graph actions are eligible targets. On a real
    # site these are public allowlisted anchors; never activate arbitrary UI.
    result=[]
    if device=="pc":
        for action in actions:
            if action["action"]=="activate":
                result.append({**action,"action":"hover"})
    metrics=page.evaluate("() => ({height:document.scrollingElement.scrollHeight, viewport:innerHeight})")
    if metrics["height"]>metrics["viewport"]:
        result.append({"target":"@page","action":"scroll","tag":"document","id":"","destination":None})
    return result


def styles(inspector):
    raw=inspector.call("DOMSnapshot.captureSnapshot",{"computedStyles":list(STYLES)})
    if raw is None:
        raise ValueError("motion snapshot unavailable")
    rows=normalize_snapshot(raw)["layout_rows"]
    # Only same-document, same-session comparison; no raw CSS content/text/URLs.
    from web_state_graph import digest
    return {str(row["backend_node_id"]):{"tag":row["tag"],"id_hash":digest(row["id"]),
              "styles":{k:row["style"].get(k) for k in STYLE_KEYS}}
            for row in rows if row["document_index"]==0}


def target_fingerprint(loc):
    from web_state_graph import digest
    return [{k:(digest(v) if k=="content" else v) for k,v in item.items()}
            for item in target_style(loc)]


def target_changes(before,after):
    if before is None or after is None:
        return []
    return sorted((prefix+":"+key) for prefix,a,b in zip(("","::before","::after"),before,after)
                  for key in a.keys()|b.keys() if a.get(key)!=b.get(key))


def swipe(inspector,page,points=None):
    # Actual touch gesture, relative to viewport, not fixed fixture coordinates.
    size=page.viewport_size
    if not size:
        raise ValueError("viewport unavailable")
    x=round(size["width"]*.9)
    start,end=points or ((x,round(size["height"]*.82)),(x,round(size["height"]*.18)))
    def send(kind,points):
        if inspector.call("Input.dispatchTouchEvent",{"type":kind,"touchPoints":points}) is None:
            raise ValueError("touch dispatch unavailable")
    send("touchStart",[{"x":start[0],"y":start[1]}])
    try:
        for n in range(1,21):
            send("touchMove",[{"x":round(start[0]+(end[0]-start[0])*n/20),
                               "y":round(start[1]+(end[1]-start[1])*n/20)}])
            page.wait_for_timeout(16)
        page.wait_for_timeout(100)
    finally:
        send("touchEnd",[])


def probe(page,inspector,action,device,policy):
    from web_graph_interaction import resolve_anchor,anchor_identity
    from web_state_graph import safe_url
    started=time.monotonic()
    initial_url=page.url
    loc=None
    if action["action"]=="hover":
        if device!="pc":
            raise ValueError("hover unavailable for device")
        if policy["fixture"]:
            loc=locator(page,action)
        else:
            loc,_=resolve_anchor(page,action)
            if not safe_url(page.url,policy["hosts"],policy["allowed_urls"]) or anchor_identity(loc)!=action["identity"]:
                raise ValueError("hover target identity or scope changed")
        # Scroll preparation is separate from the hover window.
        loc.scroll_into_view_if_needed(timeout=3500)
    if device=="pc":
        page.mouse.move(0,0)
    page.wait_for_timeout(100)
    offset=page.evaluate("scrollY")
    before=styles(inspector)
    before_target=target_fingerprint(loc) if loc else None
    def sample():
        if page.url!=initial_url:
            raise ValueError("unexpected navigation during motion probe")
        now=styles(inspector)
        changed=diff(before,now)
        after_target=target_fingerprint(loc) if loc else None
        return {"changed_backend_ids":changed,
                "style_deltas":[{"backend_id":k,"before":before.get(k),"after":now.get(k)} for k in changed],
                "target_style_changes":target_changes(before_target,after_target),
                "target_style_before":before_target,"target_style_after":after_target,
                "scroll_y":page.evaluate("scrollY"),
                "elapsed_ms":round((time.monotonic()-started)*1000,2)}
    idle_start=len(inspector.events)
    idle=[]
    for wait in WAITS:
        if wait:page.wait_for_timeout(wait)
        idle.append(sample())
    idle_end=len(inspector.events)
    # Re-baseline after the idle observation; preserve idle changes separately.
    before=styles(inspector)
    before_target=target_fingerprint(loc) if loc else None
    event_start=len(inspector.events)
    if action["action"]=="hover":
        loc.hover(timeout=3500)
    elif action["action"]=="scroll":
        if device=="pc":
            size=page.viewport_size
            page.mouse.move(round(size["width"]*.9),round(size["height"]*.5))
            page.mouse.wheel(0,round(size["height"]*.85))
        else:
            swipe(inspector,page)
    else:
        raise ValueError("unsupported motion action")
    samples=[]
    for wait in WAITS:
        if wait:page.wait_for_timeout(wait)
        samples.append(sample())
    event_end=len(inspector.events)
    changed={k for x in samples for k in x["changed_backend_ids"]}
    idle_changed={k for x in idle for k in x["changed_backend_ids"]}
    target={k for x in samples for k in x["target_style_changes"]}
    idle_target={k for x in idle for k in x["target_style_changes"]}
    delta=samples[-1]["scroll_y"]-offset
    if action["action"]=="scroll" and delta==0:
        raise ValueError("scroll did not advance")
    # Scroll displacement by itself is not a visual effect. Any change not seen
    # in the idle samples remains a candidate, never proof of causal mechanism.
    novel=bool((changed-idle_changed) or (target-idle_target))
    window=event_window(inspector.events,event_start,event_end)
    idle_window=event_window(inspector.events,idle_start,idle_end)
    observed=novel or (window["animation_event_indexes"] and not idle_window["animation_event_indexes"])
    leave=None
    if action["action"]=="hover":
        leave_start=len(inspector.events)
        page.mouse.move(0,0)
        page.wait_for_timeout(250)
        leave={"sample":sample(),"window":event_window(inspector.events,leave_start,len(inspector.events))}
    return {"status":"observed" if observed else "no_change_observed",
            "idle_samples":idle,"samples":samples,"idle_window":idle_window,"window":window,
            "target_style_changes":sorted(target),"idle_target_style_changes":sorted(idle_target),
            "novel_backend_ids":sorted(changed-idle_changed),"scroll_delta":delta,"leave":leave,
            "elapsed_seconds":round(time.monotonic()-started,3),
            "limitations":["finite observation samples, not continuous frames",
                           "idle comparison is not a causal proof","main document only",
                           "one viewport scroll gesture, not full-page coverage"]}
