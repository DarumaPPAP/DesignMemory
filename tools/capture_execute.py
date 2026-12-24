"""Collect approved static capture sets and hand off planned Local Codex recording."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import time
from urllib.parse import urldefrag, urlsplit

from capture_quality import VIEWPORT
from capture_web import capture, CaptureStateChanged
from material_gate import (STATIC, STATE_PREFIX, approved_job, local_path, make_reference,
                           require, json_pointer)
from capture_plan import _load, pending_scroll
from state_explorer import diagnostic_rows, route_request, scope
from web_explore import attach
from web_plan import action_step
from web_state_graph import apply, stable, safe_url

ROOT = Path(__file__).resolve().parents[1]


def write_new(path, value):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def observed_path(job, plan, task):
    # Use the fixed, hash-verified graph, not arbitrary JSON embedded in a step.
    if not task["steps"] and not task["state"].startswith(STATE_PREFIX):
        return None, []
    for evidence in plan["evidence"]:
        if evidence["id"] not in task["evidence_ids"]:
            continue
        graph, _ = _load(local_path(job, evidence["source"]))
        if not isinstance(graph, dict) or graph.get("schema_version") != 1 or graph.get("status") != "OBSERVED":
            continue
        node = json_pointer(graph, evidence["json_pointer"])
        if not isinstance(node, dict) or not all(k in node for k in ("id", "key", "url", "path")):
            continue
        if (graph["device"] != plan["device"] or graph["viewport"] != plan["viewport"]
                or graph["entry_url"] != task["entry_url"] or node["url"] != task["target_url"]
                or task["state"] != STATE_PREFIX + node["key"]):
            continue
        keys = {n["key"]: n for n in graph["nodes"]}
        root = next(n for n in graph["nodes"] if n["id"] == graph["root"])
        path = node["path"]
        if (all(p["action"]["action"] in ("activate", "ui_activate", "scroll_navigation") for p in path)
                and [action_step(p["action"], keys[p["expected_key"]], plan["device"]) for p in path] == task["steps"]):
            return root["key"], path
    raise ValueError("automatic replay requires a matching observed Graph path; collect manually")


def collect_set(job, plan, digest, tasks, resource_urls):
    task = tasks[0]
    require(plan["viewport"] == VIEWPORT[plan["device"]], "unsupported automatic viewport")
    require(all(t["region"] == "document" and t["variant"] is None for t in tasks),
            "regional/variant material needs explicit manual collection")
    root_key, path = observed_path(job, plan, task)
    entry, urls, resources = scope(task["entry_url"], plan["allowed_urls"], resource_urls)
    require(urls == set(plan["allowed_urls"]), "plan URL normalization changed scope")
    documents = {urldefrag(url).url for url in urls}
    hosts = {urlsplit(entry).hostname}
    blocked, diagnostics, locked = Counter(), Counter(), set()
    policy = {"fixture": False, "hosts": hosts, "allowed_urls": urls,
              "semantic_replay": True, "interaction_gate": True, "safe_ui": True,
              "ui_network_guard": lambda page: locked.add(page.context)}
    trace = {"plan_sha256": digest, "capture_set_id": task["capture_set_id"],
             "device": plan["device"], "viewport": plan["viewport"], "status": "blocked",
             "captured_at": datetime.now(timezone.utc).isoformat(), "steps": [], "assets": {}}

    def configure(context):
        context.route("**/*", lambda route: route_request(route, entry, documents, resources, blocked,
                                                         locked=context in locked, diagnostics=diagnostics))
        context.route_web_socket("**/*", lambda ws: ws.close())
        context.on("close", lambda _: locked.discard(context))
        context.on("page", lambda page: page.close() if len(context.pages) > 1 else None)

    def prepare(page):
        inspector, _ = attach(page.context, page)
        def observe():
            require(safe_url(page.url, hosts, urls), "capture left approved scope")
            return stable(inspector, policy)["key"]
        require(page.url == entry, "entry URL mismatch")
        trace["entry_url"] = page.url
        key = observe()
        if root_key is not None:
            require(key == root_key, "source graph state mismatch")
        for edge, step in zip(path, task["steps"]):
            started = time.monotonic()
            action = edge["action"]
            report = apply(page, action, plan["device"], policy, inspector)
            key = observe()
            elapsed = round((time.monotonic() - started) * 1000)
            require(page.url == step["expected_url"] and key == edge["expected_key"]
                    and elapsed <= step["timeout_ms"], "replay destination/state/timeout mismatch")
            trace["steps"].append({"action": step["action"], "url": page.url,
                                   "state": STATE_PREFIX + key, "elapsed_ms": elapsed,
                                   "identity_sha256": step["identity_sha256"], "interaction": report})
        require(page.url == task["target_url"], "capture target mismatch")
        trace.update(target_url=page.url, observed_state=STATE_PREFIX + key)

        def guard():
            try:
                require(page.url == trace["target_url"] and observe() == key, "capture state changed")
            except Exception as error:
                trace["status"] = "blocked"
                raise CaptureStateChanged(str(error)) from error
        trace["status"] = "observed"
        return guard

    output = job / "captures" / task["capture_set_id"]
    output.parent.mkdir(exist_ok=True)
    manifest_path = capture(entry, output, device=plan["device"], cookie_policy="reject-or-ok",
                            configure_context=configure, prepare=prepare)
    manifest, _ = _load(manifest_path)
    trace["assets"] = {a["path"]: {"sha256": a["visual_review"]["sha256"],
                       **{k: a[k] for k in ("role", "viewport", "scroll", "captured_at")}}
                       for a in manifest["assets"] if "composition" not in a["visual_review"]}
    trace["blocked_requests"] = dict(blocked)
    trace["request_diagnostics"] = diagnostic_rows(diagnostics)
    if not trace["assets"]:
        trace["status"] = "blocked"
    trace_path = output / "trace.json"
    write_new(trace_path, trace)
    for item in tasks:
        result = {"schema_version": 1, "plan_sha256": digest, "task_id": item["id"],
                  "material": make_reference(job, manifest_path), "trace": make_reference(job, trace_path),
                  "review": None}
        write_new(job / "results" / (item["id"] + ".json"), result)
    return {"capture_set_id": task["capture_set_id"], "status": "PENDING_REVIEW" if trace["status"] == "observed"
            else "BLOCKED", "errors": manifest["errors"]}


def execute(job, resource_urls, selected=None):
    plan, digest = approved_job(job)
    groups = {}
    for task in plan["tasks"]:
        if task["kind"] in STATIC:
            groups.setdefault(task["capture_set_id"], []).append(task)
    require(selected is None or set(selected) <= groups.keys(), "unknown capture set")
    results = job / "results"
    require(not results.is_symlink() and not (job / "captures").is_symlink(), "symlink output prohibited")
    results.mkdir(exist_ok=True)
    recording = [t for t in plan["tasks"] if t["kind"] == "recording" and not pending_scroll(t)]
    handoff = {"schema_version": 1, "plan_id": plan["plan_id"], "revision": plan["revision"],
               "plan_sha256": digest, "device": plan["device"], "viewport": plan["viewport"],
               "allowed_urls": plan["allowed_urls"], "tasks": recording}
    destination = job / "recording-handoff.json"
    if destination.exists() or destination.is_symlink():
        # Preserve the previous handoff; never silently reuse it for a revised plan.
        require(recording and _load(local_path(job, destination.name))[0] == handoff,
                "existing recording handoff differs; preserve or use new job")
    elif recording:
        write_new(destination, handoff)
    batches = []
    for key, tasks in groups.items():
        if selected is not None and key not in selected:
            continue
        try:
            require(not (job / "captures" / key).exists(), "capture exists; preserve or use new job")
            require(not any((results / (t["id"] + ".json")).exists() for t in tasks),
                    "task result already exists")
            batches.append(collect_set(job, plan, digest, tasks, resource_urls))
        except (OSError, ValueError, KeyError, TypeError, IndexError) as error:
            batches.append({"capture_set_id": key, "status": "BLOCKED", "reason": str(error)})
    return {"status": "BLOCKED" if any(b["status"] == "BLOCKED" for b in batches) else "PENDING_REVIEW",
            "plan_sha256": digest, "batches": batches, "recording_handoff": bool(recording),
            "observation_tasks": [t["id"] for t in plan["tasks"] if t["kind"] == "observation"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job", type=Path)
    parser.add_argument("--allow-resource", action="append", default=[])
    parser.add_argument("--capture-set", action="append")
    args = parser.parse_args()
    job = args.job.resolve()
    try:
        require(not job.is_relative_to(ROOT) or job.is_relative_to(ROOT / ".cache"),
                "repository output must be under .cache/")
        result = execute(job, args.allow_resource, args.capture_set)
    except (OSError, ValueError, TypeError, KeyError, IndexError, AttributeError) as error:
        result = {"status": "BLOCKED", "reason": str(error)}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(result["status"] == "BLOCKED")


if __name__ == "__main__":
    raise SystemExit(main())
