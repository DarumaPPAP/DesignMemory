"""Bounded viewport traversal and geometric coverage, not semantic completeness."""
import re
import time

VIEWPORTS = ("desktop", "mobile")
DEVICE_ROLES = {"pc": "desktop", "mobile": "mobile"}
MAX_FRAMES = 40
MAX_SECONDS = 120
MAX_FULL_PIXELS = 24_000_000
MAX_FULL_EDGE = 32_767


def require(ok, message):
    if not ok:
        raise ValueError(message)


def valid_role(role):
    return isinstance(role, str) and bool(re.fullmatch(
        r"(desktop|mobile)(?:-scroll-[0-9]{3}|-full)?", role)) and not role.endswith("-scroll-000")


def base_role(role):
    return role.split("-")[0]


def validate_geometry(role, viewport, geometry, size=None):
    require(valid_role(role), "invalid capture role")
    require(isinstance(viewport, dict) and set(viewport)=={"width","height"}
            and all(type(v) is int and v>0 for v in viewport.values()), "capture requires measured viewport")
    require(isinstance(geometry, dict) and set(geometry)=={"y","document_height"}
            and all(type(v) is int for v in geometry.values()), "capture requires measured scroll geometry")
    y,h,vh=geometry["y"],geometry["document_height"],viewport["height"]
    require(h>=vh and 0<=y<=h-vh, "scroll geometry outside document")
    require(y==0 if role in VIEWPORTS or role.endswith("-full") else y>0,
            "top/full capture must start at document top; scroll capture below top")
    if size is not None:
        require(size==(viewport["width"],h if role.endswith("-full") else vh),
                "PNG size differs from CSS capture geometry")


def coverage(assets, geometry, device=None):
    result={}
    for role in ((DEVICE_ROLES[device],) if device is not None else VIEWPORTS):
        shots=[a for a in assets if base_role(a["role"])==role and not a["role"].endswith("-full")]
        if not shots:
            result[role]={"state":"missing","frames":0,"document_height":None,"ranges":[]}
            continue
        dims={(a["viewport"]["width"],a["viewport"]["height"],geometry[a["path"]]["document_height"]) for a in shots}
        height=max(g[2] for g in dims)
        ranges=sorted((geometry[a["path"]]["y"],geometry[a["path"]]["y"]+a["viewport"]["height"]) for a in shots)
        merged=[]
        for start,end in ranges:
            if merged and start<=merged[-1][1]:
                merged[-1][1]=max(merged[-1][1],end)
            else:
                merged.append([start,end])
        complete=len(dims)==1 and any(a["role"]==role for a in shots) and merged==[[0,height]]
        result[role]={"state":"complete" if complete else "partial","frames":len(shots),
                      "document_height":height,"ranges":merged}
    return result


def status_for(assets, report, device=None):
    roles = (DEVICE_ROLES[device],) if device is not None else VIEWPORTS
    return "URL_ONLY" if not assets else ("CAPTURED" if all(report[r]["state"]=="complete" for r in roles) else "PARTIAL")


def resource_status(resource):
    if "latest_capture" in resource:
        paths=set(resource["latest_capture"])
        batch=[a for a in resource["assets"] if a["path"] in paths]
        return status_for(batch,coverage(batch,resource["capture_geometry"],resource.get("device")),resource.get("device"))
    roles={a["role"] for a in resource["assets"]}
    return "CAPTURED" if set((DEVICE_ROLES[resource["device"]],) if "device" in resource else VIEWPORTS)<=roles else ("PARTIAL" if roles else "URL_ONLY")


def measure(page):
    return page.evaluate("""() => {
        const e = document.scrollingElement || document.documentElement;
        return {y: Math.round(e.scrollTop), document_height: Math.max(e.scrollHeight, window.innerHeight),
                width: window.innerWidth, height: window.innerHeight};
    }""")


def settle(page):
    previous=None
    for _ in range(6):
        page.wait_for_timeout(500)
        current=measure(page)
        if current==previous:
            return current
        previous=current
    raise ValueError("scroll geometry did not settle")


class CaptureGeometryChanged(ValueError):
    pass


def traverse(page,role,emit,max_frames=MAX_FRAMES,max_seconds=MAX_SECONDS,*,settle_fn=settle):
    require(role in VIEWPORTS and 1<=max_frames<=MAX_FRAMES,"invalid traversal options")
    started=time.monotonic()
    page.evaluate("window.scrollTo({top: 0, left: 0, behavior: 'instant'})")
    previous=-1
    first=None
    for n in range(max_frames):
        if time.monotonic()-started>=max_seconds:
            raise ValueError("scroll capture time limit")
        current=settle_fn(page)
        if first is None:
            first=current
        elif any(current[k]!=first[k] for k in ("width","height","document_height")):
            raise CaptureGeometryChanged("scroll document geometry changed; restart required")
        y,h,vh=current["y"],current["document_height"],current["height"]
        require(vh>0 and current["width"]>0 and h>=vh,"invalid measured viewport")
        require((n==0 and y==0) or (n>0 and y>previous),"scroll blocked or did not advance")
        if previous>=0:
            require(y<=previous+previous_height,"scroll jumped over content")
        emit(role if n==0 else f"{role}-scroll-{n:03d}",current)
        if measure(page)!=current:
            raise CaptureGeometryChanged("scroll geometry changed during screenshot")
        if y+vh>=h:
            return current
        previous,previous_height=y,vh
        page.evaluate("(y) => window.scrollTo({top: y, left: 0, behavior: 'instant'})",
                      min(h-vh,y+max(1,int(vh*0.8))))
    raise ValueError("scroll capture frame limit; bottom not reached")


def capture_full_after_scroll(page, role, bottom, emit, *, settle_fn=settle):
    """A native full-page screenshot after successful traversal, not a stitched image."""
    require(role in VIEWPORTS, "invalid full-page role")
    require(bottom["y"] + bottom["height"] == bottom["document_height"],
            "full page requires completed traversal")
    page.evaluate("window.scrollTo({top: 0, left: 0, behavior: 'instant'})")
    top = settle_fn(page)
    require(top["y"] == 0, "full page top unreachable")
    if any(top[k] != bottom[k] for k in ("width", "height", "document_height")):
        raise CaptureGeometryChanged("full page geometry changed after traversal")
    w, h = top["width"], top["document_height"]
    require(w > 0 and h > 0, "invalid full-page geometry")
    if h == top["height"]:
        return "viewport-equivalent"
    require(max(w, h) <= MAX_FULL_EDGE and w*h <= MAX_FULL_PIXELS,
            "full page exceeds pixel/edge budget")
    emit(role+"-full", top, True)
    if measure(page) != top:
        raise CaptureGeometryChanged("full page geometry changed during screenshot")
    return "captured"
