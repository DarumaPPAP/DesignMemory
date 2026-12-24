"""Convert recorded graph observations into an unapproved Capture Plan v1."""
import hashlib
import json

from capture_plan import (DEFAULT_RECORDING_END, PENDING_INPUT, PENDING_SCROLL_END,
                          scroll_recording, validate_plan)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode()).hexdigest()


def pointer_value(document, pointer):
    value = document
    for part in pointer[1:].split("/") if pointer else []:
        key = part.replace("~1", "/").replace("~0", "~")
        value = value[int(key)] if isinstance(value, list) else value[key]
    return value


def action_step(action, destination, device, expected_state=None):
    kind = action["action"]
    locator = None
    identity = None
    if kind in ("activate", "ui_activate", "hover"):
        ui = action.get("ui")
        kind = "hover" if kind == "hover" or (ui and ui["kind"] == "tooltip") else (
            "tap" if device == "mobile" else "click")
        if ui:
            locator = json.dumps({"frame": ui["frame"], "selector": ui["selector"]}, ensure_ascii=False)
            identity = ui["identity"]
        elif action.get("replay"):
            locator = json.dumps(action["replay"], ensure_ascii=False)
            identity = digest(action["identity"]) if action.get("identity") else None
        else:
            raise ValueError("observed input lacks a reusable locator")
    elif kind in ("scroll_navigation", "scroll"):
        kind = "swipe" if device == "mobile" else "scroll"
    else:
        raise ValueError("unsupported observed action")
    return {"action": kind, "target": json.dumps(action, ensure_ascii=False),
            "locator": locator, "identity_sha256": identity,
            "expected_url": destination["url"],
            "expected_state": expected_state or "Observed semantic state: " + destination["key"],
            "timeout_ms": 15000}


def draft_plan(raw):
    graph = json.loads(raw)
    if graph.get("schema_version") != 1 or graph.get("status") != "OBSERVED" or graph.get("initial_error"):
        raise ValueError("only a graph with an observed root can produce a draft")
    nodes = {node["id"]: node for node in graph["nodes"]}
    keys = {node["key"]: node for node in graph["nodes"]}
    root = nodes[graph["root"]]
    if root["url"] != graph["entry_url"] or root["path"]:
        raise ValueError("invalid root observation")
    graph_hash = hashlib.sha256(raw).hexdigest()
    evidence = {}
    tasks = []
    discoveries = []
    detail_by_state = {}
    recording_by_path = {}
    limitations = ["Observation is not independent replay of the final task or capture approval.",
                   "Exact states and locators must be revalidated at acquisition."]
    unexplored = ["Complete site coverage has not been established.",
                  "Inspect graph.json for unverified operations, unexpanded frontiers and omitted candidates."]
    for url in sorted(set(graph["allowed_urls"]) - {node["url"] for node in nodes.values()}):
        unexplored.append("Allowed but not observed: " + url)
    for node in nodes.values():
        for url in node.get("candidate_stats", {}).get("unapproved_navigation", []):
            message = "Candidate outside navigation scope: " + url
            if message not in unexplored:
                unexplored.append(message)

    def ref(pointer):
        pointer_value(graph, pointer)
        if pointer not in evidence:
            evidence[pointer] = {"id": "evidence-" + str(len(evidence)),
                                 "source": "graph.json", "sha256": graph_hash,
                                 "json_pointer": pointer, "observed_at": graph["observed_at"]}
        return evidence[pointer]["id"]

    def node_ref(node):
        return ref("/nodes/" + str(graph["nodes"].index(node)))

    def path(node):
        return [action_step(step["action"], keys[step["expected_key"]], graph["device"])
                for step in node["path"]]

    def task(kind, node, purpose, evidence_ids, *, steps=None, region="document", discovery_id=None):
        static = kind in ("full_page", "detail", "variant_image")
        item = {"id": "task-" + str(len(tasks)), "required": True, "kind": kind,
                "purpose": purpose, "entry_url": root["url"], "target_url": node["url"],
                "region": region, "state": "Observed semantic state: " + node["key"],
                "variant": None, "preconditions": ["Isolated authorized context; normal page.",
                                                    "Revalidate observed path and state."],
                "steps": path(node) if steps is None else steps,
                "replay": "not_checked",
                "start_condition": "Before initial navigation or the relevant input." if kind == "recording"
                                   else "Reach and visually verify the intended state.",
                "end_condition": DEFAULT_RECORDING_END
                                 if kind == "recording" else "Obtain the planned material in the intended state.",
                "quality_conditions": ["Local Codex / Windows / OBS WGC", "Continuous playback and operation log"]
                                      if kind == "recording" else
                                      ["Normal page gate", "Full Page First + Detail where applicable"],
                "discovery_ids": [discovery_id] if discovery_id else [],
                "evidence_ids": list(dict.fromkeys(evidence_ids)), "limitations": list(limitations),
                "capture_set_id": "set-" + node["id"] if static else None}
        if scroll_recording(item):
            item["end_condition"] = PENDING_SCROLL_END
            item["steps"] = [{**step, "target": PENDING_INPUT + step["target"]}
                             if step["action"] in ("scroll", "swipe") else step for step in item["steps"]]
            item["quality_conditions"].append("Verify the intended framing after settling and no overshoot during playback.")
        tasks.append(item)
        return item

    def recording(node, purpose, ids, steps, did):
        key = digest([node["key"], steps])
        if key not in recording_by_path:
            recording_by_path[key] = task("recording", node, purpose, ids, steps=steps, discovery_id=did)
        return recording_by_path[key]

    # One baseline Full Page + Detail set per observed URL. Additional UI
    # states are proposed only when backed by a verified discovery.
    seen_urls = set()
    for node in graph["nodes"]:
        if node["url"] in seen_urls:
            continue
        seen_urls.add(node["url"])
        task("full_page", node, "Page layout baseline", [node_ref(node)])
        detail_by_state[node["id"]] = task("detail", node, "Page detail baseline", [node_ref(node)])

    for candidate in graph.get("discoveries", []):
        did = candidate["id"]
        pointers = [entry["ref"].split("#", 1)[1] for entry in candidate["evidence"]]
        ids = list(dict.fromkeys(ref(pointer) for pointer in pointers))
        item = {"id": did, "evidence_ids": ids, "disposition": "deferred",
                "reason": "Review observed appearance, relevance and replay feasibility: " + candidate["phenomenon"],
                "task_ids": [], "duplicate_of": None}
        selected = None
        phenomenon = candidate["phenomenon"]
        # A verified UI state supplies a static detail candidate; no claim
        # that a change is intentional, aesthetically valuable or animated.
        if phenomenon == "verified_ui_effect":
            edge = pointer_value(graph, pointers[0])
            if edge.get("to") in nodes and edge.get("interaction", {}).get("effect_verified"):
                destination = nodes[edge["to"]]
                if edge["to"] == edge["from"]:
                    # E.g. a tooltip is deliberately excluded from the persistent
                    # signature. A baseline screenshot would not prove its effect.
                    steps = path(destination) + [action_step(edge["action"], destination, graph["device"],
                                "Reobserve the verified transient UI effect.")]
                    selected = recording(destination, "Observe transient UI effect", ids, steps, did)
                else:
                    selected = detail_by_state.get(destination["id"])
                    if selected is None:
                        selected = task("detail", destination, "Observed UI state detail",
                                        [node_ref(destination), *ids], discovery_id=did)
                        detail_by_state[destination["id"]] = selected
        # A motion observation is a reason to propose continuous recording,
        # not evidence of exact duration or author intent.
        elif phenomenon == "initial_animation_event":
            selected = recording(root, "Observe initial animation continuously", ids, [], did)
        elif phenomenon in ("action_window_animation_event", "scroll_navigation", "viewport_pixel_difference"):
            parts = pointers[0].split("/")
            if len(parts) >= 3 and parts[1] == "edges":
                edge = graph["edges"][int(parts[2])]
                if edge.get("to") in nodes:
                    destination = nodes[edge["to"]]
                    source = nodes[edge["from"]]
                    steps = path(source) + [action_step(edge["action"], destination, graph["device"])]
                    selected = recording(destination, "Observe transition or motion candidate", ids, steps, did)
        elif phenomenon in ("sampled_hover", "sampled_scroll"):
            parts = pointers[0].split("/")
            if len(parts) >= 3 and parts[1] == "motion_probes":
                probe = graph["motion_probes"][int(parts[2])]
                if probe["status"] == "observed":
                    source = nodes[probe["from"]]
                    steps = path(source) + [action_step(probe["action"], source, graph["device"],
                                                        "Reobserve the sampled motion; verify actual effect.")]
                    selected = recording(source, "Observe sampled motion continuously", ids, steps, did)
        if selected is not None:
            selected["discovery_ids"] = list(dict.fromkeys([*selected["discovery_ids"], did]))
            selected["evidence_ids"] = list(dict.fromkeys([*selected["evidence_ids"], *ids]))
            item.update(disposition="adopted", reason="Proposed material based on observed graph; user review required.",
                        task_ids=[selected["id"]])
        discoveries.append(item)

    plan = {"schema_version": 1, "plan_id": "explore-" + graph_hash[:24], "revision": 1,
            "previous_plan_sha256": None, "device": graph["device"], "viewport": graph["viewport"],
            "entry_url": graph["entry_url"], "allowed_urls": graph["allowed_urls"],
            "scope": "Observed public website within explicitly permitted URLs; unapproved draft.",
            "unexplored": unexplored, "evidence": list(evidence.values()), "discoveries": discoveries,
            "tasks": tasks, "static_only_reason": None if any(t["kind"] == "recording" for t in tasks) else
            "No supported recording candidate selected by the generator; review deferred candidates and explicitly approve video necessity before capture.",
            "revision_reason": None, "changed_tasks": []}
    validate_plan(plan)
    return plan
