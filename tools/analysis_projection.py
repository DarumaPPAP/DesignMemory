"""Genre views of one page's analysis runs. No extra evidence store."""
import re
from markdown_format import (GENRES, GENRE_LABELS, analysis_name, analysis_file, resource_name,
                             page_genre_name, read_md, md_bytes, visible, page_analysis_section, custom_sections, original_visual_index)
from visual_elements import render_element_run, header, LEGACY, legacy_body
from dynamic_analysis import render_run

LEGACY_FORMAT = "genre-v1"
FORMAT = "genre-v2"
FORMATS = (LEGACY_FORMAT, FORMAT)
DEFAULT_GENRE = {"web-ui": "ui", "embedded-game-ui": "ui", "overlay": "ui",
                 "layout": "layout", "illustration": "visual-design", "background": "visual-design"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def legacy_text(meta, body, folder):
    if meta.get("document_format") not in FORMATS:
        return legacy_body(body, meta["title"], resource_name(folder), meta["runs"])
    old = any(r.get("analysis_version") is None for r in meta["runs"])
    if not old:
        require(LEGACY not in body, "unexpected legacy block")
        return ""
    require(body.count(LEGACY) == 1 and body.rstrip().endswith("</details>"), "legacy block missing")
    return body.split(LEGACY, 1)[1].rstrip()[:-len("</details>")].rstrip()


def primary_genre(element, overrides):
    return overrides.get(element["id"], element.get("genre", DEFAULT_GENRE[element["scope"]]))


def check_overrides(meta):
    overrides = meta.get("genre_overrides")
    require(isinstance(overrides, dict), "invalid genre overrides")
    known = {r["run_id"]: {e["id"] for e in r.get("element_manifest", {}).get("elements", []) if "genre" not in e}
             for r in meta["runs"]}
    for uid, mapping in overrides.items():
        require(uid in known and isinstance(mapping, dict) and mapping and set(mapping) <= known[uid]
                and all(g in GENRES for g in mapping.values()), "invalid historical genre assignment")


def split_run(run, number, overrides):
    """Partition the canonical v2/v3 rendered text without rewriting observations."""
    raw = render_element_run(run, number).rstrip()
    sections = re.split(r"(?m)(?=^### )", raw)
    result = {g: [] for g in GENRES}
    notes = []
    elements = run["element_manifest"]["elements"]
    seen = 0
    for section in sections[1:]:
        section = section.strip()
        heading = section.splitlines()[0]
        if heading in ("### 全体Layout分析（Macro）", "### グループ・セクション分析（Meso）", "### Desktop・Mobileの違い"):
            result["layout"].append(section)
        elif heading.startswith("### デザインの全体的な特徴"):
            result["visual-design"].append(section)
        elif heading in ("### 個別デザイン要素の分析マップ", "### 全体プレビュー・分析マップ"):
            pass  # all numbered map paths are linked once in the index
        elif heading == "### 個別デザイン要素の分析（Micro）":
            chunks = re.split(r"(?m)(?=^#### [0-9]{2}\. )", section)
            require(len(chunks)-1 == len(elements), "element section count mismatch")
            grouped = {g: [] for g in GENRES}
            for el, chunk in zip(elements, chunks[1:]):
                grouped[primary_genre(el, overrides)].append(chunk.strip())
                seen += 1
            for genre, chunks_for_genre in grouped.items():
                if chunks_for_genre:
                    result[genre].append(heading + "\n\n" + "\n\n".join(chunks_for_genre))
        elif re.match(r"^### [0-9]{2}\. ", heading):
            require(seen < len(elements), "extra legacy element section")
            result[primary_genre(elements[seen], overrides)].append(section)
            seen += 1
        elif heading in ("### 検索語（AI分析）", "### 未観測・限界"):
            notes.append("#" + section)
        else:
            raise ValueError("unrecognized analysis section: " + heading)
    require(seen == len(elements), "element section loss")
    return result, notes


def project_documents_v1(folder, meta, legacy):
    require(meta.get("document_format") == LEGACY_FORMAT, "unknown page analysis format")
    check_overrides(meta)
    runs = meta["runs"]
    projected = {}
    for number, run in enumerate(runs, 1):
        if run.get("analysis_version") in (2, 3):
            projected[number] = split_run(run, number, meta["genre_overrides"].get(run["run_id"], {}))
        elif run.get("analysis_version")==4:
            projected[number]=(render_run(run),[])
    docs = {}
    index_name = analysis_name(folder)
    body = header(meta["title"], resource_name(folder)).rstrip()
    body += "\n\n最新から過去へ、ジャンルとRunを選択できます。実画像・派生画像は既存assets/を参照します。静止画像のみ。Motion・操作・音声の時間変化は未観測。\n"
    has_temporal = any(r.get("analysis_version")==4 for r in runs)
    if has_temporal:
        body=body.replace("静止画像のみ。Motion・操作・音声の時間変化は未観測。","静止画Runと録画Runを区別する。動的観測は対応する録画の範囲に限る。")
    genres = {}
    for genre in GENRES:
        numbers = [n for n in reversed(projected) if projected[n][0][genre]]
        if not numbers:
            continue
        genres[genre] = numbers
        name = page_genre_name(folder, genre)
        title = meta["title"] + " — " + GENRE_LABELS[genre]
        content = "# " + visible(title) + "\n\n[分析Index](" + index_name + ")\n\n静止画像の観測に基づく。Run別の取得範囲・制約・分析マップは分析Indexを参照。\n"
        if any(runs[n-1].get("analysis_version")==4 for n in numbers):
            content=content.replace("静止画像の観測に基づく。","静止画または録画の観測に基づく。録画の時間は先頭動画フレーム基準。")
        for n in numbers:
            content += "\n## Run " + str(n) + "\n\n" + "\n\n".join(projected[n][0][genre]) + "\n"
        genre_meta = {"schema_version": 2, "kind": "page-analysis", "resource_id": meta["resource_id"],
                      "genre": genre, "title": title, "run_ids": [runs[n-1]["run_id"] for n in numbers]}
        docs[name] = md_bytes(genre_meta, content)
    if genres:
        body += "\n## ジャンル別分析\n\n| ジャンル | Run数 |\n|---|---:|\n"
        for genre, numbers in genres.items():
            body += f"| [{GENRE_LABELS[genre]}]({page_genre_name(folder,genre)}) | {len(numbers)} |\n"
        body += "\n## Run一覧\n\n| Run | 分析ジャンル | 観測画像 |\n|---|---|---|\n"
        for n in reversed(projected):
            run = runs[n-1]
            links = " / ".join(f"[{GENRE_LABELS[g]}]({page_genre_name(folder,g)}#run-{n})"
                               for g in genres if n in genres[g])
            evidence = " / ".join(f"[{visible(e['path'].split('/')[-1])}]({e['path']})" for e in run["evidence"])
            if run.get("analysis_version")==4:
                evidence=f"[元動画]({run['media']['path']}) · 録画 · {run['media']['duration_ms']} ms"
            body += f"| {n} | {links} | {evidence} |\n"
        body += "\n## Run別の分析マップ・検索語・制約\n"
        for n in reversed(projected):
            run = runs[n-1]
            body += f"\n<details>\n<summary>Run {n}</summary>\n\n"
            maps = [f"[{d['evidence_id']} — Element Map]({d['path']})" for d in run["derived"] if d["kind"] == "map"]
            if maps:
                body += " / ".join(maps) + "\n\n"
            if run.get("analysis_version")==4:
                body += "録画Run。時系列観測と制約は各ジャンル本文を参照。\n\n"
            body += "\n\n".join(projected[n][1]) + "\n\n</details>\n"
    if legacy:
        body += "\n" + LEGACY + legacy.strip() + "\n\n</details>\n"
    return body.rstrip() + "\n", docs


def project_documents(folder, meta, legacy, *, original=False):
    require(meta.get("document_format") in FORMATS, "unknown page analysis format")
    if meta["document_format"] == LEGACY_FORMAT:
        return project_documents_v1(folder, meta, legacy)
    from visual_analysis_format import project_visual_documents
    check_overrides(meta)
    return project_visual_documents(folder, meta, legacy, primary_genre, original=original)


def validate_projection(folder, resource):
    path = analysis_file(folder)
    names = {page_genre_name(folder, g) for g in GENRES}
    existing = {p.name for p in folder.iterdir() if p.name in names}
    if not path.exists() and not path.is_symlink():
        require(not existing, "orphan genre analysis")
        return
    require(path.is_file() and not path.is_symlink(), "invalid analysis path")
    meta, body = read_md(path)
    if path.name != analysis_name(folder):
        require(not existing and "document_format" not in meta, "legacy analysis cannot have genre files")
        return
    require(meta.get("kind") == "analysis" and meta.get("resource_id") == resource["id"]
            and meta.get("document_format") in FORMATS, "invalid analysis index ownership/format")
    legacy = legacy_text(meta, body, folder)
    original = original_visual_index(meta, body)
    expected_body, docs = project_documents(folder, meta, legacy, original=original)
    require(body == expected_body and existing == set(docs), "analysis genre index/content mismatch")
    if meta["document_format"] == FORMAT:
        _, registration_body = read_md(folder / resource_name(folder))
        sections = [s for s in custom_sections(registration_body,set()) if s.startswith("## デザイン分析\n")]
        require(sections == [page_analysis_section(folder,set(docs),meta=meta, resource=resource, original=original)], "page genre navigation mismatch")
    for name, data in docs.items():
        p = folder/name
        require(p.is_file() and not p.is_symlink() and p.read_bytes() == data, "analysis genre content mismatch: " + name)
