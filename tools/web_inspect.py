"""Phase 01: untruncated, read-only CDP evidence for an already isolated Page.

Fixture-only CLI; not a crawler, recorder, Capture Plan or production Skill.
Callers own browser/network isolation and authorization. No arbitrary evaluation,
script-source export, cookies, response bodies, or persistent browser profiles.
"""
import argparse
import json
import time
from collections import Counter
from pathlib import Path

STYLES = ("display", "position", "visibility", "opacity", "transform",
          "background-color", "color", "transition-property",
          "transition-duration", "animation-name", "animation-duration")


def normalize_snapshot(raw):
    strings = raw["strings"]

    def string(index):
        return strings[index] if 0 <= index < len(strings) else ""

    rows = []
    count = 0
    for doc_index, doc in enumerate(raw["documents"]):
        nodes, layout = doc["nodes"], doc["layout"]
        for i, node in enumerate(layout["nodeIndex"]):
            if nodes["nodeType"][node] != 1:
                continue
            bounds = layout["bounds"][i]
            if bounds[2] <= 0 or bounds[3] <= 0:
                continue
            count += 1
            attrs = nodes["attributes"][node]
            attrs = {string(k): string(v) for k, v in zip(attrs[::2], attrs[1::2])}
            rows.append({
                "document_index": doc_index,
                "backend_node_id": nodes["backendNodeId"][node],
                "tag": string(nodes["nodeName"][node]).lower(),
                "id": attrs.get("id", ""),
                "role": attrs.get("role", ""),
                "bounds_document_css_px": bounds,
                "style": dict(zip(STYLES, map(string, layout["styles"][i]))),
            })
    return {"layout_rows": rows, "layout_count": count,
            "omitted_rows": count - len(rows),
            "document_count": len(raw["documents"])}


class Inspector:
    def __init__(self, context, page):
        self.session = context.new_cdp_session(page)
        self.start = time.monotonic()
        self.events = []
        self.event_counts = Counter()
        # Retained for report compatibility: no application-imposed event truncation.
        self.dropped_events = 0
        self.capabilities = {}
        self.errors = []
        self.page = page

    def call(self, method, params=None):
        try:
            result = self.session.send(method, params or {})
        except Exception as exc:
            self.capabilities[method] = False
            # Keep only exception type, not raw response or possibly sensitive URL.
            self.errors.append({"method": method, "error": type(exc).__name__})
            return None
        self.capabilities[method] = True
        return result

    def event(self, name, value):
        self.event_counts[name] += 1
        self.events.append({"event": name, "received_ms": round(
            (time.monotonic() - self.start) * 1000, 2), **value})

    def start_monitoring(self):
        # Subscribe before first navigation and before enabling event domains.
        extractors = {
            "Animation.animationStarted": lambda p: {
                "animation_name": p["animation"].get("name", ""),
                "animation_type": p["animation"].get("type")},
            "Page.lifecycleEvent": lambda p: {"name": p["name"], "frame_id": p["frameId"]},
            "Page.frameNavigated": lambda p: {"frame_id": p["frame"]["id"],
                                             "main_frame": "parentId" not in p["frame"]},
            "Page.navigatedWithinDocument": lambda p: {"frame_id": p["frameId"],
                                                        "navigation_type":p.get("navigationType")},
            "Network.requestWillBeSent": lambda p: {"type": p.get("type")},
            "Network.loadingFinished": lambda p: {},
            "Network.loadingFailed": lambda p: {"type": p.get("type")},
        }
        for name, extractor in extractors.items():
            self.session.on(name, lambda payload, n=name, f=extractor: self.event(n, f(payload)))
        for domain in ("DOM", "CSS", "Accessibility", "Page", "Network", "Animation"):
            self.call(domain + ".enable")
        self.call("Page.setLifecycleEventsEnabled", {"enabled": True})

    def snapshot(self):
        raw = self.call("DOMSnapshot.captureSnapshot", {
            "computedStyles": list(STYLES), "includeDOMRects": True})
        ax = self.call("Accessibility.getFullAXTree")
        metrics = self.call("Page.getLayoutMetrics")
        return {
            "structure": normalize_snapshot(raw) if raw is not None else None,
            "ax_roles": dict(Counter(n.get("role", {}).get("value", "unknown")
                                     for n in ax["nodes"] if not n.get("ignored"))) if ax is not None else None,
            "metrics": {k: metrics[k] for k in ("cssLayoutViewport", "cssVisualViewport",
                                               "cssContentSize") if k in metrics} if metrics is not None else None,
        }

    def focus(self, selector):
        # Only an explicit selector from the trusted fixture runner, never page instructions.
        doc = self.call("DOM.getDocument", {"depth": 0})
        if doc is None:
            return None
        node = self.call("DOM.querySelector", {"nodeId": doc["root"]["nodeId"],
                                               "selector": selector})
        if not node or not node["nodeId"]:
            return None
        node_id = node["nodeId"]
        computed = self.call("CSS.getComputedStyleForNode", {"nodeId": node_id})
        matched = self.call("CSS.getMatchedStylesForNode", {"nodeId": node_id})
        remote = self.call("DOM.resolveNode", {"nodeId": node_id})
        listeners = None
        if remote and remote["object"].get("objectId"):
            object_id = remote["object"]["objectId"]
            try:
                result = self.call("DOMDebugger.getEventListeners", {"objectId": object_id})
                if result is not None:
                    listeners = sorted({x["type"] for x in result["listeners"]})
            finally:
                self.call("Runtime.releaseObject", {"objectId": object_id})
        selectors = None if matched is None else [
            x["rule"]["selectorList"]["text"]
            for x in matched.get("matchedCSSRules", [])]
        return {"selector": selector,
                "computed": None if computed is None else {
                    x["name"]: x["value"] for x in computed["computedStyle"] if x["name"] in STYLES},
                "matched_selectors": selectors, "listener_types": listeners}

    def report(self):
        # Freeze at report time, before context.close() can dispatch more callbacks.
        # Counts describe exactly this event sequence, not a live mutable list.
        events = [dict(event) for event in self.events]
        counts = dict(Counter(event["event"] for event in events))
        return {"capabilities": dict(self.capabilities), "errors": [dict(e) for e in self.errors],
                "event_counts": counts, "events": events,
                "event_count": len(events),
                "dropped_events": self.dropped_events,
                "time_basis": "host monotonic event receipt, not video PTS or presentation time",
                "capture_boundary": "report snapshot; excludes later callbacks"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", action="store_true", required=True,
                        help="only the bundled isolated synthetic fixture is permitted")
    parser.add_argument("--device", choices=("pc", "mobile"), required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--chromium-executable", help="optional installed Chromium executable")
    args = parser.parse_args()
    from cdp_inspector_fixture import run_fixture
    report = run_fixture(args.device, args.chromium_executable)
    args.output.mkdir(parents=True, exist_ok=False)
    path = args.output / "evidence.json"
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"path": str(path), "checks": report["checks"],
                      "status": report["status"]}, ensure_ascii=False))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
