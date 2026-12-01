"""Append evidence-bound visual analysis of registered Web PNG references."""
import argparse
import hashlib
import json
import re
import sys
import uuid
from pathlib import Path

from designmemory import ROOT, require, now, timestamp, sha, uuid4, string_list, validate
from markdown_format import read_md, md_bytes, resource_name, analysis_name, visible

ASPECTS = {"layout", "ui", "typography", "color", "imagery", "composition",
           "responsive", "visual-effects", "other"}
COMMIT = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")
DIGEST = re.compile(r"[0-9a-f]{64}")
REF_ID = re.compile(r"[eo][1-9][0-9]*")
STATIC_LIMIT = "静止画像のみ。時間変化・操作・内部実装は未観測。"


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


def check_manifest(folder, resource, m):
    require(isinstance(m, dict) and m.get("resource_id") == resource["id"], "resource mismatch")
    require(isinstance(m.get("source_commit"), str) and COMMIT.fullmatch(m["source_commit"]),
            "full source commit required")
    require(nonempty(m.get("analyst")), "analyst required")
    require(m.get("model") is None or nonempty(m["model"]), "invalid model")
    evidence = validate_evidence(folder, resource, m.get("evidence"))
    observations = unique_records(m.get("observations"), "o")
    used = set()
    for o in observations.values():
        require(o.get("aspect") in ASPECTS and nonempty(o.get("statement")), "invalid observation")
        refs = o.get("evidence")
        require(isinstance(refs, list) and refs, "observation evidence required")
        for ref in refs:
            require(isinstance(ref, dict) and ref.get("id") in evidence
                    and nonempty(ref.get("region")), "invalid evidence/region")
            used.add(ref["id"])
    require(used == set(evidence), "unreferenced evidence")
    for key, fields in (("interpretations", ("statement",)),
                        ("techniques", ("principle", "application", "constraints"))):
        items = m.get(key, [])
        require(isinstance(items, list), "invalid " + key)
        for item in items:
            require(isinstance(item, dict) and all(nonempty(item.get(f)) for f in fields),
                    "invalid " + key + " item")
            refs = item.get("based_on")
            require(string_list(refs) and refs and all(r in observations for r in refs),
                    "observation reference required")
    require(string_list(m.get("limitations")) and m["limitations"], "limitations required")
    require(string_list(m.get("keywords", [])), "invalid keywords")
    return evidence, observations


def render_run(run_id, m, evidence, observations):
    lines = ["## 分析記録 — " + run_id, "", "### 観測した特徴", "",
             "| ID | 観点 | 観測事実 | 根拠・領域 |", "|---|---|---|---|"]
    for oid, o in observations.items():
        refs = "; ".join(f"[{ref['id']}]({evidence[ref['id']]['path']})（{visible(ref['region'])}）"
                         for ref in o["evidence"])
        lines.append(f"| {oid} | {o['aspect']} | {visible(o['statement'])} | {refs} |")
    if m.get("interpretations"):
        lines += ["", "### ニュアンス・解釈", "", "| 解釈（仮説） | 根拠 |", "|---|---|"]
        for item in m["interpretations"]:
            lines.append(f"| {visible(item['statement'])} | {', '.join(item['based_on'])} |")
    if m.get("techniques"):
        lines += ["", "### 応用できる技法", "",
                  "| 原則 | 適用方法 | 制約・注意点 | 根拠 |", "|---|---|---|---|"]
        for item in m["techniques"]:
            lines.append("| " + " | ".join([visible(item[k]) for k in
                         ("principle", "application", "constraints")] + [", ".join(item["based_on"])]) + " |")
    if m.get("keywords"):
        lines += ["", "### 検索語（AI分析）", "", ", ".join(visible(k) for k in m["keywords"])]
    lines += ["", "### 未観測・限界", ""]
    lines += ["- " + visible(s) for s in dict.fromkeys([STATIC_LIMIT, *m["limitations"]])]
    return "\n".join(lines) + "\n"


def check_document(folder, resource):
    path = folder / analysis_name(folder)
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
    for run in runs:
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
                and run.get("coverage") == "static-image", "invalid run provenance")
        validate_evidence(folder, resource, run.get("evidence"))
    headings = re.findall(r"(?m)^## 分析記録 — ([0-9a-f-]+)$", body)
    require(headings == [r["run_id"] for r in runs], "analysis run/body mismatch")
    resource_body = read_md(folder / resource_name(folder))[1]
    require(resource_body.count(f"]({analysis_name(folder)})") == 1, "missing/duplicate analysis link")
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


def append(root, manifest, apply=False):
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
    evidence, observations = check_manifest(folder, resource, m)
    previous = check_document(folder, resource)
    dest = folder / analysis_name(folder)
    digest = hashlib.sha256(json.dumps(m, sort_keys=True, ensure_ascii=False,
                                      separators=(",", ":")).encode("utf-8")).hexdigest()
    if previous:
        d, body = previous
        for run in d["runs"]:
            if run["input_sha256"] == digest:
                return {"status": "UNCHANGED", "run_id": run["run_id"],
                        "path": dest.relative_to(root).as_posix(), "changed": []}
    else:
        title = resource["title"] + "：デザイン分析"
        d = {"schema_version": 2, "kind": "analysis", "resource_id": resource["id"],
             "title": title, "runs": []}
        body = "# " + visible(title) + "\n\n[登録資料](" + path.name + ")\n"
        require(f"]({dest.name})" not in resource_body, "stale analysis link")
    uid = str(uuid.uuid4())
    d["runs"].append({"run_id": uid, "analyzed_at": now(), "analyst": m["analyst"],
                      "model": m.get("model"), "source_commit": m["source_commit"],
                      "coverage": "static-image", "evidence": list(evidence.values()),
                      "input_sha256": digest})
    writes = {dest: md_bytes(d, body.rstrip() + "\n\n" + render_run(uid, m, evidence, observations))}
    if not previous:
        # Insert only a navigation link, retaining the original registered metadata bytes.
        raw = path.read_text(encoding="utf-8")
        marker = "\n---\n\n<details>\n<summary>Metadata / 登録情報</summary>"
        require(raw.count(marker) == 1, "invalid registration metadata")
        writes[path] = raw.replace(marker, f"\n## 分析\n\n[詳細分析]({dest.name})\n" + marker, 1).encode("utf-8")
    if apply:
        old = {p: p.read_bytes() if p.exists() else None for p in writes}
        try:
            for p, data in writes.items():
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
            "evidence": list(evidence.values()), "changed": [p.relative_to(root).as_posix() for p in writes]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    cmd = sub.add_parser("append")
    cmd.add_argument("--manifest", type=Path, required=True)
    cmd.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    try:
        root = args.root.resolve()
        result = validate_all(root) if args.command == "validate" else append(root, args.manifest, args.apply)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except Exception as e:
        print(json.dumps({"status": "BLOCKED", "error": str(e)}, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
