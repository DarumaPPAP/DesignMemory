"""Validate title-level distilled design knowledge; page analyses remain the evidence."""
import hashlib
import re
from markdown_format import (read_md, visible, nav_name, resource_name, analysis_file, SLUG,
                             GENRES, GENRE_LABELS as LABELS, page_genre_name)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def genre_name(source, genre):
    return source.name + "_" + genre + ".md"


def knowledge_names(source):
    return {genre_name(source, genre) for genre in GENRES}


def validate_source(source, sd):
    """Validate allowed genre files, stable item IDs and page/Run/image provenance.
    Semantic equivalence and visual quality require human/Agent review.
    """
    names = knowledge_names(source)
    existing = {p.name for p in source.iterdir() if p.name in names}
    _, index = read_md(source / nav_name(source))
    index_links = re.findall(r"\]\(([^)\n]+)\)", index)
    require(all(index_links.count(name) == (1 if name in existing else 0)
                for name in names), "missing, duplicate or stale design knowledge index link")
    used_ids = set()
    used_titles = set()
    cache = {}
    count = 0
    for genre in GENRES:
        filename = genre_name(source, genre)
        if filename not in existing:
            continue
        path = source / filename
        require(path.is_file() and not path.is_symlink(), "invalid design knowledge file")
        meta, body = read_md(path)
        require(set(meta) == {"schema_version","kind","source_id","genre","title","items","assets"}
                and type(meta["schema_version"]) is int and meta["schema_version"] == 2
                and meta["kind"] == "design-knowledge" and meta["source_id"] == sd["id"]
                and meta["genre"] == genre and meta["title"] == sd["title"] + " — " + LABELS[genre]
                and meta["assets"] == [], "invalid design knowledge metadata")
        require(body.startswith("# " + visible(meta["title"]) + "\n"), "invalid design knowledge title")
        items = meta["items"]
        require(isinstance(items,list) and items, "empty design knowledge document")
        parts = re.split(r"(?m)(?=^## )", body)
        require(len(parts) == len(items)+1 and f"]({nav_name(source)})" in parts[0],
                "design knowledge item headings/index mismatch")
        shared_links = {nav_name(source)} | existing
        document_links = set(shared_links)
        for item, section in zip(items,parts[1:]):
            allowed = set(shared_links)
            require(isinstance(item,dict) and set(item)=={"id","name","scope","evidence"},
                    "invalid design knowledge item")
            key,name=item["id"],item["name"]
            require(isinstance(key,str) and SLUG.fullmatch(key) and len(key)<=80
                    and key not in used_ids and text(name) and name not in used_titles,
                    "duplicate/invalid technique ID or name")
            used_ids.add(key)
            used_titles.add(name)
            require(section.splitlines()[0]=="## "+visible(name), "technique heading mismatch")
            labels = ("観測した特徴","抽出した技法（解釈）","応用方法","適用上の注意","根拠")
            if re.search(r"(?m)^### ", section):
                parts_c = re.split(r"(?m)(?=^### )", section)
                require([part.splitlines()[0][4:] for part in parts_c[1:]] == list(labels),
                        "invalid technique section order or headings")
                require(all("\n" in part and part.split("\n",1)[1].strip() for part in parts_c[1:]),
                        "empty technique section")
                require(not re.search(r"(?m)^#{4,6} ", section), "unexpected technique heading depth")
            else:
                markers = ["**"+label+"**" for label in labels]
                require(all(section.count(marker)==1 for marker in markers),
                        "missing or duplicate technique section")
                offsets = [section.index(marker) for marker in markers]
                require(offsets == sorted(offsets), "invalid technique section order")
                for i, marker in enumerate(markers):
                    after = section[offsets[i]+len(marker):offsets[i+1] if i+1<len(markers) else len(section)].strip()
                    require(after, "empty technique section: "+labels[i])
            refs=item["evidence"]
            require(isinstance(refs,list) and refs, "technique needs evidence")
            seen,pages=set(),set()
            section_links=re.findall(r"\]\(([^)\n]+)\)",section)
            representative=False
            for ref in refs:
                require(isinstance(ref,dict) and set(ref)=={"page","resource_id","run_id","path","sha256"},
                        "invalid technique evidence")
                page=ref["page"]
                require(isinstance(page,str) and SLUG.fullmatch(page), "invalid evidence page")
                folder=source/page
                require(folder.is_dir() and not folder.is_symlink(), "missing evidence page")
                if page not in cache:
                    reg, analysis = folder/resource_name(folder), analysis_file(folder)
                    require(reg.is_file() and not reg.is_symlink() and analysis.is_file()
                            and not analysis.is_symlink(), "missing evidence analysis")
                    resource,_=read_md(reg)
                    record,_=read_md(analysis)
                    require(resource.get("source_id")==sd["id"] and record.get("kind")=="analysis"
                            and record.get("resource_id")==resource.get("id"), "evidence ownership mismatch")
                    cache[page]=(resource,record)
                resource,record=cache[page]
                require(ref["resource_id"]==resource["id"], "evidence resource mismatch")
                numbered=next(((n,r) for n,r in enumerate(record["runs"],1) if r["run_id"]==ref["run_id"]),None)
                run=numbered[1] if numbered else None
                require(run is not None and run.get("analysis_version") in (2,3,4),
                        "unknown evidence run")
                rel=ref["path"]
                require(isinstance(rel,str) and re.fullmatch(r"assets/analysis-r[0-9]{2,}-[a-z0-9-]+\.png",rel),
                        "invalid evidence image path")
                derived=next((r for r in run["derived"] if r["path"]==rel),None)
                require(derived is not None and derived["sha256"]==ref["sha256"], "evidence run/hash mismatch")
                image=folder/rel
                require(image.is_file() and not image.is_symlink()
                        and hashlib.sha256(image.read_bytes()).hexdigest()==ref["sha256"],
                        "evidence image hash mismatch")
                pair=(page,rel)
                require(pair not in seen, "duplicate technique evidence")
                seen.add(pair)
                pages.add(page)
                image_link=page+"/"+rel
                analysis_link=page+"/"+analysis_file(folder).name
                n = numbered[0]
                index_links = {analysis_link}
                if record.get("document_format") == "genre-v2":
                    index_links.add(analysis_link+f"#run-{n}")
                require(image_link in section_links and bool(index_links.intersection(section_links)),
                        "missing technique evidence link")
                allowed.update(index_links | {image_link})
                # Optional direct links must resolve to the referenced Run and a real section.
                if record.get("document_format") in ("genre-v1","genre-v2"):
                    from analysis_projection import primary_genre, split_run
                    from visual_analysis_format import sections_for_run, item_anchor
                    from dynamic_analysis import render_run
                    overrides=record.get("genre_overrides",{}).get(run["run_id"],{})
                    if record["document_format"]=="genre-v1":
                        sections=(render_run(run) if run.get("analysis_version")==4
                                  else split_run(run,n,overrides)[0])
                    else:
                        sections=sections_for_run(run,overrides,primary_genre)
                    for g, entries in sections.items():
                        if not entries:
                            continue
                        genre_path=page_genre_name(folder,g)
                        if not (folder/genre_path).is_file():
                            continue
                        prefix=page+"/"+genre_path
                        allowed.add(prefix+f"#run-{n}")
                        if record.get("document_format")=="genre-v2":
                            allowed.update(prefix+"#"+item_anchor(n,i) for i in range(1,len(entries)+1))
                if run.get("analysis_version")==4:
                    clip_link=page+"/"+run["media"]["path"]
                    require(clip_link in section_links,"dynamic technique needs original recording link")
                    allowed.add(clip_link)
                representative |= bool(re.search(r"!\[[^\n]*?\]\("+re.escape(image_link)+r"\)",section))
            require(representative, "technique needs a representative image")
            require(item["scope"]==("cross-page" if len(pages)>1 else "page"),
                    "technique scope does not match evidence pages")
            for link in section_links:
                target = source/link.split("#",1)[0]
                require(link in allowed and target.is_file() and not target.is_symlink(),
                        "unknown/broken design knowledge link: "+link)
            document_links.update(allowed)
            count+=1
        # A document-level overview may reference any of its declared evidence.
        for link in re.findall(r"\]\(([^)\n]+)\)",parts[0]):
            target = source/link.split("#",1)[0]
            require(link in document_links and target.is_file() and not target.is_symlink(),
                    "unknown/broken design knowledge link: "+link)
    return count
