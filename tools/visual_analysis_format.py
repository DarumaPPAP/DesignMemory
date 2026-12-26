"""C-format views of canonical observations, not a second evidence store."""
import re
from markdown_format import GENRES, GENRE_LABELS, visible, analysis_name, resource_name, page_genre_name, md_bytes
from visual_elements import ASPECT_LABELS, SCOPE_LABELS, STATIC_LIMIT, LEGACY
from visual_layout import LABELS, ASPECTS


def block(*parts):
    return "\n\n".join(p.strip() for p in parts if p and p.strip())


def h(title, content, level=3):
    return block("#" * level + " " + title, content)


def bullets(items):
    return "\n".join("- " + visible(x) for x in items)


def link(name, path):
    return f"[{visible(name)}]({path})"


def image(name, path):
    return "!" + link(name, path)


def record(run, kind, **fields):
    return next(d for d in run["derived"] if d["kind"] == kind and
                all(d.get(k) == v for k, v in fields.items()))


def interpretation(observed, meaning, application, constraints, limitations=()):
    return block(observed, h("解釈（仮説）", visible(meaning)),
                 h("応用方法", visible(application)), h("適用上の注意", visible(constraints)),
                 h("未観測事項", bullets(limitations)) if limitations else "")


def static_sections(run, overrides, primary_genre, *, expand_groups=False):
    m = run["element_manifest"]
    out = {g: [] for g in GENRES}
    paths = {e["id"]: e["path"] for e in m["evidence"]}
    refs = {}
    compact=run.get("recipe_version")==4
    if m.get("layout"):
        views=m["layout"]["views"]
        # Keep one Macro illustration inline. Detail illustrations remain reachable
        # from the same document, without loading every map in the reading flow.
        primary=next((v["evidence_id"] for v in views if "-full" in paths[v["evidence_id"]]),views[0]["evidence_id"])
        by_id={v["evidence_id"]:v for v in views}
        for view in views:
            eid = view["evidence_id"]
            path = paths[eid]
            rows = ["| 番号 | 領域 | 役割 |", "|---:|---|---|"]
            for i, region in enumerate(view["regions"], 1):
                refs[(eid, region["id"])] = f"{i:02d}. {region['name']}"
                rows.append(f"| {i:02d} | {visible(region['name'])} | {LABELS[region['kind']]} |")
            obs = []
            for o in view["observations"]:
                names = " / ".join(visible(refs[(eid, rid)]) for rid in o["regions"])
                obs.append(f"- **{ASPECTS[o['aspect']]}：** {visible(o['statement'])}（{names}）")
            map_path=record(run,"layout-map",evidence_id=eid)["path"]
            wire_path=record(run,"wireframe",evidence_id=eid)["path"]
            maps=(h("Layout Map",image("実画像の領域",map_path)) + "\n\n" +
                  h("Wireframe",image("領域の抽象化",wire_path))) if not compact or eid==primary else (
                  link("Layout Map",map_path)+" / "+link("Wireframe",wire_path))
            content = interpretation(block(link("元画像", path),maps,
                h("領域一覧", "\n".join(rows)), h("配置・整列・余白の観測", "\n".join(obs))),
                view["interpretation"], view["application"], view["constraints"], view["limitations"])
            aliases = [r["name"] for r in view["regions"]] + (["Full Page"] if "-full" in path else [])
            out["layout"].append(("全体構成 — "+path.split("/")[-1], aliases, content))
        elements = {e["id"]: e["name"] for e in m["elements"]}
        for group in m["layout"]["groups"]:
            links = " / ".join(link(refs[(member["evidence_id"], member["region_id"])],
                                    paths[member["evidence_id"]]) for member in group["members"])
            # Do not duplicate identical Macro observations in the Meso view.
            # Selective retrieval can expand the original group when requested.
            member_views={member["evidence_id"] for member in group["members"]}
            view=by_id[next(iter(member_views))] if len(member_views)==1 else None
            duplicate=(compact and not expand_groups and view is not None
                       and group["observation"] in [o["statement"] for o in view["observations"]]
                       and all(group[k]==view[k] for k in ("interpretation","application","constraints")))
            if duplicate:
                content=block(links,"観測・解釈・応用・制約は「全体構成 — "+
                              visible(paths[view["evidence_id"]].split("/")[-1])+"」の同一記述を参照。")
            else:
                content = interpretation(block(links, h("領域間の関係", visible(group["observation"]))),
                                         group["interpretation"], group["application"], group["constraints"])
            if group["element_ids"]:
                content = block(content, "関連する個別要素："+" / ".join(visible(elements[e]) for e in group["element_ids"]))
            out["layout"].append((group["name"], [], content))
    if m.get("responsive"):
        out["layout"].append(("Desktop・Mobileの配置比較", [], visible(m["responsive"])))
    out["visual-design"].append(("全体的な視覚特徴", [],
                                 block(image("観測画像",m["evidence"][0]["path"]), visible(m["overview"]))))
    for number, el in enumerate(m["elements"],1):
        genre = primary_genre(el, overrides)
        crops = []
        for region in el["regions"]:
            d = record(run,"crop",element_id=el["id"],evidence_id=region["evidence_id"])
            map_path = record(run,"map",evidence_id=region["evidence_id"])["path"]
            crops.append(block(image(el["name"],d["path"]),link("元画像",d["source_path"])+" の切り抜き / "+link(f"Element Map {number:02d}",map_path)))
        aspects = {}
        for feature in el["features"]:
            aspects.setdefault(feature["aspect"],[]).append(feature["statement"])
        label = {"ui":"Anatomy / 観測した表現","layout":"配置の観測",
                 "effect":"静止画で観測した演出表現","visual-design":"造形・配色・質感の観測"}[genre]
        obs = block(*(h(ASPECT_LABELS[a],bullets(v),4) for a,v in aspects.items()))
        content = interpretation(block(f"要素番号 {number:02d} · "+SCOPE_LABELS[el["scope"]],*crops,h(label,obs)),
                                 el["nuance"],el["application"],el["constraints"],el.get("limitations",[]))
        out[genre].append((el["name"], [], content))
    return out


def temporal_sections(run):
    m, media = run["temporal_manifest"], run["media"]
    frames = {d["frame"]:d for d in run["derived"]}
    actions = {a["id"]:a for a in m["actions"]}
    out = {g:[] for g in GENRES}
    c = m["capture"]
    for el in m["elements"]:
        provenance = block(link("元動画",media["path"])+f" · {c['device']} · {media['duration_ms']} ms",
            "連続再生確認済み。" if c["playback_reviewed"] else "サンプルフレームのみ確認。連続挙動は未観測。",
            "遷移元URL："+visible(c["url"]) if c["end_url"] is not None else "",
            "録画終了時URL："+visible(c["end_url"]) if c["end_url"] is not None else "")
        a = actions.get(el["trigger"])
        trigger = (f"{a['ms']} ms · {visible(a['action'])} / {visible(a['target'])} · {a['basis']}"
                   if a else "未記録。因果関係は断定しない。")
        start,end = [frames[el["states"][i]["frame"]]["ms"] for i in (0,-1)]
        states = [f"観測区間：{start}–{end} ms（差 {end-start} ms。実装Durationではない）"]
        for state in el["states"]:
            d = frames[state["frame"]]
            states.append(h(f"{d['ms']} ms / frame {d['frame']}",
                            block(image(el["name"],d["path"]),visible(state["observation"])),4))
        audio = el["audio_observation"]
        sound = h("音声の観測（試聴記録）",block(
            f"{audio['start_ms']}–{audio['end_ms']} ms（試聴区間・厳密な同期計測ではない）",
            visible(audio["statement"]))) if audio is not None else ""
        content = interpretation(block(provenance,h("発火条件・操作記録",trigger),
                                 h("時系列観測（動画先頭フレーム基準）",block(*states)),sound),
                                 el["interpretation"],el["application"],el["constraints"])
        out[el["genre"]].append((el["name"],[],content))
    return out


def sections_for_run(run, overrides, primary_genre, *, expand_groups=False):
    if run.get("analysis_version") == 4:
        return temporal_sections(run)
    if run.get("analysis_version") in (2,3):
        return static_sections(run,overrides,primary_genre,expand_groups=expand_groups)
    return {g:[] for g in GENRES}


def run_limits(run):
    temporal = run.get("analysis_version") == 4
    m = run["temporal_manifest"] if temporal else run["element_manifest"]
    return [visible(x) for x in dict.fromkeys(([] if temporal else [STATIC_LIMIT])+m["limitations"])]


def item_anchor(n,i):
    return f"run-{n}-item-{i}"


def render_sections(sections, n, index_name, selected=None, *, original=False):
    items=[]
    for i,(name,aliases,content) in enumerate(sections,1):
        if selected is not None and i not in selected:
            continue
        anchors = (f'<a name="run-{n}"></a>\n' if i == 1 else "") + f'<a name="{item_anchor(n,i)}"></a>'
        items.append(block(anchors,"## "+visible(name),
                           link(f"Run {n}・根拠と観測範囲" if original else "分析の根拠と確認範囲",index_name+f"#run-{n}"),content))
    return block(*items)


def analysis_label(run):
    kind = "操作動画" if run["analysis_version"] == 4 else "静止画"
    return kind + "（" + run["analyzed_at"][:10] + "）"


def preview(run, genre, overrides, primary_genre):
    if run["analysis_version"] == 4:
        element = next(e for e in run["temporal_manifest"]["elements"] if e["genre"] == genre)
        state = element["states"][-1]
        path = record(run, "frame", frame=state["frame"])["path"]
        return block(image(element["name"], path), visible(state["observation"]))

    manifest = run["element_manifest"]
    element = next((e for e in manifest["elements"] if primary_genre(e, overrides) == genre), None)
    if genre == "layout" and manifest.get("layout"):
        views = manifest["layout"]["views"]
        full = {e["id"] for e in manifest["evidence"] if "-full" in e["path"]}
        view = next((v for v in views if v["evidence_id"] in full), views[0])
        path = record(run, "layout-map", evidence_id=view["evidence_id"])["path"]
        return block(image("領域の配置", path), visible(view["observations"][0]["statement"]))
    if element and genre != "visual-design":
        crop = record(run, "crop", element_id=element["id"], evidence_id=element["regions"][0]["evidence_id"])
        return block(image(element["name"], crop["path"]), visible(element["features"][0]["statement"]))
    return block(image("代表画像", manifest["evidence"][0]["path"]), visible(manifest["overview"]))


def project_visual_documents(folder, meta, legacy, primary_genre, *, original=False):
    runs = meta["runs"]
    idx,page = analysis_name(folder),resource_name(folder)
    projected = {n:sections_for_run(run,meta["genre_overrides"].get(run["run_id"],{}),primary_genre)
                 for n,run in enumerate(runs,1) if run.get("analysis_version") in (2,3,4)}
    if original:
        return original_documents(folder, meta, legacy, projected)
    for n, sections in projected.items():
        layout = runs[n-1].get("element_manifest", {}).get("layout")
        if layout:
            paths = {e["id"]:e["path"] for e in runs[n-1]["evidence"]}
            names = {}
            for i, view in enumerate(layout["views"], 1):
                path = paths[view["evidence_id"]]
                label = "ページ全体" if "-full" in path else "・".join(r["name"] for r in view["regions"][:2])
                names[visible("全体構成 — "+path.split("/")[-1])] = f"全体構成 — {label}（図{i}）"
            for i, (name, aliases, content) in enumerate(sections["layout"]):
                for old, new in names.items():
                    content = content.replace("「"+old+"」", "「"+visible(new)+"」")
                sections["layout"][i] = (names.get(visible(name),name),aliases,content)
    docs, genres = {},{}
    index_rows = ["| ジャンル | 主な分析対象 | 参照素材 |", "|---|---|---|"]
    for genre in GENRES:
        numbers = [n for n in reversed(projected) if projected[n][genre]]
        if not numbers:
            continue
        genres[genre]=numbers
        title=GENRE_LABELS[genre]+" — "+meta["title"]
        latest = runs[numbers[0]-1]
        overview = preview(latest, genre, meta["genre_overrides"].get(latest["run_id"], {}), primary_genre)
        rows = ["| 分析対象 | 観測資料 |", "|---|---|"]
        contents, history = [], []
        name = page_genre_name(folder, genre)
        seen = set()
        for n in numbers:
            run = runs[n-1]
            sections = projected[n][genre]
            label = analysis_label(run)
            rendered = render_sections(sections, n, idx)
            # A separate recording or a different slice of a long page can complement the same genre.
            if run["analysis_version"] == 4:
                keys = {("video", subject) for subject, _, _ in sections}
            else:
                keys = {("image", re.sub(r"-[0-9a-f]{16}(?=\.png$)", "", e["path"])) for e in run["evidence"]}
            archived = keys <= seen
            seen.update(keys)
            if archived:
                history.append(block(f"<details>\n<summary>{visible(label)} — {visible(sections[0][0])}</summary>",
                                     rendered, "</details>"))
                continue
            for i, (subject, _, _) in enumerate(sections, 1):
                rows.append(f"| {link(subject, '#'+item_anchor(n,i))} | {link(label, idx+f'#run-{n}')} |")
            contents.append(rendered)
            targets = " / ".join(link(subject, name+"#"+item_anchor(n,i))
                                 for i, (subject, _, _) in enumerate(sections[:3], 1))
            sample = (link("元動画", run["media"]["path"]) if run["analysis_version"] == 4
                      else link("静止画", run["evidence"][0]["path"]))
            index_rows.append(f"| {link(GENRE_LABELS[genre],name)} | {targets} | {sample} |")
        body = block("# "+visible(title), link("ページ概要",page)+" / "+link("デザイン分析一覧",idx),
                     h("概要",overview,2), "\n".join(rows), *contents,
                     h("過去の分析",block(*history),2) if history else "")+"\n"
        gm={"schema_version":2,"kind":"page-analysis","resource_id":meta["resource_id"],"genre":genre,
            "title":title,"run_ids":[runs[n-1]["run_id"] for n in numbers]}
        docs[page_genre_name(folder,genre)]=md_bytes(gm,body)
    parts = ["# "+visible(meta["title"]), link("ページ概要",page)+" / "+link("サイト一覧","../"+folder.parent.name+"_index.md")]
    if genres:
        parts.append(h("ジャンルと分析対象", "\n".join(index_rows), 2))
        notes = []
        for n in reversed(projected):
            run = runs[n-1]
            temporal = run["analysis_version"] == 4
            m = run["temporal_manifest"] if temporal else run["element_manifest"]
            links = " / ".join(link(GENRE_LABELS[g],page_genre_name(folder,g)+f"#run-{n}") for g,ns in genres.items() if n in ns)
            evidence = (link("元動画",run["media"]["path"])+f"（{run['media']['duration_ms']/1000:.2f}秒）"
                        if temporal else " / ".join(link(f"画像 {i}",e["path"]) for i,e in enumerate(run["evidence"],1)))
            maps = " / ".join(link(d["evidence_id"]+" — 要素配置図",d["path"]) for d in run["derived"] if d["kind"]=="map")
            limits = run_limits(run)
            notes.append(block(f'<a name="run-{n}"></a>', "### "+analysis_label(run),
                               links, evidence, maps,
                               h("検索語",", ".join(visible(k) for k in m.get("keywords",[])),4) if m.get("keywords") else "",
                               h("未観測・限界","\n".join("- "+v for v in limits),4) if limits else ""))
        parts.append(h("分析履歴と確認範囲",block(*notes),2))
    if legacy:
        parts.append(LEGACY+legacy.strip()+"\n\n</details>")
    return block(*parts)+"\n",docs


def original_documents(folder, meta, legacy, projected):
    """Reconstruct the initial genre-v2 presentation for exact validation of unmigrated documents."""
    runs = meta["runs"]
    idx, page = analysis_name(folder), resource_name(folder)
    docs, genres = {},{}
    for genre in GENRES:
        numbers = [n for n in reversed(projected) if projected[n][genre]]
        if not numbers:
            continue
        genres[genre]=numbers
        title=GENRE_LABELS[genre]+" — "+meta["title"]
        recorded=any(runs[n-1].get("analysis_version")==4 for n in numbers)
        overview="静止画または録画の観測に基づく。録画の時間は先頭動画フレーム基準。" if recorded else STATIC_LIMIT
        rows=["| 分析対象 | 根拠 |","|---|---|"]
        contents=[]
        for n in numbers:
            sections=projected[n][genre]
            for i,(name,_,__) in enumerate(sections,1):
                rows.append(f"| {link(name,'#'+item_anchor(n,i))} | {link('Run '+str(n),idx+'#run-'+str(n))} |")
            contents.append(render_sections(sections,n,idx,original=True))
        body=block("# "+visible(title),link("ページ概要",page)+" / "+link("分析Index",idx),
                   h("概要",overview,2),"\n".join(rows),*contents)+"\n"
        gm={"schema_version":2,"kind":"page-analysis","resource_id":meta["resource_id"],"genre":genre,
            "title":title,"run_ids":[runs[n-1]["run_id"] for n in numbers]}
        docs[page_genre_name(folder,genre)]=md_bytes(gm,body)
    parts=["# "+visible(meta["title"]),link("登録資料",page),
           "ジャンルと分析対象から参照できます。素材は既存assets/を使用します。"]
    if genres:
        rows=["| ジャンル | 分析対象 |","|---|---|"]
        for g,ns in genres.items():
            rows.append(f"| {link(GENRE_LABELS[g],page_genre_name(folder,g))} | {sum(len(projected[n][g]) for n in ns)}件 · {len(ns)} Run |")
        parts.append(h("ジャンル別分析","\n".join(rows),2))
        rows=["| Run | 分析ジャンル | 観測素材 |","|---|---|---|"]
        notes=[]
        for n in reversed(projected):
            run=runs[n-1]
            temporal=run.get("analysis_version")==4
            m=run["temporal_manifest"] if temporal else run["element_manifest"]
            links=" / ".join(link(GENRE_LABELS[g],page_genre_name(folder,g)+f"#run-{n}") for g,ns in genres.items() if n in ns)
            evidence=link("元動画",run["media"]["path"])+f" · {run['media']['duration_ms']} ms" if temporal else " / ".join(
                link(e["path"].split("/")[-1],e["path"]) for e in run["evidence"])
            rows.append(f"| {link(str(n),'#run-'+str(n))} | {links} | {evidence} |")
            maps=" / ".join(link(d["evidence_id"]+" — Element Map",d["path"]) for d in run["derived"] if d["kind"]=="map")
            limits=list(dict.fromkeys(([] if temporal else [STATIC_LIMIT])+m["limitations"]))
            notes.append(block(f'<a name="run-{n}"></a>',f"<details>\n<summary>Run {n} — 根拠・制約</summary>",
                               maps,h("検索語",", ".join(visible(k) for k in m.get("keywords",[])),4) if m.get("keywords") else "",
                               h("未観測・限界",bullets(limits),4),"</details>"))
        parts += [h("Run一覧","\n".join(rows),2),h("分析マップ・観測範囲",block(*notes),2)]
    if legacy:
        parts.append(LEGACY+legacy.strip()+"\n\n</details>")
    return block(*parts)+"\n",docs
