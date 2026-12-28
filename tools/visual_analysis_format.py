"""C-format views of canonical observations, not a second evidence store."""
import json
from markdown_format import GENRES, GENRE_LABELS, visible, analysis_name, resource_name, page_genre_name, md_bytes, layout_view_title, layout_group_title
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


def static_sections(run, overrides, primary_genre, *, expand_groups=False, original=False, overviews=None):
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
        view_titles = {}
        for number, view in enumerate(views, 1):
            eid = view["evidence_id"]
            path = paths[eid]
            rows = ["| 番号 | 領域 | 役割 |", "|---:|---|---|"]
            for i, region in enumerate(view["regions"], 1):
                refs[(eid, region["id"])] = f"{i:02d}. {region['name']}"
                rows.append(f"| {i:02d} | {visible(region['name'])} | {LABELS[region['kind']]} |")
            obs = []
            lead = overviews is not None and "layout" not in overviews and eid == primary
            for j, o in enumerate(view["observations"]):
                names = " / ".join(visible(refs[(eid, rid)]) for rid in o["regions"])
                note = link("概要の観測", "#overview") if lead and j == 0 else visible(o["statement"])
                obs.append(f"- **{ASPECTS[o['aspect']]}：** {note}（{names}）")
            map_path=record(run,"layout-map",evidence_id=eid)["path"]
            if lead:
                overviews["layout"] = block(image("領域の配置",map_path), visible(view["observations"][0]["statement"]))
            wire_path=record(run,"wireframe",evidence_id=eid)["path"]
            maps=(h("Layout Map",link("概要の領域図", "#overview") if lead else image("実画像の領域",map_path)) + "\n\n" +
                  h("Wireframe",image("領域の抽象化",wire_path))) if not compact or eid==primary else (
                  link("Layout Map",map_path)+" / "+link("Wireframe",wire_path))
            content = interpretation(block(link("元画像", path),maps,
                h("領域一覧", "\n".join(rows)), h("配置・整列・余白の観測", "\n".join(obs))),
                view["interpretation"], view["application"], view["constraints"], view["limitations"])
            aliases = [r["name"] for r in view["regions"]] + (["Full Page"] if "-full" in path else [])
            old_title = "全体構成 — "+path.split("/")[-1]
            view_titles[eid] = old_title if original else layout_view_title(view, path, number)
            out["layout"].append((view_titles[eid], [*aliases, old_title], content))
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
                content=block(links,"観測・解釈・応用・制約は「"+
                              visible(view_titles[view["evidence_id"]])+"」の同一記述を参照。")
            else:
                content = interpretation(block(links, h("領域間の関係", visible(group["observation"]))),
                                         group["interpretation"], group["application"], group["constraints"])
            if group["element_ids"]:
                content = block(content, "関連する個別要素："+" / ".join(visible(elements[e]) for e in group["element_ids"]))
            title = group["name"] if original else layout_group_title(group,m["elements"])
            out["layout"].append((title, [], content))
    if m.get("responsive"):
        if overviews is not None and "layout" not in overviews:
            overviews["layout"] = block(image("代表画像",m["evidence"][0]["path"]),visible(m["overview"]))
        out["layout"].append(("Desktop・Mobileの配置比較", [], visible(m["responsive"])))
    if overviews is not None and "visual-design" not in overviews:
        eid = next((i for i,path in paths.items() if "-full" not in path), next(iter(paths)))
        context = record(run,"map",evidence_id=eid)["path"]
        overviews["visual-design"] = image("画面と要素の配置",context)
        sources = " / ".join(link(f"元画像 {i}",path) for i,path in enumerate(paths.values(),1))
        overall = block(visible(m["overview"]), sources)
    else:
        overall = block(image("観測画像",m["evidence"][0]["path"]), visible(m["overview"]))
    out["visual-design"].append(("全体的な視覚特徴", [], overall))
    for number, el in enumerate(m["elements"],1):
        genre = primary_genre(el, overrides)
        crops = []
        for region in el["regions"]:
            d = record(run,"crop",element_id=el["id"],evidence_id=region["evidence_id"])
            map_path = record(run,"map",evidence_id=region["evidence_id"])["path"]
            crops.append(block(image(el["name"],d["path"]),link("元画像",d["source_path"])+" の切り抜き / "+link(f"Element Map {number:02d}",map_path)))
        aspects = {}
        lead = overviews is not None and genre not in overviews and not out[genre]
        for j, feature in enumerate(el["features"]):
            if lead and j == 0:
                continue
            aspects.setdefault(feature["aspect"],[]).append(feature["statement"])
        label = {"ui":"Anatomy / 観測した表現","layout":"配置の観測",
                 "effect":"静止画で観測した演出表現","visual-design":"造形・配色・質感の観測"}[genre]
        obs = block(*(h(ASPECT_LABELS[a],bullets(v),4) for a,v in aspects.items()))
        if lead:
            eid = el["regions"][0]["evidence_id"]
            context = record(run,"map",evidence_id=eid)["path"]
            caption = f"**{number:02d} · {visible(el['name'])}**　"+visible(el["features"][0]["statement"])
            overviews[genre] = block(image(el["name"],context),caption)
            aspect = ASPECT_LABELS[el["features"][0]["aspect"]]
            obs = block(link(aspect+"の観測と位置を確認", "#overview"), obs)
        content = interpretation(block(f"要素番号 {number:02d} · "+SCOPE_LABELS[el["scope"]],*crops,h(label,obs)),
                                 el["nuance"],el["application"],el["constraints"],el.get("limitations",[]))
        out[genre].append((el["name"], [], content))
    return out


def temporal_sections(run, overviews=None):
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
        for index, state in enumerate(el["states"]):
            d = frames[state["frame"]]
            detail = block(image(el["name"],d["path"]),visible(state["observation"]))
            if overviews is not None and el["genre"] not in overviews and index == len(el["states"])-1:
                overviews[el["genre"]] = detail
                detail = link("終了時の画面と観測（概要）", "#overview")
            states.append(h(f"{d['ms']} ms / frame {d['frame']}", detail, 4))
        audio = el["audio_observation"]
        sound = h("音声の観測（試聴記録）",block(
            f"{audio['start_ms']}–{audio['end_ms']} ms（試聴区間・厳密な同期計測ではない）",
            visible(audio["statement"]))) if audio is not None else ""
        content = interpretation(block(provenance,h("発火条件・操作記録",trigger),
                                 h("時系列観測（動画先頭フレーム基準）",block(*states)),sound),
                                 el["interpretation"],el["application"],el["constraints"])
        out[el["genre"]].append((el["name"],[],content))
    return out


def sections_for_run(run, overrides, primary_genre, *, expand_groups=False, original=False, overviews=None):
    if run.get("analysis_version") == 4:
        return temporal_sections(run,overviews)
    if run.get("analysis_version") in (2,3):
        return static_sections(run,overrides,primary_genre,expand_groups=expand_groups,original=original,overviews=overviews)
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


def index_samples(run, genre, elements):
    """Follow the same order as static_sections so each target opens its own evidence."""
    if run["analysis_version"] == 4:
        for element in elements:
            yield link("元動画",run["media"]["path"])
        return
    m = run["element_manifest"]
    if genre == "layout":
        layout = m.get("layout") or {}
        for view in layout.get("views", []):
            path = record(run,"layout-map",evidence_id=view["evidence_id"])["path"]
            yield link("領域図",path)
        for group in layout.get("groups", []):
            ids = dict.fromkeys(member["evidence_id"] for member in group["members"])
            yield " / ".join(link(f"領域図 {i}",record(run,"layout-map",evidence_id=eid)["path"])
                             for i,eid in enumerate(ids,1))
        if m.get("responsive"):
            yield link("静止画",m["evidence"][0]["path"])
    if genre == "visual-design":
        path = next((e["path"] for e in m["evidence"] if "-full" not in e["path"]), m["evidence"][0]["path"])
        yield link("代表画像",path)
    for element in elements:
        crop = record(run,"crop",element_id=element["id"],evidence_id=element["regions"][0]["evidence_id"])
        yield link("切り抜き",crop["path"])+" / "+link("元画像",crop["source_path"])


def observation_key(run, genre, elements):
    """Only equivalent evidence and observations can replace a previous entry."""
    if run["analysis_version"] == 4:
        m = run["temporal_manifest"]
        data = [run["media"]["sha256"], m["capture"], m["actions"],
                elements, m["limitations"]]
    else:
        m = run["element_manifest"]
        data = [m["evidence"], m["limitations"], elements]
        if genre == "layout":
            data.extend([m.get("layout"), m.get("responsive")])
        if genre == "visual-design":
            data.append(m["overview"])
    return json.dumps(data, sort_keys=True, ensure_ascii=False)


def project_visual_documents(folder, meta, legacy, primary_genre, *, original=False):
    runs = meta["runs"]
    idx,page = analysis_name(folder),resource_name(folder)
    # The first observation of each genre supplies its overview. Preserve run numbering.
    overviews = None if original else {}
    projected = {}
    for n in range(len(runs), 0, -1):
        run = runs[n-1]
        if run.get("analysis_version") in (2,3,4):
            overrides = meta["genre_overrides"].get(run["run_id"],{})
            projected[n] = sections_for_run(run, overrides, primary_genre, original=original, overviews=overviews)
    projected = dict(reversed(projected.items()))
    if original:
        return original_documents(folder, meta, legacy, projected)
    docs, genres = {},{}
    index_rows = ["| ジャンル | 主な分析対象 | 参照素材 |", "|---|---|---|"]
    for genre in GENRES:
        numbers = [n for n in reversed(projected) if projected[n][genre]]
        if not numbers:
            continue
        genres[genre]=numbers
        title=GENRE_LABELS[genre]+" — "+meta["title"]
        rows = ["| 分析対象 | 観測資料 |", "|---|---|"]
        contents, history = [], []
        name = page_genre_name(folder, genre)
        seen = set()
        for n in numbers:
            run = runs[n-1]
            sections = projected[n][genre]
            label = analysis_label(run)
            overrides = meta["genre_overrides"].get(run["run_id"], {})
            if run["analysis_version"] == 4:
                elements = [e for e in run["temporal_manifest"]["elements"] if e["genre"] == genre]
            else:
                elements = [e for e in run["element_manifest"]["elements"] if primary_genre(e,overrides) == genre]
            if genre == "visual-design" and n == numbers[0] and run["analysis_version"] != 4:
                # Keep the first observation and its stable anchors together above the table.
                overviews[genre] = block(overviews[genre], render_sections(sections, n, idx, {1}))
                rendered = render_sections(sections, n, idx, range(2,len(sections)+1))
            else:
                rendered = render_sections(sections, n, idx)
            key = observation_key(run, genre, elements)
            if key in seen:
                history.append(block(f"<details>\n<summary>{visible(label)} — {visible(sections[0][0])}</summary>",
                                     rendered, "</details>"))
                continue
            seen.add(key)
            for i, (subject, _, _) in enumerate(sections, 1):
                rows.append(f"| {link(subject, '#'+item_anchor(n,i))} | {link(label, idx+f'#run-{n}')} |")
            contents.append(rendered)
            samples = index_samples(run, genre, elements)
            for i, ((subject, _, _), sample) in enumerate(zip(sections[:3], samples), 1):
                target = link(subject, name+"#"+item_anchor(n,i))
                index_rows.append(f"| {link(GENRE_LABELS[genre],name)} | {target} | {sample} |")
        body = block("# "+visible(title), link("ページ概要",page)+" / "+link("デザイン分析一覧",idx),
                     '<a name="overview"></a>', h("概要",overviews[genre],2), "\n".join(rows), *contents,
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
