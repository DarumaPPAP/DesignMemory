"""Append evidence-bound visual analysis of registered Web PNG references."""
import argparse
import hashlib
import json
import re
import sys
import uuid
from pathlib import Path

from designmemory import ROOT, require, now, timestamp, sha, uuid4, string_list, validate
from markdown_format import (MARKER, read_md, md_bytes, resource_name, analysis_name, analysis_file,
                             nav_name, render_source, visible, update_page_analysis)
from analysis_projection import FORMAT, FORMATS, project_documents, legacy_text, validate_projection
import dynamic_analysis as dynamic
from visual_elements import (validate_manifest, generate, verify_run, legacy_body,
                             render_document)

COMMIT = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")
DIGEST = re.compile(r"[0-9a-f]{64}")
REF_ID = re.compile(r"[eo][1-9][0-9]*")


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def unique_records(items, prefix):
    require(isinstance(items, list) and items, "at least one " + prefix + " record required")
    records = {}
    for item in items:
        require(isinstance(item, dict), "record must be an object")
        key = item.get("id")
        require(isinstance(key, str) and REF_ID.fullmatch(key) and key.startswith(prefix)
                and key not in records, "invalid/duplicate record ID")
        records[key] = item
    return records


def validate_evidence(folder, resource, evidence):
    assets = {a["path"]: a for a in resource["assets"]}
    records = unique_records(evidence, "e")
    for item in records.values():
        require(set(item) == {"id", "path", "sha256"}, "invalid evidence fields")
        path = item["path"]
        require(isinstance(path, str) and path in assets and path.endswith(".png"),
                "evidence must reference registered PNG")
        target = folder / path
        digest = item["sha256"]
        require(isinstance(digest, str) and DIGEST.fullmatch(digest)
                and digest == assets[path]["sha256"] and target.is_file()
                and not target.is_symlink() and sha(target.read_bytes()) == digest,
                "evidence hash mismatch")
    return records


def check_document(folder, resource):
    path = analysis_file(folder)
    if not path.exists() and not path.is_symlink():
        return None
    require(path.is_file() and not path.is_symlink(), "invalid analysis file")
    d, body = read_md(path)
    require(d.get("schema_version") == 2 and d.get("kind") == "analysis"
            and d.get("resource_id") == resource["id"] and nonempty(d.get("title"))
            and d.get("assets") == [], "invalid analysis metadata")
    runs = d.get("runs")
    require(isinstance(runs, list) and runs, "analysis runs missing")
    run_ids, hashes = set(), set()
    for number, run in enumerate(runs, 1):
        require(isinstance(run, dict), "invalid run")
        uid = run.get("run_id")
        uuid4(uid)
        require(uid not in run_ids, "duplicate run ID")
        run_ids.add(uid)
        digest = run.get("input_sha256")
        require(isinstance(digest, str) and DIGEST.fullmatch(digest) and digest not in hashes,
                "invalid/duplicate analysis input digest")
        hashes.add(digest)
        timestamp(run.get("analyzed_at"))
        require(nonempty(run.get("analyst")) and (run.get("model") is None or nonempty(run["model"]))
                and isinstance(run.get("source_commit"), str) and COMMIT.fullmatch(run["source_commit"])
                and run.get("coverage") == ("recorded-sequence" if run.get("analysis_version")==4 else "static-image"), "invalid run provenance")
        if run.get("analysis_version")==4:
            m=run.get("temporal_manifest")
            require(isinstance(m,dict) and m.get("analysis_version")==4 and manifest_digest(m)==digest
                    and run.get("recipe_version")==1 and run.get("evidence")==[]
                    and m.get("source_commit")==run["source_commit"] and m.get("analyst")==run["analyst"]
                    and m.get("model")==run.get("model"), "temporal manifest provenance mismatch")
            dynamic.verify(folder,resource,run,number,decode=True)
            continue
        validate_evidence(folder, resource, run.get("evidence"))
        if run.get("analysis_version") in (2, 3):
            m = run.get("element_manifest")
            require(isinstance(m,dict) and m.get("analysis_version")==run["analysis_version"]
                    and manifest_digest(m)==digest
                    and m.get("evidence")==run["evidence"]
                    and m.get("source_commit")==run["source_commit"]
                    and m.get("analyst")==run["analyst"] and m.get("model")==run.get("model"),
                    "element manifest provenance mismatch")
            verify_run(folder,resource,run,number)
        else:
            require(run.get("analysis_version") is None, "unknown analysis version")
    legacy = legacy_text(d, body, folder)
    headings = re.findall(r"(?m)^## 分析記録 — ([0-9a-f-]+)$", legacy)
    require(headings == [r["run_id"] for r in runs if r.get("analysis_version") is None],
            "legacy run/body mismatch")
    if d.get("document_format") in FORMATS:
        validate_projection(folder, resource)
    elif any(r.get("analysis_version") in (2,3) for r in runs):
        require(body==render_document(d["title"],resource_name(folder),runs,legacy),
                "element analysis body differs from manifest")
    resource_body = read_md(folder / resource_name(folder))[1]
    require(resource_body.count(f"]({path.name})") == 1, "missing/duplicate analysis link")
    return d, body


def validate_all(root):
    state = validate(root)
    count = runs = 0
    for folder in state["pages"].values():
        resource, _ = read_md(folder / resource_name(folder))
        result = check_document(folder, resource)
        if result:
            count += 1
            runs += len(result[0]["runs"])
    return {"status": "PASS", "analysis_documents": count, "runs": runs}


def manifest_digest(m):
    return hashlib.sha256(json.dumps(m, sort_keys=True, ensure_ascii=False,
                                      separators=(",", ":")).encode("utf-8")).hexdigest()


def append(root, manifest, apply=False, clip=None, *, material_scope=None):
    state = validate(root)
    m = json.loads(manifest.read_text(encoding="utf-8"))
    require(isinstance(m, dict), "manifest must be an object")
    target = None
    for folder in state["pages"].values():
        path = folder / resource_name(folder)
        resource, resource_body = read_md(path)
        if resource["id"] == m.get("resource_id"):
            target = (folder, path, resource, resource_body)
            break
    require(target is not None, "registered Web resource not found")
    folder, path, resource, resource_body = target
    require(resource["assets"], "URL_ONLY: no registered image evidence")
    temporal = m.get("analysis_version")==4
    require(temporal == (clip is not None), "v4 requires --clip; static analysis forbids it")
    if material_scope is not None:
        from material_gate import require_analysis_material
        require_analysis_material(material_scope, resource, m, clip)
    if temporal:
        dynamic.input_args(clip)
        require(dynamic.sha(clip.read_bytes())==m.get("capture",{}).get("sha256"), "recording hash mismatch")
    else:
        images = validate_manifest(folder, resource, m)
    old_path = analysis_file(folder)
    previous = check_document(folder, resource)
    dest = folder / analysis_name(folder)
    digest = manifest_digest(m)
    if previous:
        d, body = previous
        legacy = legacy_text(d, body, folder)
        for run in d["runs"]:
            if run["input_sha256"] == digest:
                return {"status": "UNCHANGED", "run_id": run["run_id"],
                        "path": dest.relative_to(root).as_posix(), "changed": []}
    else:
        title = resource["title"] + "：デザイン分析"
        d = {"schema_version": 2, "kind": "analysis", "resource_id": resource["id"],
             "title": title, "runs": []}
        legacy = ""
        require(f"]({dest.name})" not in resource_body, "stale analysis link")
    uid = str(uuid.uuid4())
    number = len(d["runs"])+1
    if temporal:
        media, derived, pictures = dynamic.make_run(resource,m,clip,number,d["runs"])
        record = {"coverage":"recorded-sequence","evidence":[],"analysis_version":4,"recipe_version":1,
                  "temporal_manifest":m,"media":media}
    else:
        require(m.get("analysis_version") == 3, "new analysis requires version 3 layout; v2 is read-only")
        derived, pictures = generate(m,images,number,recipe_version=4)
        record = {"coverage":"static-image","evidence":m["evidence"],"analysis_version":3,
                  "recipe_version":4,"element_manifest":m}
    writes = {}
    for name, data in pictures.items():
        target = folder / name
        require(not target.exists() and not target.is_symlink(), "derived filename collision")
        writes[target] = data
    d["runs"].append({"run_id":uid,"analyzed_at":now(),"analyst":m["analyst"],"model":m.get("model"),
                      "source_commit":m["source_commit"],"input_sha256":digest,"derived":derived,**record})
    d["document_format"] = FORMAT
    d.setdefault("genre_overrides", {})
    index_body, genres = project_documents(folder, d, legacy)
    writes[dest] = md_bytes(d, index_body)
    for name, data in genres.items():
        writes[folder/name] = data
    # Only replace generated analysis navigation. Keep registration Metadata byte-for-byte.
    raw = path.read_bytes()
    separator = "\n---\n\n" + MARKER
    newline = "\n" if separator.encode("utf-8") in raw else "\r\n"
    marker = separator.replace("\n", newline).encode("utf-8")
    require(raw.count(marker) == 1, "invalid registration metadata")
    _, suffix = raw.split(marker, 1)
    body = update_page_analysis(resource_body,folder,set(genres),d,resource=resource).rstrip() + "\n"
    registration = body.replace("\n", newline).encode("utf-8") + marker + suffix
    if registration != raw:
        writes[path] = registration
    if previous and old_path != dest:
        writes[old_path] = None
    source = folder.parent
    source_index = source / nav_name(source)
    sd, source_body = read_md(source_index)
    pages = [(p, read_md(p/resource_name(p))[0]) for p in state["pages"].values() if p.parent == source]
    source_data = md_bytes(sd, render_source(sd, source, pages, source_body,
                                            {folder: (d, set(genres))}))
    if source_index.read_bytes() != source_data:
        writes[source_index] = source_data
    if apply:
        old = {p: p.read_bytes() if p.exists() else None for p in writes}
        try:
            for p, data in writes.items():
                if data is None:
                    p.unlink()
                else:
                    p.write_bytes(data)
            require(read_md(path)[0] == resource, "registration metadata changed")
            check_document(folder, resource)
            validate(root)
        except Exception:
            for p, data in old.items():
                if data is None:
                    p.unlink(missing_ok=True)
                else:
                    p.write_bytes(data)
            raise
    return {"status": "APPENDED" if apply else "PLAN", "run_id": uid,
            "resource_id": resource["id"], "path": dest.relative_to(root).as_posix(),
            "evidence": record["evidence"], "derived": derived,
            "changed": [p.relative_to(root).as_posix() for p in writes]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    cmd = sub.add_parser("append")
    cmd.add_argument("--manifest", type=Path, required=True)
    cmd.add_argument("--material-scope", type=Path, required=True, help="confirmed collection scope; recheck every required task")
    cmd.add_argument("--apply", action="store_true")
    cmd.add_argument("--clip", type=Path, help="reviewed local MP4/WebM for analysis_version 4")
    args = parser.parse_args()
    try:
        root = args.root.resolve()
        result = validate_all(root) if args.command == "validate" else append(root, args.manifest, args.apply, args.clip, material_scope=args.material_scope.resolve())
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except Exception as e:
        print(json.dumps({"status": "BLOCKED", "error": str(e)}, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
