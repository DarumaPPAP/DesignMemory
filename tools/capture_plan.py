"""Validate capture-plan contracts without executing capture or Material Gate."""
import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


DEFAULT_RECORDING_END = "After the observed transition settles; retain continuous recording."
PENDING_INPUT = "Pending recording input; exploration only: "
PENDING_SCROLL_END = "Pending: define the intended resting composition after a trial input."


def scroll_recording(task):
    return task["kind"] == "recording" and any(
        step["action"] in ("scroll", "swipe") for step in task["steps"])


def pending_scroll(task):
    return scroll_recording(task) and (
        task["end_condition"].strip() in (PENDING_SCROLL_END, DEFAULT_RECORDING_END)
        or any(step["target"].lstrip().startswith(PENDING_INPUT) for step in task["steps"]))


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_constant(value):
    raise ValueError(f"invalid JSON constant: {value}")


def _load(path):
    raw = Path(path).read_bytes()
    return json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_object,
                      parse_constant=_reject_constant), hashlib.sha256(raw).hexdigest()


def _validate_schema(value, name):
    schema, _ = _load(ROOT / "schemas" / name)
    Draft202012Validator.check_schema(schema)
    errors = sorted(Draft202012Validator(schema).iter_errors(value),
                    key=lambda error: tuple(str(part) for part in error.absolute_path))
    if errors:
        raise ValueError("; ".join(f"{error.json_path}: {error.message}" for error in errors))


def _indexed(items, label):
    result = {item["id"]: item for item in items}
    if len(result) != len(items):
        raise ValueError(f"duplicate {label} id")
    return result


def _origin(url):
    if any(c.isspace() or ord(c) < 32 for c in url) or "\\" in url:
        raise ValueError("invalid URL")
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https") or not parts.hostname or parts.username is not None:
        raise ValueError("only HTTP(S) URLs without credentials are allowed")
    return (parts.scheme, parts.hostname.lower(), parts.port if parts.port is not None else (443 if parts.scheme == "https" else 80))


def _timestamp(value):
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.utcoffset() is None:
        raise ValueError("timestamp requires a timezone")


def _references(ids, index, label):
    if not set(ids) <= index.keys():
        raise ValueError(f"unknown {label} reference")


def validate_plan(plan):
    """Validate structure, scope and cross-references; do not verify observations."""
    _validate_schema(plan, "capture-plan.schema.json")
    if (plan["revision"] == 1) != (plan["previous_plan_sha256"] is None):
        raise ValueError("revision/previous_plan_sha256 mismatch")
    if plan["revision"] == 1 and (plan["revision_reason"] is not None or plan["changed_tasks"]):
        raise ValueError("initial plan cannot declare revision changes")
    if plan["revision"] > 1 and plan["revision_reason"] is None:
        raise ValueError("revision requires a reason")
    change_ids = [item["task_id"] for item in plan["changed_tasks"]]
    if len(change_ids) != len(set(change_ids)):
        raise ValueError("duplicate changed task id")
    allowed = set(plan["allowed_urls"])
    origin = _origin(plan["entry_url"])
    if plan["entry_url"] not in allowed or any(_origin(url) != origin for url in allowed):
        raise ValueError("entry and allowed URLs must be in one explicit origin")
    evidence = _indexed(plan["evidence"], "evidence")
    discoveries = _indexed(plan["discoveries"], "discovery")
    tasks = _indexed(plan["tasks"], "task")
    for item in evidence.values():
        _timestamp(item["observed_at"])
    required = [task for task in tasks.values() if task["required"]]
    if not required or not any(t["kind"] != "observation" for t in required):
        raise ValueError("at least one required capture material is necessary")
    has_recording = any(t["kind"] == "recording" for t in required)
    if has_recording == (plan["static_only_reason"] is not None):
        raise ValueError("a plan without required recording needs a static_only_reason; otherwise use null")
    capture_sets = {}
    for task in tasks.values():
        capture_set_id = task["capture_set_id"]
        is_static = task["kind"] in ("full_page", "detail", "variant_image")
        if is_static != (capture_set_id is not None):
            raise ValueError("only static tasks require a capture_set_id")
        if task["kind"] == "variant_image" and task["variant"] is None:
            raise ValueError("variant_image requires an identified variant")
        if capture_set_id is not None:
            context = tuple(task[key] for key in ("entry_url", "target_url", "state", "variant", "preconditions", "steps"))
            if capture_sets.setdefault(capture_set_id, context) != context:
                raise ValueError("capture set tasks must share acquisition conditions")
        if task["entry_url"] not in allowed or task["target_url"] not in allowed:
            raise ValueError("task URL outside approved scope")
        _references(task["evidence_ids"], evidence, "evidence")
        _references(task["discovery_ids"], discoveries, "discovery")
        if task["replay"] == "confirmed" and not task["evidence_ids"]:
            raise ValueError("confirmed replay requires evidence")
        for step in task["steps"]:
            if step["expected_url"] not in allowed:
                raise ValueError("step URL outside approved scope")
            if step["action"] == "hover" and plan["device"] == "mobile":
                raise ValueError("mobile hover is not a supported v1 input")
            if step["action"] in ("click", "hover", "tap", "pointer_move") and not step["locator"]:
                raise ValueError("targeted input requires a locator description")
        if task["steps"] and task["steps"][-1]["expected_url"] != task["target_url"]:
            raise ValueError("final step URL must match target URL")
        if not task["steps"] and task["entry_url"] != task["target_url"]:
            raise ValueError("different entry and target require an operation path")
        for discovery_id in task["discovery_ids"]:
            discovery = discoveries[discovery_id]
            if discovery["disposition"] != "adopted" or task["id"] not in discovery["task_ids"]:
                raise ValueError("task/discovery mapping must be reciprocal and adopted")
    for discovery in discoveries.values():
        _references(discovery["evidence_ids"], evidence, "evidence")
        _references(discovery["task_ids"], tasks, "task")
        adopted = discovery["disposition"] == "adopted"
        if adopted != bool(discovery["task_ids"]):
            raise ValueError("only adopted discoveries must map to tasks")
        for task_id in discovery["task_ids"]:
            if discovery["id"] not in tasks[task_id]["discovery_ids"]:
                raise ValueError("discovery/task mapping must be reciprocal")
        duplicate = discovery["duplicate_of"]
        if discovery["disposition"] == "duplicate":
            if duplicate not in discoveries or duplicate == discovery["id"] or discoveries[duplicate]["disposition"] == "duplicate":
                raise ValueError("duplicate must reference a different non-duplicate discovery")
        elif duplicate is not None:
            raise ValueError("duplicate_of is only for duplicate discoveries")


def validate_files(plan_path, approval_path=None, previous_path=None):
    """Bind explicit or delegated decisions to exact bytes; verify authority outside the CLI."""
    plan, digest = _load(plan_path)
    validate_plan(plan)
    if plan["revision"] > 1:
        if previous_path is None:
            raise ValueError("previous plan file is required for a revision")
        previous, previous_digest = _load(previous_path)
        validate_plan(previous)
        if (previous_digest != plan["previous_plan_sha256"]
                or previous["plan_id"] != plan["plan_id"]
                or previous["revision"] + 1 != plan["revision"]
                or previous["device"] != plan["device"]
                or previous["viewport"] != plan["viewport"]
                or _origin(previous["entry_url"]) != _origin(plan["entry_url"])):
            raise ValueError("previous plan identity/revision/hash mismatch")
        if not {d["id"] for d in previous["discoveries"]} <= {d["id"] for d in plan["discoveries"]}:
            raise ValueError("previous discovery dispositions must be retained")
        new_evidence = _indexed(plan["evidence"], "evidence")
        for item in previous["evidence"]:
            if new_evidence.get(item["id"]) != item:
                raise ValueError("previous evidence must be retained unchanged")
        new_discoveries = _indexed(plan["discoveries"], "discovery")
        for item in previous["discoveries"]:
            if not set(item["evidence_ids"]) <= set(new_discoveries[item["id"]]["evidence_ids"]):
                raise ValueError("previous discovery evidence references must be retained")
        old_tasks = _indexed(previous["tasks"], "previous task")
        new_tasks = _indexed(plan["tasks"], "task")
        changed_ids = {key for key in old_tasks.keys() | new_tasks.keys()
                       if old_tasks.get(key) != new_tasks.get(key)}
        if changed_ids != {item["task_id"] for item in plan["changed_tasks"]}:
            raise ValueError("changed_tasks must disclose every added, removed or modified task")
    elif previous_path is not None:
        raise ValueError("revision 1 cannot have a previous plan")
    if approval_path is None:
        return {"status": "VALID_DRAFT", "plan_sha256": digest}
    for task in plan["tasks"]:
        if task["required"] and pending_scroll(task):
            raise ValueError(f"{task['id']}: recording scroll input or end condition unresolved")
    approval, _ = _load(approval_path)
    _validate_schema(approval, "capture-plan-approval.schema.json")
    _timestamp(approval["approved_at"])
    if (approval["plan_id"], approval["revision"], approval["plan_sha256"]) != (plan["plan_id"], plan["revision"], digest):
        raise ValueError("approval does not match exact plan bytes and revision")
    return {"status": "APPROVAL_RECORD_MATCHED", "plan_sha256": digest}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--approval", type=Path)
    parser.add_argument("--previous", type=Path)
    args = parser.parse_args()
    try:
        result = validate_files(args.plan, args.approval, args.previous)
    except (OSError, ValueError) as error:
        print(json.dumps({"status": "INVALID", "error": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
