"""Verify an explicitly confirmed collection scope against actual local material."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re

from capture_plan import _load, _timestamp, pending_scroll, scroll_recording, validate_files
from capture_composition import decode, full_page_state, verify_composition
from capture_quality import full_page_conflicts
from designmemory import validate_capture_review
from scroll_capture import DEVICE_ROLES, base_role, coverage
import dynamic_analysis as dynamic

STATIC = {"full_page", "detail", "variant_image"}
STATE_PREFIX = "Observed semantic state: "


def require(ok, message):
    if not ok:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def local_path(root, name):
    require(text(name) and "\\" not in name and ":" not in name, "invalid relative path")
    parts = name.split("/")
    require(not any(p in ("", ".", "..") for p in parts), "path escapes local bundle")
    path = root
    for part in PurePosixPath(name).parts:
        path = path / part
        require(not path.is_symlink(), "symlink not allowed")
    require(path.is_file(), "missing file: " + name)
    return path


def sha_file(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def reference(root, ref):
    require(isinstance(ref, dict) and set(ref) == {"path", "sha256"}, "invalid file reference")
    path = local_path(root, ref["path"])
    require(sha_file(path) == ref["sha256"], "file hash mismatch: " + ref["path"])
    return path


def make_reference(root, path):
    return {"path": path.relative_to(root).as_posix(), "sha256": sha_file(path)}


def json_pointer(document, pointer):
    value = document
    for token in pointer[1:].split("/") if pointer else []:
        key = token.replace("~1", "/").replace("~0", "~")
        if isinstance(value, list):
            require(re.fullmatch(r"0|[1-9][0-9]*", key), "invalid array pointer")
            value = value[int(key)]
        elif isinstance(value, dict):
            value = value[key]
        else:
            raise ValueError("pointer cannot traverse scalar")
    return value


def approved_job(job):
    plan_path = local_path(job, "capture-plan.json")
    approval = local_path(job, "approval.json")
    plan, digest = _load(plan_path)
    previous = local_path(job, "previous-plan.json") if plan["revision"] > 1 else None
    checked = validate_files(plan_path, approval, previous)
    require(checked["plan_sha256"] == digest, "plan changed during approval check")
    for evidence in plan["evidence"]:
        path = reference(job, {"path": evidence["source"], "sha256": evidence["sha256"]})
        document, _ = _load(path)
        json_pointer(document, evidence["json_pointer"])
    return plan, digest


def verify_trace(trace, plan, task, digest):
    require(trace["plan_sha256"] == digest and trace["device"] == plan["device"]
            and trace["viewport"] == plan["viewport"], "trace plan/device/viewport mismatch")
    require(trace["entry_url"] == task["entry_url"] and trace["target_url"] == task["target_url"],
            "actual entry/target mismatch")
    require(text(trace["observed_state"]), "observed state required")
    if task["state"].startswith(STATE_PREFIX):
        require(trace["observed_state"] == task["state"], "observed state mismatch")
    _timestamp(trace["captured_at"])
    steps = trace["steps"]
    require(isinstance(steps, list) and len(steps) == len(task["steps"]), "operation count mismatch")
    for actual, expected in zip(steps, task["steps"]):
        require(actual["action"] == expected["action"] and actual["url"] == expected["expected_url"]
                and text(actual["state"]), "actual step/action/URL mismatch")
        require(type(actual["elapsed_ms"]) is int and 0 <= actual["elapsed_ms"] <= expected["timeout_ms"],
                "operation exceeded approved timeout")
        if task["kind"] == "recording" and expected["action"] in ("scroll", "swipe"):
            require(text(actual.get("input")) and text(actual.get("settled_view")),
                    "actual scroll input and settled view required")
        if expected["identity_sha256"] is not None:
            require(actual["identity_sha256"] == expected["identity_sha256"], "operation identity mismatch")
        if expected["expected_state"].startswith(STATE_PREFIX):
            require(actual["state"] == expected["expected_state"], "step state mismatch")
    require(trace["status"] == "observed", "acquisition/replay not observed")


def verify_review(review, result, task):
    require(isinstance(review, dict), "material review missing")
    require(review["material_sha256"] == result["material"]["sha256"]
            and review["trace_sha256"] == result["trace"]["sha256"], "review not bound to current bytes")
    for name in ("reviewer", "note", "rights_reference", "registration_note"):
        require(text(review[name]), "missing review field: " + name)
    _timestamp(review["reviewed_at"])
    require(review["state"] == task["state"] and review["variant"] == task["variant"]
            and review["region"] == task["region"], "reviewed state/variant/region mismatch")
    require(review["conditions_confirmed"] is True, "quality or conditions unresolved")
    if scroll_recording(task):
        require(not pending_scroll(task) and review.get("reviewed_end_condition") == task["end_condition"],
                "scroll review must reference the planned end condition")
        require(review.get("framing_confirmed") is True and text(review.get("framing_note")),
                "scroll framing or overshoot unresolved")
    if task["kind"] != "observation":
        require(review["registration_eligible"] is True,
                "existing registration contract unresolved")


def verify_static(path, plan, task, trace):
    manifest, _ = _load(path)
    require(manifest["device"] == plan["device"] and manifest["url"] == task["target_url"]
            and manifest["requested_url"] == task["entry_url"], "capture manifest URL/device mismatch")
    require(trace["capture_set_id"] == task["capture_set_id"], "capture set mismatch")
    role = DEVICE_ROLES[plan["device"]]
    assets = manifest["assets"]
    require(isinstance(assets, list) and bool(assets), "no static material")
    roles, hashes, geometry, reviews, details = set(), {}, {}, {}, {}
    captured_assets = trace["assets"]
    for asset in assets:
        name = asset["path"]
        require(re.fullmatch(r"[^/\\:]+\.png", name, re.I), "invalid PNG path")
        image_path = local_path(path.parent, name)
        require(0 < image_path.stat().st_size <= dynamic.MAX_BYTES, "PNG outside byte budget")
        raw = image_path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        require(asset["viewport"] == plan["viewport"] and base_role(asset["role"]) == role
                and asset["role"] not in roles, "viewport/device or duplicate role mismatch")
        roles.add(asset["role"])
        decode(raw, asset["role"], asset["viewport"], asset["scroll"])
        review = asset["visual_review"]
        validate_capture_review(review, digest, manifest["url"])
        if "composition" not in review:
            require(captured_assets.get(name) == {"sha256": digest, **{k: asset[k] for k in
                    ("role", "viewport", "scroll", "captured_at")}}, "image/geometry not from this acquisition")
        if asset["captured_at"] is not None:
            _timestamp(asset["captured_at"])
        require(name not in hashes, "duplicate asset path")
        hashes[name] = digest
        geometry[name] = asset["scroll"]
        reviews[name] = review
        if not asset["role"].endswith("-full"):
            require(digest not in details, "same PNG used for multiple Detail roles")
            details[digest] = {**asset, "sha256": digest}
    for asset in assets:
        recipe = asset["visual_review"].get("composition")
        if recipe:
            require(set(recipe["sources"]) == set(details), "composition source set mismatch")
            verify_composition(recipe, asset, local_path(path.parent, asset["path"]).read_bytes(),
                               details, lambda record: local_path(path.parent, record["path"]).read_bytes())
        elif asset["role"].endswith("-full"):
            conflicts = full_page_conflicts(local_path(path.parent, asset["path"]).read_bytes(),
                ((a["role"], a["scroll"]["y"], local_path(path.parent, a["path"]).read_bytes())
                 for a in details.values()))
            require(not conflicts, "native Full Page differs from Detail")
    require(coverage(assets, geometry, plan["device"])[role]["state"] == "complete",
            "Detail traversal incomplete")
    require(full_page_state(assets, geometry, reviews) != "missing", "Full Page missing")
    return sorted(hashes.values())


def verify_recording(path, plan, task, trace, review):
    env = trace["environment"]
    require(env["platform"] == "Windows" and env["runner"] == "Local Codex"
            and env["method"] == "OBS WGC", "recording environment is not the approved method")
    for key in ("obs_version", "chrome_version", "encoder", "gpu", "display", "quality_note"):
        require(text(env[key]), "recording environment/quality evidence missing: " + key)
    require(env["fps"] in (30, 60) and (env["fps"] != 30 or "30fps allowed" in task["quality_conditions"]),
            "30fps requires explicit plan authorization")
    info = dynamic.inspect(path)
    require((info["width"], info["height"]) == (plan["viewport"]["width"], plan["viewport"]["height"]),
            "recording dimensions differ from approved viewport")
    dynamic.command(["ffmpeg", "-v", "error", "-xerror", "-nostdin", *dynamic.input_args(path),
                     "-i", str(path.resolve()), "-map", "0:v:0", "-map", "0:a?", "-f", "null", "-"])
    require(review["playback_reviewed"] is True, "continuous playback not reviewed")
    require(review["cookie"] in ("absent", "rejected", "necessary-only", "closed", "accepted")
            and review["overlay"] in ("absent", "dismissed"), "normal recording not reviewed")
    require(type(review["audio_reviewed"]) is bool and (not review["audio_reviewed"] or info["audio"]),
            "invalid audio review")
    require(trace["time_basis"] in ("video_pts", "operation_log_unsynced"), "operation time basis unknown")
    times = [s["ms"] for s in trace["steps"]]
    require(all(type(ms) is int and ms >= 0 for ms in times) and times == sorted(times),
            "invalid recording action log time")
    if trace["time_basis"] == "video_pts":
        require(all(ms <= info["duration_ms"] for ms in times), "action outside video")
    # Report measured cadence without inventing a new quality threshold.
    return {"hashes": [sha_file(path)], "audio_reviewed": review["audio_reviewed"],
            "declared_fps": env["fps"],
            "effective_fps": round(1000 * (info["frame_count"] - 1) / info["times_ms"][-1], 3),
            "duration_ms": info["duration_ms"]}


def verify_task(job, plan, digest, task, result_path):
    result, _ = _load(result_path)
    require(result["schema_version"] == 1 and result["plan_sha256"] == digest
            and result["task_id"] == task["id"], "result plan/task mismatch")
    material = reference(job, result["material"])
    trace_path = reference(job, result["trace"])
    trace, _ = _load(trace_path)
    verify_trace(trace, plan, task, digest)
    review = result["review"]
    verify_review(review, result, task)
    recording = None
    if task["kind"] in STATIC:
        hashes = verify_static(material, plan, task, trace)
    elif task["kind"] == "recording":
        recording = verify_recording(material, plan, task, trace, review)
        hashes = recording["hashes"]
    else:
        require(material.suffix == ".json", "observation must be a JSON record")
        observation, _ = _load(material)
        require(isinstance(observation, dict) and text(observation.get("observation")),
                "actual observation missing")
        hashes = [sha_file(material)]
    return {"task_id": task["id"], "status": "PASS", "required": task["required"],
            "kind": task["kind"], "entry_url": task["entry_url"], "target_url": task["target_url"],
            "material": result["material"], "trace": result["trace"], "hashes": hashes,
            "recording": recording}


def check_job(job, expected_sha):
    plan, digest = approved_job(job)
    require(digest == expected_sha, "scope plan hash mismatch")
    results = []
    sets = {}
    for task in plan["tasks"]:
        try:
            path = local_path(job, "results/" + task["id"] + ".json")
            result = verify_task(job, plan, digest, task, path)
            if task["capture_set_id"] is not None:
                pair = (result["material"], result["trace"])
                require(sets.setdefault(task["capture_set_id"], pair) == pair,
                        "capture set uses different acquisitions")
        except (OSError, ValueError, TypeError, KeyError, IndexError, AttributeError) as error:
            result = {"task_id": task["id"], "status": "BLOCKED", "required": task["required"],
                      "reason": str(error)}
        results.append(result)
    return {"plan_id": plan["plan_id"], "plan_sha256": digest, "device": plan["device"],
            "status": "BLOCKED" if any(r["required"] and r["status"] != "PASS" for r in results)
            else "READY_TO_ANALYZE", "tasks": results}


def check_scope(scope_path):
    scope, scope_hash = _load(scope_path)
    require(scope["schema_version"] == 1 and text(scope["approved_by"])
            and text(scope["approval_reference"]), "confirmed complete scope required")
    require(scope.get("approval_basis", "explicit_user") in ("explicit_user", "delegated_request"),
            "invalid scope approval basis")
    _timestamp(scope["approved_at"])
    entries = scope["plans"]
    require(isinstance(entries, list) and bool(entries), "empty collection scope")
    results = []
    seen = set()
    for entry in entries:
        try:
            plan_path = local_path(scope_path.parent, entry["plan"])
            require(plan_path.name == "capture-plan.json" and plan_path not in seen,
                    "duplicate job or invalid plan filename")
            seen.add(plan_path)
            result = check_job(plan_path.parent, entry["sha256"])
        except (OSError, ValueError, TypeError, KeyError, IndexError, AttributeError) as error:
            result = {"plan": entry, "status": "BLOCKED", "reason": str(error)}
        results.append(result)
    return {"status": "READY_TO_ANALYZE" if all(r["status"] == "READY_TO_ANALYZE" for r in results)
            else "BLOCKED", "scope_sha256": scope_hash, "plans": results}


def require_analysis_material(scope_path, resource, manifest, clip=None):
    checked = check_scope(scope_path)
    require(checked["status"] == "READY_TO_ANALYZE", "complete Material Gate is BLOCKED")
    tasks = [task for plan in checked["plans"] if plan["device"] == resource.get("device")
             for task in plan["tasks"] if task["status"] == "PASS"]
    if manifest["analysis_version"] == 4:
        capture = manifest["capture"]
        digest = sha_file(clip)
        require(any(t["kind"] == "recording" and t["entry_url"] == resource["source_url"]
                    and t["entry_url"] == capture["url"] and t["target_url"] == capture["end_url"]
                    and digest in t["hashes"]
                    and (not capture.get("audio_reviewed") or t["recording"]["audio_reviewed"])
                    for t in tasks), "recording/audio review not in approved material")
    else:
        allowed = {digest for t in tasks if t["kind"] in STATIC and t["target_url"] == resource["source_url"]
                   for digest in t["hashes"]}
        require(bool(manifest["evidence"]) and all(e["sha256"] in allowed for e in manifest["evidence"]),
                "analysis PNG not in approved material")
    return checked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scope", type=Path)
    args = parser.parse_args()
    try:
        result = check_scope(args.scope.resolve())
    except (OSError, ValueError, TypeError, KeyError, IndexError, AttributeError) as error:
        result = {"status": "BLOCKED", "reason": str(error)}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(result["status"] != "READY_TO_ANALYZE")


if __name__ == "__main__":
    raise SystemExit(main())
