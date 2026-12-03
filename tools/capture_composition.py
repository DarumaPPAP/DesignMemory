"""Bounded composition of actual overlapping viewport captures.

Spatial overview of multiple observations, not a native screenshot or a single
moment. No DOM changes, inpainting, blending, or resizing of source strips.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re

from PIL import Image, ImageChops, ImageStat
from scroll_capture import (DEVICE_ROLES, MAX_FRAMES, MAX_FULL_EDGE, MAX_FULL_PIXELS,
                            base_role, require, validate_geometry)

METHOD = "scroll-stitch-v1"
MAX_BYTES = 20 * 1024 * 1024
BAND = 8


def digest(data):
    return hashlib.sha256(data).hexdigest()


def decode(data, role, viewport, geometry):
    require(0 < len(data) <= MAX_BYTES, "composition PNG byte budget")
    with Image.open(io.BytesIO(data)) as im:
        require(im.format == "PNG", "composition requires PNG")
        require(im.width * im.height <= MAX_FULL_PIXELS and
                max(im.size) <= MAX_FULL_EDGE, "composition PNG pixel/edge budget")
        validate_geometry(role, viewport, geometry, im.size)
        if "A" in im.getbands() or "transparency" in im.info:
            require(im.convert("RGBA").getchannel("A").getextrema() == (255, 255),
                    "transparent composition source")
        return im.convert("RGB")


def seam_score(previous, current, py, cy, cut):
    # Full-width overlap, including side UI; only comparison is downsampled.
    width = min(160, previous.width)
    def band(im, y):
        return im.crop((0, cut-y-BAND, im.width, cut-y+BAND)).resize(
            (width, BAND*2), Image.Resampling.BOX)
    rr, gg, bb = ImageChops.difference(band(previous, py), band(current, cy)).split()
    diff = ImageChops.lighter(ImageChops.lighter(rr, gg), bb)
    fraction = sum(diff.histogram()[33:]) / (width * BAND * 2)
    return ImageStat.Stat(diff).mean[0], fraction


def compose(frames, load, cuts=None):
    """Records contain role, viewport, scroll, sha256; load returns original PNG.
    Reject incompatible overlaps; return RGB canvas and absolute seam positions.
    """
    require(2 <= len(frames) <= MAX_FRAMES, "composition requires 2–40 Details")
    first = frames[0]
    role, viewport = first["role"], first["viewport"]
    w, vh = viewport["width"], viewport["height"]
    h = first["scroll"]["document_height"]
    require(role in DEVICE_ROLES.values() and first["scroll"]["y"] == 0,
            "composition must start at top")
    require(w > 0 and vh > 0 and h > vh and w*h <= MAX_FULL_PIXELS and
            max(w,h) <= MAX_FULL_EDGE, "composition full-page pixel/edge budget")
    require(len({a["role"] for a in frames}) == len(frames) and
            len({a["sha256"] for a in frames}) == len(frames),
            "duplicate composition sources")
    require(cuts is None or (isinstance(cuts,list) and len(cuts)==len(frames)-1
                            and all(type(c) is int for c in cuts)), "invalid composition seams")
    canvas = Image.new("RGB", (w,h))
    previous, py, start, selected = None, -1, 0, []
    for i, frame in enumerate(frames):
        g = frame["scroll"]
        y = g["y"]
        require(frame["viewport"] == viewport and g["document_height"] == h and
                base_role(frame["role"]) == role and not frame["role"].endswith("-full"),
                "mixed composition geometry or device")
        data = load(frame)
        require(digest(data) == frame["sha256"], "composition source hash mismatch")
        current = decode(data, frame["role"], viewport, g)
        if previous is not None:
            require(y > py, "composition sources not in scroll order")
            lo, hi = max(y+BAND, start+1), py+vh-BAND
            require(lo <= hi, "composition overlap missing or too small")
            mid = (lo+hi)//2
            choices = [cuts[i-1]] if cuts is not None else sorted(
                set(range(lo,hi+1,8)) | {mid,hi}, key=lambda n:(abs(n-mid),n))
            valid = []
            for cut in choices:
                require(lo <= cut <= hi, "composition seam outside overlap")
                mean, fraction = seam_score(previous,current,py,y,cut)
                if mean <= 12 and fraction <= 0.12:
                    valid.append((mean,fraction,abs(cut-mid),cut))
            require(valid, "composition overlap visually incompatible")
            cut = min(valid)[-1]
            canvas.paste(previous.crop((0,start-py,w,cut-py)),(0,start))
            selected.append(cut)
            start = cut
        previous, py = current, y
    require(py + vh == h, "composition must reach document bottom")
    canvas.paste(previous.crop((0,start-py,w,vh)),(0,start))
    return canvas, selected


def validate_recipe(recipe):
    require(isinstance(recipe,dict) and set(recipe)=={"method","sources","cuts"}
            and recipe["method"]==METHOD, "invalid composition recipe")
    sources, cuts = recipe["sources"], recipe["cuts"]
    require(isinstance(sources,list) and 2<=len(sources)<=MAX_FRAMES and
            all(isinstance(s,str) and re.fullmatch(r"[0-9a-f]{64}",s) for s in sources)
            and len(set(sources))==len(sources), "invalid composition source hashes")
    require(isinstance(cuts,list) and len(cuts)==len(sources)-1 and
            all(type(c) is int for c in cuts), "invalid composition seams")


def verify_composition(recipe, target, target_data, available, load):
    """Replay the recorded seams and compare decoded pixels, not encoder bytes."""
    validate_recipe(recipe)
    require(target["role"].endswith("-full"), "composition only allowed for Full Page")
    require(all(s in available for s in recipe["sources"]), "composition source missing")
    frames = [available[s] for s in recipe["sources"]]
    require(all(a["viewport"]==target["viewport"] and
                a["scroll"]["document_height"]==target["scroll"]["document_height"] and
                base_role(a["role"])==base_role(target["role"]) for a in frames),
            "composition target geometry mismatch")
    canvas,_ = compose(frames,load,recipe["cuts"])
    actual = decode(target_data,target["role"],target["viewport"],target["scroll"])
    require(canvas.size==actual.size and ImageChops.difference(canvas,actual).getbbox() is None,
            "composition pixels do not match source strips")


def add_composition(manifest, folder, reject_native=None):
    """Add at most one pending full-page candidate; preserve all source PNGs."""
    role = DEVICE_ROLES[manifest["device"]]
    assets = manifest["assets"]
    full = [a for a in assets if a["role"]==role+"-full"]
    require(len(full)<=1, "duplicate native Full Page")
    require(not full or (isinstance(reject_native,str) and reject_native.strip() and
                        "composition" not in full[0]["visual_review"]),
            "native Full Page exists; explicit visual rejection required")
    details = sorted([a for a in assets if not a["role"].endswith("-full")],
                     key=lambda a:a["scroll"]["y"])
    frames = []
    for a in details:
        require(re.fullmatch(r"[^/\\]+\.png",a["path"],re.I) and
                not (folder/a["path"]).is_symlink(), "invalid composition source path")
        review = a["visual_review"]
        require(review["url"]==manifest["url"] and review["state"] in ("pending","normal")
                and "composition" not in review, "invalid composition source review")
        frames.append({**a,"sha256":review["sha256"]})
    canvas,cuts = compose(frames,lambda a:(folder/a["path"]).read_bytes())
    out = io.BytesIO()
    canvas.save(out,format="PNG")
    data=out.getvalue()
    require(len(data)<=MAX_BYTES, "composition PNG byte budget")
    name=role+"-full-stitched.png"
    p=folder/name
    require(not p.is_symlink() and (not p.exists() or p.read_bytes()==data),
            "composition output already exists with different bytes")
    p.write_bytes(data)
    review=details[0]["visual_review"]
    asset={"path":name,"role":role+"-full","captured_at":None,
           "viewport":details[0]["viewport"],"scroll":details[0]["scroll"],
           "visual_review":{"state":"pending","sha256":digest(data),"url":manifest["url"],
                            "cookie":review["cookie"],"overlay":review["overlay"],
                            "note":"Scroll composition; check all seams, repeated fixed UI and content.",
                            "composition":{"method":METHOD,"sources":[a["sha256"] for a in frames],"cuts":cuts}}}
    if full:
        manifest["errors"].append(role+"-full: native visually rejected: "+reject_native.strip())
    manifest["assets"]=[a for a in assets if a not in full]+[asset]
    return asset


def full_page_state(assets, geometry, reviews):
    full=next((a for a in assets if a["role"].endswith("-full")),None)
    if full:
        return "stitched" if "composition" in reviews.get(full["path"],{}) else "native"
    top=next((a for a in assets if a["role"] in DEVICE_ROLES.values()),None)
    if top and geometry.get(top["path"],{}).get("document_height")==top["viewport"]["height"]:
        return "viewport-equivalent"
    return "missing"


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest",type=Path)
    parser.add_argument("--reject-native",help="actual observed reason for rejecting a native PNG")
    args=parser.parse_args()
    manifest=json.loads(args.manifest.read_text(encoding="utf-8"))
    add_composition(manifest,args.manifest.parent,args.reject_native)
    args.manifest.write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
    print(args.manifest)
