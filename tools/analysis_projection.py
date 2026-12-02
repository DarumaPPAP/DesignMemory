"""Genre views of one page's analysis runs. No extra evidence store."""
from markdown_format import (GENRES, GENRE_LABELS, analysis_name, analysis_file, resource_name,
                             page_genre_name, read_md, md_bytes, visible)
from visual_elements import LEGACY, legacy_body, SCOPE_LABELS, ASPECT_LABELS, STATIC_LIMIT
from visual_layout import LABELS as REGION_LABELS, ASPECTS as LAYOUT_ASPECTS
from document_template import render_template, blocks
from dynamic_analysis import render_run

FORMAT = "genre-v1"
DEFAULT_GENRE = {"web-ui": "ui", "embedded-game-ui": "ui", "overlay": "ui",
                 "layout": "layout", "illustration": "visual-design", "background": "visual-design"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def legacy_text(meta, body, folder):
    if meta.get("document_format") != FORMAT:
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


def item(name, evidence, observations, interpretation, application, constraints, optional=""):
    return render_template("analysis-item", NAME=name, EVIDENCE=evidence,
                           OBSERVATIONS=observations, INTERPRETATION=visible(interpretation),
                           APPLICATION=visible(application), CONSTRAINTS=visible(constraints),
                           OPTIONAL=optional).rstrip()


def limits(items):
    return "**未観測事項**\n\n" + "\n".join("- " + visible(x) for x in items) if items else ""


def split_run(run, number, overrides):
    """Render v2/v3 from structured observations, not from parsed Markdown headings."""
    m = run["element_manifest"]
    records = run["derived"]
    evidence = {e["id"]: e for e in m["evidence"]}
    result = {g: [] for g in GENRES}
    refs = {}
    if m.get("layout"):
        for view in m["layout"]["views"]:
            eid = view["evidence_id"]
            path = evidence[eid]["path"]
            pictures = []
            for kind, label in (("layout-map", "Layout Map（実画像の領域）"), ("wireframe", "Wireframe（抽象化）")):
                rec = next(r for r in records if r["kind"] == kind and r["evidence_id"] == eid)
                pictures.append(f"**{label}**\n\n![{label}]({rec['path']})")
            rows = ["| 番号 | 領域 | 役割 |", "|---|---|---|"]
            for n, region in enumerate(view["regions"], 1):
                refs[(eid, region["id"])] = f"{n:02d}. {visible(region['name'])}"
                rows.append(f"| {n:02d} | {visible(region['name'])} | {REGION_LABELS[region['kind']]} |")
            obs = []
            for o in view["observations"]:
                labels = " / ".join(refs[(eid, rid)] for rid in o["regions"])
                obs.append(f"- **{LAYOUT_ASPECTS[o['aspect']]}：** {visible(o['statement'])}（{labels}）")
            result["layout"].append(item("全体Layout分析（Macro） — " + visible(path.split("/")[-1]),
                blocks(f"[元画像]({path})", *pictures, "番号は領域凡例と対応。Wireframeは観測範囲の抽象化であり、隠れた画面は補完しない。", "\n".join(rows)),
                "**観測したLayout**\n\n" + "\n".join(obs), view["interpretation"], view["application"],
                view["constraints"], limits(view["limitations"])))
        names = {e["id"]: e["name"] for e in m["elements"]}
        for group in m["layout"]["groups"]:
            member_rows = []
            for eid in dict.fromkeys(x["evidence_id"] for x in group["members"]):
                path = evidence[eid]["path"]
                labels = " / ".join(refs[(eid, x["region_id"])] for x in group["members"] if x["evidence_id"] == eid)
                member_rows.append(f"[元画像 {eid}]({path}) — {labels}")
            related = "関連する個別要素：" + " / ".join(visible(names[e]) for e in group["element_ids"]) if group["element_ids"] else ""
            result["layout"].append(item("グループ・セクション分析（Meso） — " + visible(group["name"]),
                blocks(*member_rows), "**観測した関係**：" + visible(group["observation"]),
                group["interpretation"], group["application"], group["constraints"], related))
    if m.get("responsive"):
        result["layout"].append("### Desktop・Mobileの違い\n\n" + visible(m["responsive"]))
    result["visual-design"].append("### デザインの全体的な特徴\n\n" + visible(m["overview"]))
    for n, el in enumerate(m["elements"], 1):
        pictures = []
        for region in el["regions"]:
            d = next(d for d in records if d["kind"] == "crop" and d["element_id"] == el["id"]
                     and d["evidence_id"] == region["evidence_id"])
            pictures.append(f"![{visible(el['name'])}・{region['evidence_id']}]({d['path']})\n\n"
                            f"[元画像]({d['source_path']}) の切り抜き")
        obs = "\n".join(f"- **{ASPECT_LABELS[f['aspect']]}：** {visible(f['statement'])}" for f in el["features"])
        result[primary_genre(el, overrides)].append(item(f"{n:02d}. {visible(el['name'])}",
            blocks("対象：" + SCOPE_LABELS[el["scope"]], *pictures), "**観測した表現**\n\n" + obs,
            el["nuance"], el["application"], el["constraints"], limits(el.get("limitations", []))))
    notes = []
    if m.get("keywords"):
        notes.append("**検索語（AI分析）**：" + ", ".join(visible(k) for k in m["keywords"]))
    notes.append("**未観測・限界**\n\n" + "\n".join("- " + visible(s) for s in dict.fromkeys([STATIC_LIMIT, *m["limitations"]])))
    return result, notes


def project_documents(folder, meta, legacy):
    require(meta.get("document_format") == FORMAT, "unknown page analysis format")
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
    body = ""
    scope = ("静止画Runと録画Runを区別する。動的観測は対応する録画の範囲に限る。"
             if any(r.get("analysis_version") == 4 for r in runs) else "静止画像のみ。Motion・操作・音声の時間変化は未観測。")
    genres = {}
    for genre in GENRES:
        numbers = [n for n in reversed(projected) if projected[n][0][genre]]
        if not numbers:
            continue
        genres[genre] = numbers
        name = page_genre_name(folder, genre)
        title = meta["title"] + " — " + GENRE_LABELS[genre]
        genre_scope = ("静止画または録画の観測。録画の時間は先頭動画フレーム基準。"
                       if any(runs[n-1].get("analysis_version") == 4 for n in numbers) else "静止画像の観測。")
        run_blocks = []
        for n in numbers:
            parts = projected[n][0][genre]
            if runs[n-1].get("analysis_version") == 4:
                parts = parts + ["**Run共通の制約**\n\n" + "\n".join("- " + visible(x) for x in runs[n-1]["temporal_manifest"]["limitations"])]
            run_blocks.append(render_template("analysis-run", NUMBER=str(n), ITEMS=blocks(*parts)))
        content = render_template("genre-" + genre, TITLE=visible(meta["title"]), INDEX=index_name,
                                  REGISTRATION=resource_name(folder), SCOPE=genre_scope + " 取得範囲・制約・マップは分析Indexを参照。",
                                  RUNS=blocks(*run_blocks))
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
            note = "録画Run。時系列観測と制約は各ジャンル本文を参照。" if run.get("analysis_version") == 4 else ""
            body += blocks(" / ".join(maps), note, *projected[n][1]) + "\n\n</details>\n"
    if legacy:
        body += "\n" + LEGACY + legacy.strip() + "\n\n</details>\n"
    return render_template("analysis-index", TITLE=visible(meta["title"]), REGISTRATION=resource_name(folder),
                           SCOPE=scope, SECTIONS=body.strip()), docs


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
            and meta.get("document_format") == FORMAT, "invalid analysis index ownership/format")
    legacy = legacy_text(meta, body, folder)
    expected_body, docs = project_documents(folder, meta, legacy)
    require(body == expected_body and existing == set(docs), "analysis genre index/content mismatch")
    for name, data in docs.items():
        p = folder/name
        require(p.is_file() and not p.is_symlink() and p.read_bytes() == data, "analysis genre content mismatch: " + name)
