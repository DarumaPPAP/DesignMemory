"""Fixture-only bounded candidate discovery and action probes.

No arbitrary URLs, writes to library, or supplied selectors/action lists.
Unique IDs and generated light-DOM paths are fixture replay locators, not production state identities.
"""
import io
import json
import re
import time
from collections import Counter

from PIL import Image, ImageChops
from web_inspect import Inspector

MAX_NODES = 64
MAX_ACTIONS = 32
POINTER = {"mouseenter", "mouseover", "mousemove", "pointerenter", "pointerover", "pointermove"}
CLICK = {"click", "pointerdown", "pointerup", "touchstart", "touchend"}
VISUAL = ("display", "visibility", "opacity", "transform", "background-color", "color")
ID = re.compile(r"^[A-Za-z][A-Za-z0-9_-]{0,79}$")


def attach(context, page):
    inspector = Inspector(context, page)
    sheets = set()
    inspector.session.on("CSS.styleSheetAdded", lambda p: sheets.add(p["header"]["styleSheetId"]))
    inspector.start_monitoring()
    return inspector, sheets


def layout(inspector):
    result = inspector.snapshot()["structure"]
    if result is None:
        raise RuntimeError("DOMSnapshot unavailable")
    return result


def listeners(inspector, backend):
    remote = inspector.call("DOM.resolveNode", {"backendNodeId": backend})
    if not remote or not remote["object"].get("objectId"):
        return None
    obj = remote["object"]["objectId"]
    try:
        result = inspector.call("DOMDebugger.getEventListeners", {"objectId": obj})
        return None if result is None else sorted({item["type"] for item in result["listeners"]})
    finally:
        inspector.call("Runtime.releaseObject", {"objectId": obj})


def generated_locator(inspector, backend):
    remote = inspector.call("DOM.resolveNode", {"backendNodeId": backend})
    if not remote or not remote["object"].get("objectId"):
        return None
    obj = remote["object"]["objectId"]
    try:
        # Fixed read-only function. Do not execute page-provided JavaScript.
        data = inspector.call("Runtime.callFunctionOn", {
            "objectId": obj, "returnByValue": True,
            "functionDeclaration": """function() {
                if (!(this.getRootNode() instanceof Document)) return null;
                let parts=[], node=this;
                while(node && node.nodeType===1) {
                    let index=1, p=node.previousElementSibling;
                    while(p) {if(p.localName===node.localName) index++; p=p.previousElementSibling;}
                    parts.unshift(CSS.escape(node.localName)+':nth-of-type('+index+')');
                    node=node.parentElement;
                }
                return {selector:parts.join(' > '),url:this.ownerDocument.URL,tag:this.localName};
            }"""})
        if data is None or "exceptionDetails" in data:
            return None
        return data["result"].get("value")
    finally:
        inspector.call("Runtime.releaseObject", {"objectId": obj})


def discover(inspector, sheets, device):
    structure = layout(inspector)
    hover_ids = set()
    # Deliberately limited selector heuristic; never execute stylesheet text.
    for sid in sorted(sheets)[:20]:
        result = inspector.call("CSS.getStyleSheetText", {"styleSheetId": sid})
        if result is not None:
            hover_ids.update(re.findall(r"#([A-Za-z][A-Za-z0-9_-]{0,79})\s*:hover\b",
                                        result["text"][:200000]))
    rows = structure["layout_rows"]
    ids = Counter(row["id"] for row in rows if ID.fullmatch(row["id"]))
    candidates, unknown = [], []
    eligible = [row for row in rows if (row["id"] and ID.fullmatch(row["id"]) and ids[row["id"]] == 1)
                or (not row["id"] and row["tag"] in ("button","a","canvas"))]
    idless_unresolved = 0
    for row in eligible[:MAX_NODES]:
        target = row["id"]
        replay = None
        if not target:
            replay = generated_locator(inspector, row["backend_node_id"])
            if not replay:
                idless_unresolved += 1
                unknown.append({"reason":"idless locator unavailable","tag":row["tag"]})
                continue
            target = "@path:" + replay["url"] + ":" + replay["selector"]
        types = listeners(inspector, row["backend_node_id"])
        if types is None:
            unknown.append({"id": target, "reason": "listener inspection unavailable"})
        types = set(types or [])
        semantic = row["tag"] in ("button", "a", "canvas") or row["role"] in ("button", "link", "tab")
        transition = any(x.strip() not in ("0s", "0ms", "") for x in
                         row["style"].get("transition-duration", "").split(","))
        if device == "pc" and (semantic or transition or target in hover_ids or types & POINTER):
            candidates.append({"target": target, "action": "hover", "tag": row["tag"],
                               "document_index": row["document_index"], "replay": replay,
                               "signals": sorted(types & POINTER) + (["semantic"] if semantic else []) +
                               (["transition"] if transition else []) +
                               (["simple_id_hover_rule"] if target in hover_ids else [])})
        if semantic or types & CLICK:
            candidates.append({"target": target, "action": "activate", "tag": row["tag"],
                               "document_index": row["document_index"], "replay": replay,
                               "signals": sorted(types & CLICK) + (["semantic"] if semantic else [])})
    # Main-document scroll is a bounded exploratory action, not a claim of full-page coverage.
    metrics = inspector.call("Page.getLayoutMetrics") or {}
    if metrics.get("cssContentSize", {}).get("height", 0) > metrics.get("cssLayoutViewport", {}).get("clientHeight", 0):
        candidates.append({"target": "@page", "action": "scroll", "tag": "document",
                           "document_index": 0, "signals": ["scrollable_document"]})
    idless = sum(row["tag"] in ("button", "a", "canvas") and not row["id"] for row in rows)
    return {"candidates": candidates[:MAX_ACTIONS], "omitted_actions": max(0, len(candidates)-MAX_ACTIONS),
            "omitted_nodes": max(0, len(eligible)-MAX_NODES) + structure["omitted_rows"],
            "idless_semantic_rows": idless, "idless_unresolved": idless_unresolved, "duplicate_id_rows": sum(v for v in ids.values() if v > 1),
            "unknown": unknown, "document_count": structure["document_count"],
            "omitted_stylesheets": max(0, len(sheets)-20), "hover_rule_ids": sorted(hover_ids)}


def locator(page, candidate):
    # Fixture IDs are globally unique and checked before replay, including open shadow roots.
    matches = []
    target = candidate["target"]
    replay = candidate.get("replay")
    for frame in page.frames:
        if replay and frame.url != replay["url"]:
            continue
        loc = frame.locator(replay["selector"] if replay else '[id=' + json.dumps(target) + ']')
        count = loc.count()
        if count:
            matches.extend([loc.nth(i) for i in range(count)])
    if len(matches) != 1:
        raise ValueError("locator not unique")
    loc = matches[0]
    if loc.evaluate("el => el.localName") != candidate["tag"]:
        raise ValueError("replay tag mismatch")
    return loc


def state(inspector):
    result = layout(inspector)
    if result["omitted_rows"]:
        raise ValueError("state snapshot truncated")
    # Same-document state comparison; no geometry or ephemeral backend IDs in signature.
    return {row["id"]: [row["tag"], *[row["style"].get(prop) for prop in VISUAL]]
            for row in result["layout_rows"] if row["id"]}


def diff(a, b):
    return sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))


def target_style(loc):
    return loc.evaluate("""el => {
        const props = ['display','visibility','opacity','transform','background-color','color','content'];
        return ['', '::before', '::after'].map(p => {
            const s = getComputedStyle(el, p || null);
            return Object.fromEntries(props.map(k => [k, s.getPropertyValue(k)]));
        });
    }""")


def crop(page, box):
    raw = page.screenshot(timeout=5000, scale="css")
    with Image.open(io.BytesIO(raw)) as image:
        x, y, w, h = [box[k] for k in ("x", "y", "width", "height")]
        coords = (round(x), round(y), round(x+w), round(y+h))
        if coords[0] < 0 or coords[1] < 0 or coords[2] > image.width or coords[3] > image.height:
            raise ValueError("canvas outside viewport")
        return image.convert("RGB").crop(coords)


def changed_pixels(a, b):
    if a.size != b.size:
        raise ValueError("crop changed dimensions")
    delta = ImageChops.difference(a, b)
    return sum(max(p) > 8 for p in delta.getdata()) / (a.width * a.height)


def touch_scroll(inspector, page):
    # Real touch input on a clear right-side lane of the synthetic fixture.
    # No scrollTo/evaluate mutation. Hold before release to limit fling.
    for _ in range(2):
        def send(kind, points):
            if inspector.call("Input.dispatchTouchEvent", {"type":kind,"touchPoints":points}) is None:
                raise ValueError("touch dispatch unavailable")
        send("touchStart",[{"x":350,"y":700}])
        for i in range(1,21):
            send("touchMove",[{"x":350,"y":700-i*25}])
            page.wait_for_timeout(16)
        page.wait_for_timeout(100)
        send("touchEnd",[])
        page.wait_for_timeout(200)


def probe(context, page, candidate, device, url):
    start = time.monotonic()
    inspector, _ = attach(context, page)
    page.goto(url, wait_until="load", timeout=10000)
    page.wait_for_timeout(400)  # Fixture only; not a production ready predicate.
    action, target = candidate["action"], candidate["target"]
    loc = None if target == "@page" else locator(page, candidate)
    if loc:
        loc.scroll_into_view_if_needed(timeout=4000)
    if device == "pc":
        page.mouse.move(0, 0)
    page.wait_for_timeout(150)
    before = state(inspector)
    style_before = target_style(loc) if loc else None
    initial_url = page.url
    box = loc.bounding_box() if loc and candidate["tag"] == "canvas" else None
    pixels = crop(page, box) if box else None
    event_start = len(inspector.events)
    offset = page.evaluate("scrollY")
    if action == "hover":
        loc.hover(timeout=4000)
    elif action == "activate":
        loc.tap(timeout=4000) if device == "mobile" else loc.click(timeout=4000)
    elif action == "scroll":
        if device == "pc":
            page.mouse.move(5, 100)
            page.mouse.wheel(0, 850)
        else:
            touch_scroll(inspector, page)
    # Sample intermediate and final states; no guarantee of all transient changes.
    samples = []
    style_changes = set()
    for wait in (0, 70, 180):
        if wait:
            page.wait_for_timeout(wait)
        now = state(inspector)
        changed = diff(before, now)
        samples.append({"wait_increment_ms": wait, "changed_ids": changed})
        if loc:
            after = target_style(loc)
            for i, (a, b) in enumerate(zip(style_before, after)):
                for prop in a.keys() | b.keys():
                    if a.get(prop) != b.get(prop):
                        style_changes.add(("", "::before", "::after")[i] + ":" + prop)
    ratio = changed_pixels(pixels, crop(page, box)) if pixels else None
    event_types = Counter(x["event"] for x in inspector.events[event_start:])
    animation_events = [e.get("animation_name") for e in inspector.events[event_start:]
                        if e["event"] == "Animation.animationStarted"]
    url_changed = page.url != initial_url
    scroll_delta = page.evaluate("scrollY") - offset
    changed_ids = sorted({k for sample in samples for k in sample["changed_ids"]})
    # Pixel evidence is target-local only for canvas; scroll movement itself is not an effect.
    observed = bool(changed_ids or style_changes or url_changed or (ratio is not None and ratio > 0.02))
    if action == "scroll" and abs(scroll_delta) < 20:
        raise ValueError("scroll did not advance")
    if action == "hover":
        page.mouse.move(0, 0)
        page.wait_for_timeout(150)
    return {**candidate, "status": "observed" if observed else "no_change_observed",
            "changed_ids": changed_ids, "style_changes": sorted(style_changes), "samples": samples,
            "canvas_pixel_ratio": ratio, "url_changed": url_changed, "scroll_delta": scroll_delta,
            "animation_events": animation_events, "event_types": dict(event_types),
            "protocol_errors": inspector.errors, "dropped_events": inspector.dropped_events,
            "elapsed_seconds": round(time.monotonic()-start, 3)}


def explore(context, device, url):
    page = context.new_page()
    try:
        inspector, sheets = attach(context, page)
        page.goto(url, wait_until="load", timeout=10000)
        page.wait_for_timeout(400)
        discovery = discover(inspector, sheets, device)
        initial = inspector.report()
    finally:
        page.close()
    results = []
    for candidate in discovery["candidates"]:
        page = context.new_page()
        try:
            results.append(probe(context, page, candidate, device, url))
        except Exception as exc:
            results.append({**candidate, "status": "unverified", "reason": type(exc).__name__ + ": " + str(exc)[:160]})
        finally:
            page.close()
    return {"discovery": discovery, "initial": initial, "probes": results,
            "limitations": ["fixture-only; bounded unique IDs and light-DOM paths for idless semantic elements",
                            "same-origin iframe and open shadow roots only",
                            "fresh page per action; no multi-step graph traversal",
                            "sampled states and canvas crop; no continuous motion guarantee",
                            "simple #id:hover CSS heuristic, not a general CSS parser"]}
