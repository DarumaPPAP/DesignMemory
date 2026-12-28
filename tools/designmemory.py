"""DesignMemory library validation and Web registration. Python 3.10+."""
import argparse
import hashlib
import html
import json
import re
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit
import ipaddress

from PIL import Image
from markdown_format import (read_md, md_bytes, nav_name, resource_name, analysis_name,
                             render_page, render_source, render_web, SLUG,
                             legacy_analysis_name, analysis_file, page_genre_name, GENRES,
                             analysis_navigation, custom_sections, page_order_key, visible)
from visual_elements import derived_paths
from analysis_projection import validate_projection
from design_knowledge import knowledge_names, validate_source
from scroll_capture import valid_role, validate_geometry, coverage, resource_status, status_for, base_role, DEVICE_ROLES
from capture_composition import validate_recipe, verify_composition, full_page_state

DOMAINS = ("web", "game", "graphics", "video")
ROLES = {"desktop", "mobile", "desktop-full"}
MAX_IMAGE = 20 * 1024 * 1024
ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def now():
    return datetime.now(timezone.utc).isoformat()


def timestamp(value):
    require(isinstance(value, str), "timestamp must be an ISO 8601 string")
    require(datetime.fromisoformat(value.replace("Z", "+00:00")).utcoffset() is not None,
            "timestamp must include timezone")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def public_url(value):
    require(isinstance(value, str) and value and not re.search(r"[\s\\\x00-\x1f]", value),
            "invalid URL")
    p = urlsplit(value)
    require(p.scheme.lower() in ("http", "https") and p.hostname and not p.username and not p.password,
            "public HTTP(S) URL without credentials required")
    host = p.hostname.encode("idna").decode("ascii").lower().rstrip(".")
    require("." in host and not host.endswith((".local", ".localhost", ".internal", ".test")),
            "non-public hostname")
    try:
        ipaddress.ip_address(host)
    except ValueError:
        pass
    else:
        raise ValueError("IP literal URLs are not supported")
    require(not re.search(r"(^|&)(access_token|token|api_key|password|session|signature|sig|auth)=",
                          p.query, re.I), "potential credential in URL")
    port = p.port
    require(port is None or 0 < port <= 65535, "invalid port")
    netloc = host if port in (None, 443 if p.scheme.lower() == "https" else 80) else f"{host}:{port}"
    return urlunsplit((p.scheme.lower(), netloc, p.path or "/", p.query, p.fragment))


def origin(url):
    p = urlsplit(public_url(url))
    return urlunsplit((p.scheme, p.netloc, "/", "", ""))


def uuid4(value):
    require(isinstance(value, str) and str(uuid.UUID(value)) == value and uuid.UUID(value).version == 4,
            f"invalid UUID v4: {value}")


def string_list(value):
    return isinstance(value, list) and all(isinstance(x, str) and x.strip() for x in value)


def regular(path):
    require(path.is_file() and not path.is_symlink(), f"not a regular file: {path}")


def directory(path):
    require(path.is_dir() and not path.is_symlink(), f"not a directory: {path}")


def children(path, fixed):
    directory(path)
    require({x.name for x in path.iterdir()} == set(fixed), f"unexpected/missing entries: {path}")


def validate_capture_review(review, digest, url):
    """Check a visual review attestation, not the meaning of pixels."""
    fields={"state", "sha256", "url", "cookie", "overlay", "note"}
    require(isinstance(review, dict) and set(review) in (fields,fields|{"composition"}),
        "capture requires per-image visual_review")
    if "composition" in review:
        validate_recipe(review["composition"])
    require(review["state"] == "normal", "capture is not an approved normal page")
    require(review["sha256"] == digest, "visual review image hash mismatch")
    require(review["url"] == url, "visual review target URL mismatch")
    require(review["cookie"] in ("absent", "rejected", "necessary-only", "closed", "accepted"),
            "cookie notice unresolved")
    require(review["overlay"] in ("absent", "dismissed"), "initial overlay unresolved")
    require(isinstance(review["note"], str) and review["note"].strip(),
            "visual review requires concrete observation")


def validate(root):
    lib = root / "library"
    children(lib, ("library_index.md", "references", "creations", "knowledge"))
    regular(lib / "library_index.md")
    refs = lib / "references"
    children(refs, ("references_index.md", *DOMAINS))
    regular(refs / "references_index.md")
    ids, web_sources, web_pages, hashes = {}, {}, {}, {}
    count = 0

    def record(path, kind):
        nonlocal count
        regular(path)
        d, _ = read_md(path)
        require(type(d.get("schema_version")) is int and d["schema_version"] == 2 and d.get("kind") == kind, f"schema/kind: {path}")
        uid = d.get("id")
        uuid4(uid)
        require(uid not in ids, f"duplicate ID: {uid}")
        ids[uid] = path
        require(isinstance(d.get("title"), str) and d["title"].strip(), f"title: {path}")
        count += 1
        return d

    def leaf(folder, kind, parent=None, web_origin=None, device=None):
        directory(folder)
        require(SLUG.fullmatch(folder.name), f"invalid folder name: {folder}")
        allowed = {resource_name(folder, kind), "assets", legacy_analysis_name(folder, kind)}
        if web_origin:
            allowed |= {analysis_name(folder), *(page_genre_name(folder, g) for g in GENRES)}
        require({x.name for x in folder.iterdir()} <= allowed, f"forbidden resource layout: {folder}")
        d = record(folder / resource_name(folder, kind), kind)
        if parent:
            require(d.get("source_id") == parent, f"wrong source_id: {folder}")
        timestamp(d.get("registered_at"))
        for field in ("categories", "tags", "related_ids"):
            require(string_list(d.get(field, [])), f"invalid {field}: {folder}")
        require(d.get("favorite") is None or type(d["favorite"]) is bool, f"favorite: {folder}")
        if web_origin:
            u = public_url(d.get("source_url"))
            require(d.get("device") == device, f"wrong page device: {folder}")
            require(origin(u) == web_origin and (device, u) not in web_pages, f"wrong/duplicate URL: {folder}")
            web_pages[(device, u)] = folder
            require(isinstance(d.get("page_label"), str) and d["page_label"].strip(), f"page_label: {folder}")
            require(string_list(d.get("capture_notes", [])), f"capture_notes: {folder}")
            require(string_list(d.get("requested_urls", [])), f"requested_urls: {folder}")
        assets = d.get("assets")
        require(isinstance(assets, list), f"assets array: {folder}")
        expected = set()
        for a in assets:
            require(isinstance(a, dict), f"invalid asset: {folder}")
            path = a.get("path")
            require(isinstance(path, str) and re.fullmatch(r"assets/[^/\\]+", path)
                    and path not in ("assets/.", "assets/..") and path == path.lower() and path not in expected, f"asset path: {path}")
            expected.add(path)
            target = folder / path
            regular(target)
            digest = a.get("sha256")
            require(isinstance(digest, str) and re.fullmatch(r"[0-9a-f]{64}", digest)
                    and sha(target.read_bytes()) == digest, f"asset hash mismatch: {target}")
            if a.get("captured_at") is not None:
                timestamp(a["captured_at"])
            hashes.setdefault(digest, []).append(target.relative_to(root).as_posix())
        if web_origin:
            require(all(valid_role(a.get("role")) and base_role(a["role"]) == DEVICE_ROLES[device]
                        for a in assets), f"cross-device asset: {folder}")
            reviews = d.get("capture_reviews", {})
            require(isinstance(reviews, dict), "invalid capture_reviews")
            registered = {a["path"]: a["sha256"] for a in assets}
            for path, review in reviews.items():
                require(path in registered, "visual review refers to an unregistered image")
                validate_capture_review(review, registered[path], d["source_url"])
            geometry = d.get("capture_geometry", {})
            require(isinstance(geometry, dict), "invalid capture geometry metadata")
            by_path = {a["path"]: a for a in assets}
            for path, geometry_record in geometry.items():
                require(path in by_path, "geometry refers to unregistered image")
                asset = by_path[path]
                with Image.open(folder/path) as im:
                    validate_geometry(asset["role"],asset["viewport"],geometry_record,im.size)
            composed = [path for path,review in reviews.items() if "composition" in review]
            if composed:
                available = {a["sha256"]:{**a,"scroll":geometry[a["path"]]} for a in assets
                             if a["path"] in geometry and a["path"] in reviews
                             and not a["role"].endswith("-full")}
                for path in composed:
                    target={**by_path[path],"scroll":geometry[path]}
                    verify_composition(reviews[path]["composition"],target,(folder/path).read_bytes(),
                                       available,lambda a:(folder/a["path"]).read_bytes())
            if "latest_capture" in d:
                latest = d["latest_capture"]
                require(string_list(latest) and len(latest)==len(set(latest))
                        and set(latest)<=set(geometry) and set(latest)<=set(reviews),
                        "invalid latest capture references")
                batch = [by_path[path] for path in latest]
                require(len({a["role"] for a in batch})==len(batch), "duplicate latest capture role")
                require(d.get("scroll_coverage")==coverage(batch,geometry,device), "scroll coverage mismatch")
            expected.update(derived_paths(folder, d))
            validate_projection(folder, d)
        ad = folder / "assets"
        if ad.exists() or ad.is_symlink():
            directory(ad)
            require(expected and {f"assets/{x.name}" for x in ad.iterdir()} == expected,
                    f"unlisted/empty assets: {folder}")
        else:
            require(not expected, f"missing assets: {folder}")
        if not web_origin:
            legacy = folder / legacy_analysis_name(folder, kind)
            if legacy.exists() or legacy.is_symlink():
                regular(legacy)
        if web_origin:
            require(d.get("capture_status") == resource_status(d), f"capture_status: {folder}")
            require(d.get("capture_status") != "URL_ONLY" or d.get("capture_notes"), f"URL-only reason missing: {folder}")
        return d

    def group(parent, domain, device=None):
        directory(parent)
        regular(parent / nav_name(parent))
        for source in sorted(parent.iterdir()):
            if source.name == nav_name(parent):
                continue
            directory(source)
            require(SLUG.fullmatch(source.name), f"invalid source folder: {source}")
            s = record(source / nav_name(source), "source")
            require(s.get("domain") == domain, f"wrong source domain: {source}")
            w = None
            if domain == "web":
                w = origin(s.get("source_url"))
                require(s.get("device") == device, f"wrong source device: {source}")
                require((device, w) not in web_sources, f"duplicate site origin: {source}")
                web_sources[(device, w)] = source
            genre_files = knowledge_names(source) if domain == "web" else set()
            page_records = []
            for page in sorted(source.iterdir()):
                if page.name != nav_name(source) and page.name not in genre_files:
                    record_data = leaf(page, "creation" if domain == "creation" else "reference", s["id"], w, device)
                    page_records.append((page, record_data))
            if domain == "web":
                validate_source(source, s)
                _, index_body = read_md(source/nav_name(source))
                nav_sections = [s for s in custom_sections(index_body, set()) if s.startswith("## ページ別分析\n")]
                expected_nav = analysis_navigation(page_records, original="| Run（取得世代） |" in index_body)
                require(nav_sections == ([expected_nav] if expected_nav else []), "page analysis index mismatch")
                require(not re.search(r"!\[|<img\b", index_body, re.IGNORECASE),
                        "site index must not embed images")
                page_sections = [section for section in custom_sections(index_body, set())
                                 if section.startswith("## 登録ページ一覧\n")]
                require(len(page_sections) == 1, "site index page list missing or duplicated")
                page_links = [row.split(" | ", 1)[0] for row in page_sections[0].splitlines()
                              if row.startswith("| [")]
                expected_links = [f"| [{visible(data['page_label'])}]({page.name}/{resource_name(page)})"
                                  for page, data in sorted(page_records, key=page_order_key)]
                require(page_links == expected_links, "site index page link order mismatch")

    web = refs / "web"
    children(web, ("web_index.md", *DEVICE_ROLES))
    regular(web / "web_index.md")
    for device in DEVICE_ROLES:
        group(web / device, "web", device)
    for domain in DOMAINS:
        if domain != "web":
            group(refs / domain, domain)
    group(lib / "creations", "creation")
    knowledge = lib / "knowledge"
    directory(knowledge)
    regular(knowledge / nav_name(knowledge))
    for doc in sorted(knowledge.iterdir()):
        if doc.name != nav_name(knowledge):
            leaf(doc, "knowledge")
    return {"entries": count, "sources": web_sources, "pages": web_pages, "hashes": hashes}


def slug(text):
    return (re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60].rstrip("-") or "page")


def available(parent, name, identity):
    occupied = {x.name.casefold() for x in parent.iterdir()} if parent.exists() else set()
    for candidate in (name, f"{name}-{sha(identity.encode())[:16]}"):
        if candidate.casefold() not in occupied:
            return parent / candidate
    raise ValueError(f"folder collision: {parent / name}")


def title(value, fallback):
    text = " ".join(value.split()) if isinstance(value, str) else ""
    return (text or fallback)[:300]


def heading(value):
    return re.sub(r"([\\\[\]*_#|()])", r"\\\1", html.escape(value, quote=False))


def register(root, manifest, apply=False, allow_url_only=False):
    state = validate(root)
    m = json.loads(manifest.read_text(encoding="utf-8"))
    requested = public_url(m["requested_url"])
    url = public_url(m["url"])
    site = origin(url)
    assets = m.get("assets", [])
    errors = m.get("errors", [])
    require(isinstance(assets, list) and string_list(errors), "invalid manifest arrays")
    require(assets or (allow_url_only and errors), "no images; explicit URL-only fallback and reason required")
    device = m.get("device")
    require(isinstance(device, str) and device in DEVICE_ROLES, "manifest device must be pc or mobile")
    web = root / "library/references/web" / device
    source = state["sources"].get((device, site))
    if source:
        sd, sb = read_md(source / nav_name(source))
    else:
        source_slug = m.get("source_slug") or slug(urlsplit(site).hostname.split(".")[0])
        require(isinstance(source_slug, str) and SLUG.fullmatch(source_slug), "invalid source_slug")
        source = available(web, source_slug, site)
        sd = {"schema_version": 2, "kind": "source", "id": str(uuid.uuid4()),
              "title": title(m.get("site_title"), urlsplit(site).netloc),
              "domain": "web", "device": device, "source_url": site}
        sb = ""
    page = state["pages"].get((device, url))
    if page:
        d, body = read_md(page / resource_name(page))
        require(page.parent == source, "existing page under unexpected source")
    else:
        p = urlsplit(url)
        path_name = re.sub(r"(?:^|/)index(?:\.html?)?$", "", p.path.strip("/"), flags=re.I)
        path_name = re.sub(r"\.html?$", "", path_name, flags=re.I)
        name = m.get("page_slug") or slug(p.fragment or path_name or "home")
        require(isinstance(name, str) and SLUG.fullmatch(name), "invalid page_slug")
        page = available(source, name, url)
        label = title(m.get("page_label"), page.name.replace("-", " ").title())
        original = title(m.get("page_title"), url)
        d = {"schema_version": 2, "kind": "reference", "id": str(uuid.uuid4()),
             "title": sd["title"] + " — " + label, "source_id": sd["id"],
             "source_url": url, "device": device, "registered_at": now(), "page_label": label,
             "original_title": original, "categories": ["web"], "tags": [],
             "favorite": None, "assets": [], "related_ids": [], "capture_notes": [],
             "requested_urls": []}
        body = ""
    d["requested_urls"] = list(dict.fromkeys(d.get("requested_urls", []) + [requested]))
    d["capture_notes"] = list(dict.fromkeys(d.get("capture_notes", []) + errors))
    for key in ("categories", "tags"):
        values = m.get(key, [])
        require(string_list(values), f"invalid {key}")
        d[key] = list(dict.fromkeys(d.get(key, []) + values))
    if "favorite" in m:
        require(type(m["favorite"]) is bool, "favorite requires explicit boolean")
        d["favorite"] = m["favorite"]
    by_hash = {a["sha256"]: a for a in d["assets"]}
    writes = {}
    new = reused = 0
    roles = set()
    latest = []
    duplicates = []
    inputs = {}
    for a in assets:
        require(isinstance(a, dict) and valid_role(a.get("role")), "invalid capture role")
        role = a["role"]
        require(base_role(role) == DEVICE_ROLES[device], "cross-device capture role")
        require(role not in roles, f"duplicate role: {role}")
        roles.add(role)
        name = a.get("path")
        require(isinstance(name, str) and re.fullmatch(r"[^/\\]+\.png", name, re.I),
                "manifest image must be a PNG in the manifest directory")
        src = manifest.parent / name
        regular(src)
        require(0 < src.stat().st_size <= MAX_IMAGE, f"image too large/empty: {name}")
        with Image.open(src) as im:
            require(im.format == "PNG" and im.width > 0 and im.height > 0, f"invalid PNG: {name}")
            size = im.size
            im.verify()
        data = src.read_bytes()
        digest = sha(data)
        review = a.get("visual_review")
        validate_capture_review(review, digest, url)
        captured = a.get("captured_at")
        if captured is not None:
            timestamp(captured)
        viewport = a.get("viewport")
        require(viewport is None or (isinstance(viewport, dict)
                and all(type(viewport.get(k)) is int and viewport[k] > 0 for k in ("width", "height"))),
                "invalid viewport")
        geometry = a.get("scroll")
        validate_geometry(role,viewport,geometry,size)
        inputs[digest]={**a,"sha256":digest}
        if digest in by_hash:
            previous = by_hash[digest]
            require(previous["role"] == role, "same image bytes registered under a different role")
            require(previous["viewport"] == viewport, "same image has conflicting or unknown viewport")
            stored = d.setdefault("capture_geometry", {})
            require(previous["path"] not in stored or stored[previous["path"]]==geometry,
                    "same image has conflicting scroll geometry")
            stored[previous["path"]] = geometry
            old_review=d.setdefault("capture_reviews", {}).setdefault(previous["path"], review)
            require(old_review.get("composition")==review.get("composition"),
                    "same image has conflicting composition provenance")
            latest.append(previous["path"])
            reused += 1
            continue
        path = f"assets/{role}.png"
        if (page / path).exists() or (page / path) in writes:
            path = f"assets/{role}-{digest[:16]}.png"
        require(not (page / path).exists() and (page / path) not in writes, "asset filename collision")
        entry = {"path": path, "sha256": digest, "captured_at": captured, "role": role, "viewport": viewport}
        d["assets"].append(entry)
        d.setdefault("capture_reviews", {})[path] = review
        d.setdefault("capture_geometry", {})[path] = geometry
        latest.append(path)
        by_hash[digest] = entry
        writes[page / path] = data
        new += 1
        if digest in state["hashes"]:
            duplicates.append({"sha256": digest, "existing": state["hashes"][digest]})
    for a in inputs.values():
        recipe=a["visual_review"].get("composition")
        if recipe is not None:
            detail_inputs={key:record for key,record in inputs.items()
                           if not record["role"].endswith("-full")}
            require(set(recipe["sources"])==set(detail_inputs),"composition sources must be the current Detail set")
            verify_composition(recipe,a,(manifest.parent/a["path"]).read_bytes(),detail_inputs,
                               lambda record:(manifest.parent/record["path"]).read_bytes())
    d.setdefault("capture_geometry", {})
    d["latest_capture"] = latest
    batch = [a for a in d["assets"] if a["path"] in latest]
    report = coverage(batch,d["capture_geometry"],device)
    d["scroll_coverage"] = report
    d["capture_status"] = status_for(batch,report,device)
    pages = [(p, read_md(p / resource_name(p))[0]) for p in state["pages"].values()
             if p.parent == source and p != page] + [(page, d)]
    sources = [(p, read_md(p / nav_name(p))[0],
                sum(q.parent == p for q in state["pages"].values()))
               for p in state["sources"].values() if p != source and p.parent == web] + [(source, sd, len(pages))]
    writes[source / nav_name(source)] = md_bytes(sd, render_source(sd, source, pages, sb))
    writes[page / resource_name(page)] = md_bytes(d, render_page(d, page, body))
    writes[web / nav_name(web)] = render_web(sources, device).encode("utf-8")
    writes = {p: data for p, data in writes.items() if not p.exists() or p.read_bytes() != data}
    status = d["capture_status"]
    if apply and writes:
        originals = {p: p.read_bytes() if p.exists() else None for p in writes}
        created_dirs = set()
        try:
            for p, data in writes.items():
                for parent in p.parents:
                    if parent.exists():
                        break
                    created_dirs.add(parent)
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(data)
            validate(root)
        except Exception:
            for p, data in originals.items():
                if data is None:
                    p.unlink(missing_ok=True)
                else:
                    p.write_bytes(data)
            for folder in sorted(created_dirs, key=lambda p: len(p.parts), reverse=True):
                if folder.exists():
                    folder.rmdir()
            raise
    return {"status": status, "applied": apply, "changed": [p.relative_to(root).as_posix() for p in writes],
            "url": url, "device": device, "resource_id": d["id"], "path": page.relative_to(root).as_posix(),
            "roles": sorted(roles), "new_assets": new, "reused_assets": reused,
            "cross_resource_duplicates": duplicates, "errors": errors, "scroll_coverage": report,
            "full_page": full_page_state(batch,d["capture_geometry"],d.get("capture_reviews",{}))}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    web = sub.add_parser("register-web")
    web.add_argument("--manifest", type=Path, required=True)
    web.add_argument("--apply", action="store_true")
    web.add_argument("--allow-url-only", action="store_true")
    a = parser.parse_args()
    try:
        if a.command == "validate":
            result = validate(a.root.resolve())
            result = {"status": "PASS", "entries": result["entries"]}
        else:
            result = register(a.root.resolve(), a.manifest.resolve(), a.apply, a.allow_url_only)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except Exception as e:
        print(json.dumps({"status": "FAILED", "error": str(e)}, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
