"""Canonical v2 Markdown, with closed metadata at the end."""
import html
import json
import re
from collections import Counter
from scroll_capture import resource_status, base_role
from capture_composition import full_page_state

MARKER = "<details>\n<summary>Metadata / 登録情報</summary>\n\n"
HEADER = "| 項目 | 値 |\n|---|---|\n"
ASSET_HEADER = "| path | role | sha256 | captured_at | viewport |\n|---|---|---|---|---|\n"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
GENRES = ("layout", "ui", "effect", "visual-design")
GENRE_LABELS = {"layout": "Layout", "ui": "UI", "effect": "Effect", "visual-design": "Visual Design"}


def cell(value):
    text = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    for char in ("|", "<", ">", "&", chr(96)):
        text = text.replace(char, "\\u%04x" % ord(char))
    return chr(96) + text + chr(96)


def value(text):
    text = text.strip()
    if not text.startswith(chr(96)) or not text.endswith(chr(96)):
        raise ValueError("metadata cells must be inline JSON")
    return json.loads(text[1:-1])


def table_rows(text, header, width):
    if not text.startswith(header):
        raise ValueError("invalid metadata table header")
    for line in text[len(header):].splitlines():
        if not line.startswith("|") or not line.endswith("|"):
            raise ValueError("invalid metadata row")
        fields = line[1:-1].split("|")
        if len(fields) != width:
            raise ValueError("invalid metadata column count")
        yield [field.strip() for field in fields]


def read_md(path):
    raw = path.read_text(encoding="utf-8")
    if raw.startswith("---\n") or raw.count(MARKER) != 1 or not raw.endswith("</details>\n"):
        raise ValueError(f"invalid v2 metadata placement: {path}")
    body, section = raw.split(MARKER)
    if not body.endswith("\n---\n\n"):
        raise ValueError(f"missing metadata separator: {path}")
    section = section[:-len("\n</details>\n")].rstrip("\n")
    parts = section.split("\n\n### Assets\n\n")
    if len(parts) > 2:
        raise ValueError("duplicate Assets section")
    d = {}
    for key, val in table_rows(parts[0], HEADER, 2):
        if not re.fullmatch(r"[a-z][a-z0-9_]*", key) or key in d or key == "assets":
            raise ValueError(f"invalid or duplicate metadata key: {key}")
        d[key] = value(val)
    if d.get("kind") != "source":
        d["assets"] = []
        if len(parts) == 2:
            for fields in table_rows(parts[1], ASSET_HEADER, 5):
                d["assets"].append(dict(zip(("path", "role", "sha256", "captured_at", "viewport"),
                                            map(value, fields))))
    elif len(parts) == 2:
        raise ValueError("source cannot own assets")
    return d, body[:-len("\n---\n\n")].rstrip() + "\n"


def md_bytes(data, body):
    lines = [body.rstrip(), "", "---", "", MARKER.rstrip(), "", HEADER.rstrip()]
    for key, val in data.items():
        if key != "assets":
            lines.append(f"| {key} | {cell(val)} |")
    if data.get("assets"):
        lines += ["", "### Assets", "", ASSET_HEADER.rstrip()]
        for asset in data["assets"]:
            if set(asset) - {"path", "role", "sha256", "captured_at", "viewport"}:
                raise ValueError("unknown asset fields")
            lines.append("| " + " | ".join(cell(asset.get(k)) for k in
                         ("path", "role", "sha256", "captured_at", "viewport")) + " |")
    return ("\n".join(lines) + "\n\n</details>\n").encode("utf-8")


def visible(text):
    text = html.escape(" ".join(str(text).split()), quote=False).replace("|", "&#124;")
    return re.sub(r"([\\\[\]*_#])", r"\\\1", text)


def nav_name(folder):
    return folder.name + "_index.md"


def resource_stem(folder, kind="reference"):
    return folder.name if kind == "knowledge" else folder.parent.name + "_" + folder.name


def resource_name(folder, kind="reference"):
    return resource_stem(folder, kind) + ".md"


def legacy_analysis_name(folder, kind="reference"):
    return resource_stem(folder, kind) + "_analysis.md"


def analysis_name(folder, kind="reference"):
    if (kind == "reference" and folder.parent.parent.name in ("pc", "mobile")
            and folder.parent.parent.parent.name == "web"):
        return resource_stem(folder, kind) + "_analysis_index.md"
    return legacy_analysis_name(folder, kind)


def analysis_file(folder):
    current = folder / analysis_name(folder)
    legacy = folder / legacy_analysis_name(folder)
    if current != legacy and (current.exists() or current.is_symlink()) and (legacy.exists() or legacy.is_symlink()):
        raise ValueError("duplicate analysis index and legacy document")
    return legacy if legacy.exists() or legacy.is_symlink() else current


def page_genre_name(folder, genre):
    return resource_stem(folder) + "_" + genre + ".md"


DEFAULT_GENRE = {"web-ui":"ui","embedded-game-ui":"ui","overlay":"ui","layout":"layout",
                 "illustration":"visual-design","background":"visual-design"}
CAPTURE_STATE_LABEL = {"current":"最新取得","mixed":"新旧混在",
                       "historical":"過去取得","unknown":"取得世代不明","recorded":"別録画"}
CAPTURE_LINK_LABEL = {"current":"最新の静止画","mixed":"新旧の静止画",
                      "historical":"過去の静止画","unknown":"取得時期不明の静止画","recorded":"操作動画"}
CAPTURE_RANK = {"current":0,"recorded":1,"mixed":2,"unknown":3,"historical":4}


def run_capture_state(run, resource):
    paths = {e["path"] for e in run.get("evidence", [])}
    latest = set(resource.get("latest_capture", []))
    reviewed = set(resource.get("capture_reviews", {}))
    if not latest or not paths:
        return "unknown"
    if paths <= latest and paths <= reviewed:
        return "current"
    return "mixed" if paths & latest else "historical"


def layout_view_title(view, path, number):
    label = "ページ全体" if "-full" in path else "・".join(r["name"] for r in view["regions"][:2])
    return f"全体構成 — {label}（図{number}）"


def layout_group_title(group, elements):
    name = group["name"]
    if any(e["name"] == name for e in elements):
        return "領域間の関係 — " + name
    return name


def genre_run_catalog(meta, resource, *, original=False):
    catalog = {g:[] for g in GENRES}
    for n,run in reversed(list(enumerate(meta["runs"],1))):
        if run.get("analysis_version")==4:
            for genre in GENRES:
                names=[e["name"] for e in run["temporal_manifest"]["elements"] if e["genre"]==genre]
                if names:
                    catalog[genre].append({"number":n,"state":"recorded","names":list(dict.fromkeys(names))})
            continue
        if run.get("analysis_version") not in (2,3):
            continue
        m = run["element_manifest"]
        names = {g:[] for g in GENRES}
        overrides = meta.get("genre_overrides",{}).get(run["run_id"],{})
        if m.get("layout"):
            for group in m["layout"]["groups"]:
                title = (layout_group_title(group,m["elements"])
                         if not original and meta.get("document_format") == "genre-v2" else group["name"])
                names["layout"].append(title)
            names["layout"].extend(r["name"] for v in m["layout"]["views"] for r in v["regions"])
            if meta.get("document_format") == "genre-v2":
                paths = {e["id"]:e["path"] for e in run["evidence"]}
                for number, view in enumerate(m["layout"]["views"], 1):
                    path = paths[view["evidence_id"]]
                    if not original:
                        names["layout"].append(layout_view_title(view, path, number))
                    names["layout"].append("全体構成 — "+path.split("/")[-1])
            if any("-full" in e["path"] for e in run["evidence"]):
                names["layout"].insert(0,"Full Page")
        if meta.get("document_format") == "genre-v2" and m.get("responsive"):
            names["layout"].append("Desktop・Mobileの配置比較")
        if run["analysis_version"] == 3 or meta.get("document_format") == "genre-v2":
            names["visual-design"].append("全体的な視覚特徴")
        for e in m["elements"]:
            genre = overrides.get(e["id"],e.get("genre",DEFAULT_GENRE[e["scope"]]))
            names[genre].append(e["name"])
        for genre,labels in names.items():
            if labels:
                catalog[genre].append({"number":n,"state":run_capture_state(run,resource),
                                       "names":list(dict.fromkeys(labels))})
    for records in catalog.values():
        records.sort(key=lambda r:(CAPTURE_RANK[r["state"]],-r["number"]))
    return catalog


def representative_names(records,limit=8):
    ordered=list(dict.fromkeys(n for r in records for n in r["names"]))
    counts={n:sum(n in r["names"] for r in records) for n in ordered}
    recent={n:next(i for i,r in enumerate(records) if n in r["names"]) for n in ordered}
    return sorted(ordered,key=lambda n:(CAPTURE_RANK[records[recent[n]]["state"]],
                  counts[n],recent[n],ordered.index(n)))[:limit]


def topic_summary(record):
    names = [n for n in record["names"] if not n.startswith("全体構成 — ")]
    return visible(" / ".join("ページ全体" if n == "Full Page" else n for n in names[:3]))


def page_order_key(pair):
    """Prioritize the page's semantic Home label, independent of its URL-derived slug."""
    path, data = pair
    is_home = data["page_label"].strip().casefold() in ("home", "ホーム")
    priority = 0 if is_home else 1 if path.name == "home" else 2
    return priority, path.name


def analysis_navigation(pages,overrides=None, *, original=False):
    overrides=overrides or {}
    rows=[]
    for path,d in sorted(pages,key=page_order_key):
        index=path/analysis_name(path)
        if path in overrides:
            meta,names=overrides[path]
        else:
            if not index.is_file():
                continue
            meta,_=read_md(index)
            names={page_genre_name(path,g) for g in GENRES if (path/page_genre_name(path,g)).is_file()}
        if meta.get("document_format") not in ("genre-v1", "genre-v2"):
            continue
        catalog=genre_run_catalog(meta,d,original=original)
        for genre in GENRES:
            name=page_genre_name(path,genre)
            records=catalog[genre]
            if name not in names or not records:
                continue
            link=f"{path.name}/{name}"
            if original:
                run_links=[]
                for state,label in CAPTURE_STATE_LABEL.items():
                    selected=[r["number"] for r in records if r["state"]==state]
                    if selected:
                        run_links.append(label+" "+" ".join(f"[{n}]({link}#run-{n})" for n in selected))
                summary=visible(" / ".join(representative_names(records)))
                rows.append(f"| [{visible(d['page_label'])}]({path.name}/{index.name}) | "
                            f"[{GENRE_LABELS[genre]}]({link}) | {' / '.join(run_links)} | {summary} |")
                continue
            summary = topic_summary(records[0])
            links = []
            counts = Counter(r["state"] for r in records)
            for record in records:
                n = record["number"]
                label = CAPTURE_LINK_LABEL[record["state"]]
                if counts[record["state"]] > 1:
                    label += "（" + meta["runs"][n-1]["analyzed_at"][:10] + "）"
                links.append(f"[{label}]({link}#run-{n})")
            rows.append(f"| [{visible(d['page_label'])}]({path.name}/{index.name}) | "
                        f"[{GENRE_LABELS[genre]}]({link}) | {summary} | {' / '.join(links)} |")
    if not rows:
        return ""
    if original:
        return "\n".join(["## ページ別分析","",
                          "Runの取得世代は登録済み最新取得セットとの照合結果であり、現在のライブ画面の保証ではありません。",
                          "代表要素は取得世代を優先し、同じ世代では出現頻度の低い名称を優先します。全要素はジャンル資料を参照してください。","",
                          "| ページ / 分析Index | ジャンル | Run（取得世代） | 代表要素 |","|---|---|---|---|",*rows])
    return "\n".join(["## ページ別分析", "",
                      "「最新」は登録済みの静止画が基準です。操作動画は別録画です。日付は分析日を示します。", "",
                      "| デザイン分析一覧 | ジャンル | 主な対象 | 参照資料 |", "|---|---|---|---|", *rows])


def custom_sections(body, generated):
    parts = re.split(r"(?m)(?=^## )", body)
    return [p.rstrip() for p in parts[1:] if p.splitlines()[0][3:].strip() not in generated
            and any(line.strip() for line in p.splitlines()[1:])]


def recording_links(meta):
    """Unique original recordings remain owned by their first analysis Run."""
    recordings = {}
    for n, run in enumerate(meta.get("runs",[]),1):
        if run.get("analysis_version")==4:
            media = run["media"]
            recordings.setdefault(media["path"], (n,media["duration_ms"]))
    return recordings


def original_visual_index(meta, body):
    return meta.get("document_format") == "genre-v2" and "\n## Run一覧\n" in body


def page_analysis_section(folder, names, index_name=None, meta=None, *, resource, original=False):
    index_name = index_name or analysis_name(folder)
    rows = ["| ジャンル | 資料 |" if original else "| ジャンル | 主な分析対象 |", "|---|---|"]
    catalog = genre_run_catalog(meta, resource) if not original and meta and meta.get("document_format") == "genre-v2" else {}
    for genre in GENRES:
        name = page_genre_name(folder, genre)
        if name in names:
            records = catalog.get(genre)
            if records:
                first = records[0]
                if first["state"] == "current":
                    topics = topic_summary(first)
                else:
                    label = CAPTURE_LINK_LABEL[first["state"]]
                    topics = f"[{label}]({name}#run-{first['number']})"
                    if first["state"] == "recorded":
                        topics += " — " + topic_summary(first)
                rows.append(f"| [{GENRE_LABELS[genre]}]({name}) | {topics} |")
            else:
                rows.append(f"| {GENRE_LABELS[genre]} | [分析資料]({name}) |")
    body = ["## デザイン分析", "", *rows, ""] if len(rows)>2 else ["## デザイン分析", ""]
    if catalog:
        current = next((r for r in catalog["visual-design"] if r["state"] == "current"), None)
        if current:
            summary = meta["runs"][current["number"]-1]["element_manifest"]["overview"]
            body[2:2] = [visible(summary), ""]
    body += [f"[分析対象・根拠・履歴]({index_name})" if original else f"[デザイン分析一覧と履歴]({index_name})"]
    recordings = recording_links(meta or {})
    if recordings:
        body += ["", "### 録画・Motion" if original else "### 操作動画・アニメーション", ""]
        for path,(n,duration) in recordings.items():
            # genre-v1 has Run headings in the genre files, not the analysis Index.
            # Preserve its old Index without advertising a nonexistent fragment.
            target = index_name
            if meta.get("document_format") == "genre-v1":
                genres = {e["genre"] for e in meta["runs"][n-1]["temporal_manifest"]["elements"]}
                genre = next(g for g in GENRES if g in genres)
                target = page_genre_name(folder,genre)
            if original:
                body.append(f"- [元録画]({path}) · {duration} ms · [Run {n}]({target}#run-{n})")
                continue
            elements = meta["runs"][n-1]["temporal_manifest"]["elements"]
            title = visible(" / ".join(dict.fromkeys(e["name"] for e in elements)))
            body.append(f"- [{title}]({path})（{duration/1000:.2f}秒） · [分析の根拠]({target}#run-{n})")
    return "\n".join(body)


def update_page_analysis(body, folder, names, meta=None, *, resource):
    """Replace generated navigation only, retaining all other registration text."""
    parts = re.split(r"(?m)(?=^## )", body)
    parts = [part for i,part in enumerate(parts)
             if not i or part.splitlines()[0] not in ("## 分析","## デザイン分析")]
    nav = page_analysis_section(folder,names,meta=meta,resource=resource)
    at = next((i for i,part in enumerate(parts) if part.startswith("## 取得素材\n")), len(parts))
    parts.insert(at, nav)
    return "\n\n".join(part.rstrip() for part in parts if part.strip()) + "\n"


def representative_asset(d):
    latest = set(d.get("latest_capture", [a["path"] for a in d["assets"]]))
    candidates = [a for a in d["assets"] if a["path"] in latest]
    if not candidates:
        return None
    return min(candidates,key=lambda a:(
        a["path"] not in d.get("capture_reviews",{}),
        a["role"] not in ("desktop","mobile"),
        a["role"].endswith("-full"),
        d.get("capture_geometry",{}).get(a["path"],{}).get("y",0),a["role"]))


def status_label(d):
    return {"CAPTURED":"取得済み", "PARTIAL":"一部取得", "URL_ONLY":"URLのみ"}[resource_status(d)]


def coverage_label(state):
    return {"complete":"全体取得", "partial":"部分取得"}.get(state, state)


def render_page(d, folder, previous=""):
    lines = ["# " + visible(d["title"]), "",
             f"[サイト一覧](../{nav_name(folder.parent)}) / [公式ページ](<{d['source_url']}>) · Web / {d['device'].upper()}", ""]
    representative = representative_asset(d)
    labels = {"desktop":"Desktop","mobile":"Mobile","desktop-full":"Desktop Full Page","mobile-full":"Mobile Full Page"}
    def label_for(a):
        role = a["role"]
        return base_role(role).title()+" — Scroll "+role.rsplit("-",1)[1] if "-scroll-" in role else labels.get(role,role)
    reviews,geometry = d.get("capture_reviews",{}), d.get("capture_geometry",{})
    def caption(a):
        status = "通常画面の目視確認済み。" if a["path"] in reviews else "旧取得画像（通常画面の確認記録なし）。"
        if "composition" in reviews.get(a["path"],{}):
            status += " 実スクロール画像の合成（単一時刻の撮影ではない）。全体Layout用。固定UI・細部は部分画像を参照。"
        if a["path"] in geometry:
            g = geometry[a["path"]]
            end = g["document_height"] if a["role"].endswith("-full") else g["y"]+a["viewport"]["height"]
            status += f" 取得範囲：{g['y']}–{end} / {g['document_height']} CSS px"
        return status
    if representative:
        lines += [f"![{visible(label_for(representative))}]({representative['path']})", "",caption(representative),""]
    if analysis_file(folder).is_file():
        names = {page_genre_name(folder,g) for g in GENRES if (folder/page_genre_name(folder,g)).is_file()}
        analysis_meta,analysis_body = read_md(analysis_file(folder))
        lines += [page_analysis_section(folder,names,analysis_file(folder).name,analysis_meta,resource=d,
                                        original=original_visual_index(analysis_meta, analysis_body)),""]
    if d["assets"]:
        lines += ["## 取得素材",""]
        latest = set(d.get("latest_capture",[a["path"] for a in d["assets"]]))
        current = [a for a in d["assets"] if a["path"] in latest]
        full = [a for a in current if a["role"].endswith("-full")]
        detail = sorted([a for a in current if a not in full],
                        key=lambda a:(geometry.get(a["path"],{}).get("y",0),a["role"]))
        if full:
            lines += ["### ページ全体",""]
            for a in full:
                if a==representative:
                    lines += [f"[冒頭の全体画像]({a['path']})",""]
                else:
                    lines += [f"![{visible(label_for(a))}]({a['path']})","",caption(a),""]
        if detail:
            lines += ["### 部分画像",""]
            for a in detail:
                if a==representative:
                    lines += [f"[冒頭の代表画像]({a['path']})",""]
                else:
                    lines += [f"![{visible(label_for(a))}]({a['path']})","",caption(a),""]
        historical = [a for a in d["assets"] if a["path"] not in latest]
        if historical:
            lines += ["<details>","<summary>過去の取得画像（証拠保持）</summary>",""]
            for a in historical:
                lines += [f"![{visible(label_for(a))}]({a['path']})","",caption(a),""]
            lines += ["</details>",""]
    lines += ["## 取得情報", "", "| 項目 | 内容 |", "|---|---|",
              f"| ページ | {visible(d['page_label'])} |",
              f"| 種別 | Webリファレンス（{d['device']}） |",
              f"| 取得状態 | {status_label(d)} |"]
    if "scroll_coverage" in d:
        for role,item in d["scroll_coverage"].items():
            ranges = ", ".join(f"{a}–{b}" for a,b in item["ranges"]) or "—"
            height = item["document_height"] or "—"
            lines.append(f"| {role.title()} 縦方向 | {coverage_label(item['state'])} · {item['frames']}枚 · {ranges} / {height} CSS px |")
    else:
        lines.append("| 通常画面・縦方向 | 旧取得（範囲確認記録なし） |")
    if "latest_capture" in d:
        batch=[a for a in d["assets"] if a["path"] in d["latest_capture"]]
        state=full_page_state(batch,geometry,reviews)
        label={"native":"Native","stitched":"Stitched（実スクロール合成）",
               "viewport-equivalent":"Viewport兼用","missing":"未取得（全体Layout品質Gate未達）"}[state]
        lines.append(f"| ページ全体 | {label} |")
    if d.get("categories"):
        lines.append("| カテゴリ | " + visible(", ".join(d["categories"])) + " |")
    if d.get("tags"):
        lines.append("| タグ | " + visible(", ".join(d["tags"])) + " |")
    if d.get("capture_notes"):
        lines += ["", "### 取得時の注意点", ""] + ["- "+visible(s) for s in d["capture_notes"]]
    for section in custom_sections(previous, {"プレビュー","取得素材","取得情報","分析","デザイン分析"}):
        lines += ["",section]
    return "\n".join(lines).rstrip()+"\n"


def render_source(sd, folder, pages, previous="", analysis_overrides=None):
    lines = ["# " + visible(sd["title"]), "",
             f"[{sd['device'].upper()}一覧](../{nav_name(folder.parent)}) / [公式サイト](<{sd['source_url']}>)", "",
             ]
    lines += ["## 登録ページ一覧", "", "| ページ | 取得範囲 | 取得状態 |",
              "|---|:---:|---|"]
    for path, d in sorted(pages, key=page_order_key):
        roles = {a.get("role") for a in d["assets"]}
        role = "desktop" if sd["device"] == "pc" else "mobile"
        state = d.get("scroll_coverage",{}).get(role,{}).get("state","旧取得" if role in roles else "—")
        lines.append(f"| [{visible(d['page_label'])}]({path.name}/{resource_name(path)}) | "
                     f"{coverage_label(state)} | {status_label(d)} |")
    navigation = analysis_navigation(pages, analysis_overrides)
    if navigation:
        lines += ["", navigation]
    for section in custom_sections(previous, {"登録ページ一覧", "ページ別分析"}):
        lines += ["", section]
    return "\n".join(lines).rstrip() + "\n"


def render_web(sources, device):
    lines = ["# Webリファレンス — " + ("PC" if device == "pc" else "Mobile"), "", "[Web一覧](../web_index.md)", "", "| サイト | 登録ページ |", "|---|---:|"]
    for folder, sd, count in sorted(sources, key=lambda item: item[0].name):
        lines.append(f"| [{visible(sd['title'])}]({folder.name}/{nav_name(folder)}) | {count} |")
    return "\n".join(lines) + "\n"
