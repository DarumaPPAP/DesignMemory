"""Pixel-grounded element analysis and derived assets; no registration mutations."""
import hashlib
import io
import re
from PIL import Image, ImageChops, ImageDraw

from markdown_format import analysis_file, read_md, visible, GENRES
from visual_layout import validate_layout, layout_recipes, render_layout, render_groups, map_preview, preview_box
from dynamic_analysis import verify as verify_dynamic

ASPECTS = {"layout", "ui", "shape", "color", "texture", "surface", "typography",
           "decoration", "depth", "lighting", "imagery", "composition", "identity"}
SCOPES = {"web-ui", "embedded-game-ui", "illustration", "background", "layout", "overlay"}
DIGEST = re.compile(r"[0-9a-f]{64}")
EVIDENCE = re.compile(r"e[1-9][0-9]*")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
DERIVED = re.compile(r"assets/analysis-r[0-9]{2,}-[a-z0-9-]+\.png")
SCOPE_LABELS = {"web-ui": "Web UI", "embedded-game-ui": "掲載されたゲーム内UI",
                "illustration": "イラスト・映像素材", "background": "背景",
                "layout": "全体構成", "overlay": "案内・オーバーレイ"}
ASPECT_LABELS = {"layout": "配置", "ui": "UI構造", "shape": "形状", "color": "配色",
                 "texture": "質感", "surface": "表面処理", "typography": "文字表現",
                 "decoration": "装飾", "depth": "奥行き・レイヤー", "lighting": "光・影",
                 "imagery": "画像表現", "composition": "構図", "identity": "統一感"}
STATIC_LIMIT = "静止画像のみ。時間変化・操作・内部実装は未観測。"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def texts(value):
    return isinstance(value, list) and all(text(x) for x in value)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def source_images(folder, resource, evidence):
    require(isinstance(evidence, list) and 1 <= len(evidence) <= 8, "1–8 evidence images required")
    assets = {a["path"]: a for a in resource["assets"]}
    result = {}
    used_paths = set()
    for e in evidence:
        require(isinstance(e, dict) and set(e) == {"id", "path", "sha256"}, "invalid evidence record")
        eid, path, digest = e["id"], e["path"], e["sha256"]
        require(isinstance(eid, str) and EVIDENCE.fullmatch(eid) and eid not in result,
                "invalid/duplicate evidence ID")
        require(isinstance(path, str) and path in assets and path.endswith(".png")
                and path not in used_paths, "evidence must be a unique registered PNG")
        p = folder / path
        require(isinstance(digest, str) and DIGEST.fullmatch(digest)
                and assets[path]["sha256"] == digest and p.is_file()
                and not p.is_symlink() and sha(p.read_bytes()) == digest, "evidence hash mismatch")
        with Image.open(p) as im:
            require(im.format == "PNG", "evidence is not PNG")
            im.load()
            image = im.convert("RGB")
        result[eid] = (e, image, assets[path].get("role"))
        used_paths.add(path)
    return result


def validate_manifest(folder, resource, manifest):
    require(isinstance(manifest, dict) and manifest.get("analysis_version") in (2, 3),
            "analysis_version 2 or 3 required")
    require(set(manifest) <= {"analysis_version", "resource_id", "source_commit", "analyst",
            "model", "evidence", "overview", "elements", "responsive", "keywords", "limitations", "layout"},
            "unknown element analysis fields")
    require(manifest.get("resource_id") == resource["id"], "resource mismatch")
    require(isinstance(manifest.get("source_commit"), str)
            and re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", manifest["source_commit"]),
            "full source commit required")
    require(text(manifest.get("analyst")) and (manifest.get("model") is None or text(manifest["model"])),
            "analyst/model invalid")
    images = source_images(folder, resource, manifest.get("evidence"))
    elements = manifest.get("elements")
    require(isinstance(elements, list) and 1 <= len(elements) <= 24, "1–24 elements required")
    require(text(manifest.get("overview")), "visual overview required")
    require(texts(manifest.get("limitations")) and manifest["limitations"], "limitations required")
    require(texts(manifest.get("keywords", [])), "invalid keywords")
    require(manifest.get("responsive") is None or text(manifest["responsive"]), "invalid comparison")
    if manifest.get("responsive"):
        require(not resource.get("device"), "cross-device comparison is not a single-device Run")
        require({"desktop", "mobile"} <= {v[2] for v in images.values()},
                "responsive comparison needs Desktop and Mobile evidence")
    used, names = set(), set()
    for el in elements:
        require(isinstance(el, dict) and set(el) <= {"id", "name", "scope", "regions",
                "features", "nuance", "application", "constraints", "limitations", "genre"}, "invalid element fields")
        require("genre" not in el or (manifest["analysis_version"] == 3 and el["genre"] in GENRES),
                "invalid primary analysis genre")
        key = el.get("id")
        require(isinstance(key, str) and SLUG.fullmatch(key) and len(key) <= 48
                and key not in names, "invalid/duplicate element slug")
        names.add(key)
        require(all(text(el.get(k)) for k in ("name", "nuance", "application", "constraints"))
                and el.get("scope") in SCOPES, "element description/scope incomplete")
        require(texts(el.get("limitations", [])), "invalid element limitations")
        regions = el.get("regions")
        require(isinstance(regions, list) and regions, "element region required")
        seen = set()
        for r in regions:
            require(isinstance(r, dict) and set(r) == {"evidence_id", "box"}
                    and r["evidence_id"] in images and r["evidence_id"] not in seen,
                    "invalid/duplicate element region")
            eid = r["evidence_id"]
            seen.add(eid)
            used.add(eid)
            box = r["box"]
            require(isinstance(box, list) and len(box) == 4 and all(type(x) is int for x in box),
                    "box must be [x0,y0,x1,y1] integer pixels")
            x0, y0, x1, y1 = box
            w, h = images[eid][1].size
            require(0 <= x0 < x1 <= w and 0 <= y0 < y1 <= h and x1-x0 >= 2 and y1-y0 >= 2,
                    "box outside image or too small")
        features = el.get("features")
        require(isinstance(features, list) and features, "observed visual features required")
        for f in features:
            require(isinstance(f, dict) and set(f) == {"aspect", "statement"}
                    and f["aspect"] in ASPECTS and text(f["statement"]), "invalid visual feature")
    require(used == set(images), "unreferenced evidence image")
    if manifest["analysis_version"] == 3:
        validate_layout(manifest.get("layout"), images, elements)
        roles = {v[2] for v in images.values()}
        require(not ({"desktop", "mobile"} <= roles) or text(manifest.get("responsive")),
                "Desktop/Mobile layout comparison required")
    else:
        require("layout" not in manifest, "legacy v2 cannot contain layout")
    return images


# Fixed raster digits, independent of platform fonts.
DIGITS = ("111101101101111", "010110010010111", "111001111100111",
          "111001111001111", "101101111001001", "111100111001111",
          "111100111101111", "111001001001001", "111101111101111", "111101111001111")


def draw_number(draw, x, y, number, scale):
    for i, digit in enumerate(f"{number:02d}"):
        for j, bit in enumerate(DIGITS[int(digit)]):
            if bit == "1":
                xx = x + (i*4 + j%3)*scale
                yy = y + (j//3)*scale
                draw.rectangle((xx, yy, xx+scale-1, yy+scale-1), fill="white")


def png_bytes(image, *, optimize=False):
    out = io.BytesIO()
    image.save(out, format="PNG", optimize=optimize)
    return out.getvalue()


def recipes(manifest, images, run_number, recipe_version=None):
    """Yield deterministic name, provenance and RGB pixel data (crop never modified)."""
    prefix = f"assets/analysis-r{run_number:02d}-"
    elements = manifest["elements"]
    for eid, (e, source, _) in images.items():
        annotated = map_preview(source) if recipe_version==4 else source.copy()
        draw = ImageDraw.Draw(annotated)
        w, h = annotated.size
        scale = (max(3,min(5,w//100)) if min(w,h)>=100 else max(1,min(3,min(w,h)//200))) if recipe_version==4 else max(1, min(3, min(w, h)//200))
        bw, bh = 9*scale, 7*scale
        used_labels = []
        for n, el in enumerate(elements, 1):
            for region in el["regions"]:
                if region["evidence_id"] != eid:
                    continue
                x0,y0,x1,y1 = (preview_box(region["box"],source.size,annotated.size)
                                 if recipe_version==4 else region["box"])
                draw.rectangle((x0,y0,x1-1,y1-1), outline="#ffffff", width=max(1,scale*3))
                draw.rectangle((x0,y0,x1-1,y1-1), outline="#15334d", width=max(1,scale))
                candidates = [(x0,y0-bh), (x0,y0), (x1-bw,y0-bh), (x1-bw,y1),
                              (x0-bw,y0), (x1,y0)]
                chosen = None
                for x,y in candidates:
                    x,y = max(0,min(x,max(0,w-bw))), max(0,min(y,max(0,h-bh)))
                    if not any(x < a+bw and x+bw > a and y < b+bh and y+bh > b
                               for a,b in used_labels):
                        chosen = (x,y)
                        break
                if chosen is None:
                    chosen = (max(0,min(x0,max(0,w-bw))), max(0,min(y0,max(0,h-bh))))
                used_labels.append(chosen)
                x,y = chosen
                draw.rectangle((x,y,x+bw-1,y+bh-1), fill="#15334d", outline="white")
                draw_number(draw,x+scale,y+scale,n,scale)
                path = prefix + f"{n:02d}-{el['id']}-{eid}.png"
                yield {"kind":"crop","path":path,"evidence_id":eid,"element_id":el["id"],
                       "source_path":e["path"],"source_sha256":e["sha256"],"box":region["box"]}, source.crop(tuple(region["box"]))
        yield {"kind":"map","path":prefix+eid+"-map.png","evidence_id":eid,
               "source_path":e["path"],"source_sha256":e["sha256"]}, annotated
    if manifest["analysis_version"] == 3:
        yield from layout_recipes(manifest, images, run_number, recipe_version=recipe_version or 2)


def generate(manifest, images, run_number, recipe_version=None):
    records, writes = [], {}
    for record, image in recipes(manifest, images, run_number, recipe_version):
        data = png_bytes(image,optimize=recipe_version==4)
        record["sha256"] = sha(data)
        records.append(record)
        writes[record["path"]] = data
    return records, writes


def derived_paths(folder, resource):
    """Registration validator: allow only owned, hashed, flat derived files."""
    path = analysis_file(folder)
    if not path.exists() and not path.is_symlink():
        return set()
    require(path.is_file() and not path.is_symlink(), "invalid analysis file")
    data, _ = read_md(path)
    require(data.get("kind") == "analysis" and data.get("resource_id") == resource["id"],
            "analysis ownership mismatch")
    originals = {a["path"]:a["sha256"] for a in resource["assets"]}
    runs = data.get("runs")
    require(isinstance(runs,list) and runs, "invalid analysis runs")
    paths = set()
    recording_owners = {}
    for number,run in enumerate(runs,1):
        require(isinstance(run,dict), "invalid analysis run")
        if run.get("analysis_version")==4:
            require(run.get("recipe_version")==1,"unknown dynamic recipe")
            owned=verify_dynamic(folder,resource,run,number)
            media=run["media"]["path"]
            prior=recording_owners.get(media)
            if prior is None:
                require(media.startswith(f"assets/analysis-r{number:02d}-recording."),"recording owner mismatch")
                recording_owners[media]=run["media"]["sha256"]
            else:
                require(prior==run["media"]["sha256"],"reused recording hash mismatch")
                owned.remove(media)
            require(not owned.intersection(paths) and not owned.intersection(originals),"duplicate dynamic asset")
            paths.update(owned)
            continue
        if run.get("analysis_version") is None:
            require("derived" not in run and "element_manifest" not in run, "legacy run has derived data")
            continue
        require((run.get("analysis_version"), run.get("recipe_version")) in ((2,1),(3,2),(3,3),(3,4)),
                "unknown analysis/recipe version")
        records = run.get("derived")
        require(isinstance(records,list) and records, "missing derived assets")
        for d in records:
            require(isinstance(d,dict) and isinstance(d.get("path"),str)
                    and DERIVED.fullmatch(d["path"]) and d["path"] not in originals
                    and d["path"] not in paths, "invalid/duplicate derived path")
            require(d.get("source_path") in originals
                    and d.get("source_sha256")==originals[d["source_path"]], "derived source mismatch")
            p=folder/d["path"]
            require(p.is_file() and not p.is_symlink() and isinstance(d.get("sha256"),str)
                    and DIGEST.fullmatch(d["sha256"]) and sha(p.read_bytes())==d["sha256"],
                    "derived asset hash mismatch")
            paths.add(d["path"])
    return paths


def verify_run(folder, resource, run, number):
    manifest=run.get("element_manifest")
    images=validate_manifest(folder,resource,manifest)
    records=run["derived"]
    expected=list(recipes(manifest,images,number,run['recipe_version']))
    require(len(records)==len(expected), "derived count mismatch")
    for actual,(recipe,pixels) in zip(records,expected):
        require({k:v for k,v in actual.items() if k!="sha256"}==recipe, "derived recipe mismatch")
        with Image.open(folder/actual["path"]) as image:
            require(image.format=="PNG" and image.size==pixels.size
                    and ImageChops.difference(image.convert("RGB"),pixels).getbbox() is None,
                    "derived pixels differ from source/recipe")


def render_element_run(run, number):
    m=run["element_manifest"]
    records=run["derived"]
    if m["analysis_version"] == 3:
        lines=[f"## 全体・要素別分析（第{number}回）",""]
        layout_lines, refs = render_layout(m, records)
        lines += layout_lines + ["### デザインの全体的な特徴（Visual Identity）","",visible(m["overview"]),""]
        lines += ["### 個別デザイン要素の分析マップ",""]
    else:
        lines=[f"## 要素別分析（第{number}回）","","### 全体プレビュー・分析マップ",""]
    for e in m["evidence"]:
        record=next(d for d in records if d["kind"]=="map" and d["evidence_id"]==e["id"])
        lines += [f"**{visible(e['path'].split('/')[-1])}** · [元画像]({e['path']})","",
                  f"![番号付き分析マップ]({record['path']})",""]
    if m["analysis_version"] == 3:
        lines += ["番号は下の個別要素見出しと対応します。",""]
        lines += render_groups(m, refs)
        lines += ["### 個別デザイン要素の分析（Micro）",""]
    else:
        lines += ["番号は下の要素見出しと対応します。","", "### デザインの全体的な特徴","",
                  visible(m["overview"]),""]
    for n,el in enumerate(m["elements"],1):
        level = "####" if m["analysis_version"] == 3 else "###"
        lines += [f"{level} {n:02d}. {visible(el['name'])}","",SCOPE_LABELS[el["scope"]],""]
        for r in el["regions"]:
            d=next(d for d in records if d["kind"]=="crop" and d["element_id"]==el["id"]
                   and d["evidence_id"]==r["evidence_id"])
            if m["analysis_version"] == 3:
                lines += [f"**{visible(d['source_path'].split('/')[-1])}**",""]
            lines += [f"![{visible(el['name'])}・{r['evidence_id']}]({d['path']})","",
                      f"[元画像]({d['source_path']}) の切り抜き",""]
        lines += ["**観測した表現**",""]
        lines += [f"- **{ASPECT_LABELS[f['aspect']]}：** {visible(f['statement'])}" for f in el["features"]]
        lines += ["","**ニュアンス・解釈（仮説）**","",visible(el["nuance"]),"",
                  "**応用方法**","",visible(el["application"]),"",
                  "**適用上の注意**","",visible(el["constraints"]),""]
        if el.get("limitations"):
            lines += ["**未観測事項**",""]+["- "+visible(s) for s in el["limitations"]]+[""]
    if m["analysis_version"] == 2 and m.get("responsive"):
        lines += ["### Desktop・Mobileの違い","",visible(m["responsive"]),""]
    if m.get("keywords"):
        lines += ["### 検索語（AI分析）","",", ".join(visible(k) for k in m["keywords"]),""]
    lines += ["### 未観測・限界",""]+["- "+visible(s) for s in dict.fromkeys([STATIC_LIMIT,*m["limitations"]])]
    return "\n".join(lines).rstrip()+"\n"


LEGACY = "<details>\n<summary>旧形式の分析記録（比較用）</summary>\n\n"
HISTORY = "<details>\n<summary>過去の要素別分析</summary>\n\n"


def header(title, registration_name):
    return "# "+visible(title)+"\n\n[登録資料]("+registration_name+")\n"


def legacy_body(body, title, registration_name, runs):
    prefix=header(title,registration_name)
    require(body.startswith(prefix), "analysis header mismatch")
    legacy=[r for r in runs if r.get("analysis_version") is None]
    current=[r for r in runs if r.get("analysis_version") in (2,3)]
    if not legacy:
        require(LEGACY not in body, "unexpected legacy block")
        return ""
    if not current:
        return body[len(prefix):].strip()
    require(body.count(LEGACY)==1 and body.rstrip().endswith("</details>"), "legacy block missing")
    return body.split(LEGACY,1)[1].rstrip()[:-len("</details>")].rstrip()


def render_document(title, registration_name, runs, legacy):
    prefix=header(title,registration_name)
    current=[(i,r) for i,r in enumerate(runs,1) if r.get("analysis_version") in (2,3)]
    if not current:
        return prefix.rstrip()+"\n\n"+legacy.strip()+"\n"
    i,r=current[-1]
    body=prefix.rstrip()+"\n\n"+render_element_run(r,i)
    if len(current)>1:
        body += "\n"+HISTORY+"\n\n".join(render_element_run(r,i).rstrip() for i,r in reversed(current[:-1]))+"\n\n</details>\n"
    if legacy:
        body += "\n"+LEGACY+legacy.strip()+"\n\n</details>\n"
    return body
