"""Read-only readiness and fail-closed geometry checks for browser captures."""
import io
import time
from PIL import Image
from scroll_capture import validate_geometry, CaptureGeometryChanged, MAX_FULL_PIXELS, MAX_FULL_EDGE

VIEWPORT = {"pc": {"width":1440,"height":900}, "mobile":{"width":390,"height":844}}
READY_SECONDS = 30
SAMPLE_MS = 500
STABLE_SAMPLES = 3
INITIAL_GRACE_SECONDS = 2

# Only explicit, non-consenting choices. Never click "OK", "Accept", or a generic close.
SAFE_COOKIE_LABELS = (
    "Reject all", "Reject all cookies", "Decline all", "Necessary only",
    "Only necessary cookies", "Essential cookies only",
    "すべて拒否", "すべてのCookieを拒否", "すべてのクッキーを拒否",
    "必要なCookieのみ", "必須Cookieのみ", "必要なクッキーのみ",
)

# This is a heuristic, not a semantic screenshot approval or a DOM modification.
PROBE = r"""(full) => {
  const root = document.scrollingElement || document.documentElement;
  const vv = window.visualViewport;
  const visible = e => {
    const r=e.getBoundingClientRect(), s=getComputedStyle(e);
    return r.width>0 && r.height>0 && s.visibility!=='hidden' && s.display!=='none' &&
      Number(s.opacity)>0 && (!e.checkVisibility || e.checkVisibility({checkOpacity:true,checkVisibilityCSS:true})) &&
      r.right>0 && r.left<innerWidth && (full || (r.bottom>0 && r.top<innerHeight));
  };
  const cookie = /cookie|クッキー/i;
  const containers = [...document.querySelectorAll('body *')].filter(e => {
    const s=getComputedStyle(e);
    return (['fixed','sticky','absolute'].includes(s.position) ||
      e.matches('dialog[open],[role="dialog"],[aria-modal="true"]')) && visible(e);
  });
  const notices = containers.filter(e => {
    const text=(e.innerText||'').trim();
    return text.length>0 && text.length<=1600 && cookie.test(text) &&
      /同意|使用|利用|設定|拒否|accept|consent|reject|necessary|privacy|privacy policy|使用する/i.test(text) &&
      !!e.querySelector('button,[role="button"],a,input[type="button"],input[type="submit"]');
  });
  const controls=[...new Set(notices.flatMap(e=>[...e.querySelectorAll('button,[role="button"],input[type="button"],input[type="submit"],a')]
      .filter(visible).map(b=>(b.innerText||b.value||b.getAttribute('aria-label')||'').trim()).filter(Boolean)))].slice(0,8);
  const modal=containers.some(e=>visible(e)&&e.matches('dialog[open],[aria-modal="true"]')&&!notices.includes(e));
  const loadingText=/^(now\s+loading[.!… ]*|loading[.!… ]*|読み込み中[.!… ]*|ロード中[.!… ]*)$/i;
  const loader=[...document.querySelectorAll('body *')].some(e=>{
    const label=e.getAttribute('aria-label')||'';
    return (e.getAttribute('aria-busy')==='true' || loadingText.test(label.trim()) ||
      (e.children.length===0 && loadingText.test((e.textContent||'').trim()))) && visible(e);
  });
  const images=[...document.images].filter(e=>visible(e) &&
    (e.currentSrc||e.getAttribute('src')||e.getAttribute('srcset')));
  return {
    ready: document.readyState==='complete',
    fonts: !document.fonts || document.fonts.status==='loaded',
    hasBody: !!document.body && document.body.getBoundingClientRect().height>0 &&
      (!!document.body.innerText.trim() || !!document.body.querySelector('img,video,canvas,svg,main')),
    loader, modal, cookie: notices.length>0, controls,
    pendingImages: images.filter(e=>!e.complete||e.naturalWidth===0).length,
    geometry:{y:Math.round(root.scrollTop),document_height:Math.max(root.scrollHeight,innerHeight),
              width:innerWidth,height:innerHeight},
    documentWidth: Math.max(root.scrollWidth,document.documentElement.scrollWidth),
    clientWidth:document.documentElement.clientWidth,
    scrollX:window.scrollX, visualWidth:vv?vv.width:innerWidth, scale:vv?vv.scale:1
  };
}"""


def context_options(playwright, device):
    # Chromium's Android profile includes UA, screen, touch and mobile layout behavior.
    options = dict(playwright.devices["Pixel 7"]) if device=="mobile" else {}
    options.pop("default_browser_type",None)
    options.update(viewport=dict(VIEWPORT[device]),screen=dict(VIEWPORT[device]),
                   device_scale_factor=1, is_mobile=device=="mobile", has_touch=device=="mobile",
                   service_workers="block")
    return options


def probe(page, full=False):
    return page.evaluate(PROBE,full)


def geometry_issue(state, expected):
    g=state["geometry"]
    if (g["width"],g["height"])!=(expected["width"],expected["height"]):
        return f"viewport mismatch: actual {g['width']}x{g['height']}; expected {expected['width']}x{expected['height']}"
    # Native desktop scrollbars can reduce the visual viewport but not the capture width.
    visual_expected = state.get("clientWidth",expected["width"])
    if abs(state["visualWidth"]-visual_expected)>1 or abs(state["scale"]-1)>0.01:
        return "visual viewport width/scale differs from CSS viewport"
    if state["documentWidth"]>expected["width"] or abs(state["scrollX"])>0.5:
        return f"horizontal overflow: document {state['documentWidth']}px; viewport {expected['width']}px"
    return None


def known_blocker(state):
    if state["cookie"]:
        labels=", ".join(str(x)[:35] for x in state["controls"])[:120]
        return "cookie notice unresolved"+(f" (controls: {labels})" if labels else "")
    if state["modal"]:
        return "modal dialog unresolved; inspect normal UI"
    return None


def reject_cookies(page):
    """Opt-in safe choices only; unique visible control inside a detected consent notice."""
    state=probe(page)
    if not state["cookie"]:
        return False
    candidates=[]
    for label in SAFE_COOKIE_LABELS:
        if label not in state["controls"]:
            continue
        loc=page.get_by_role("button",name=label,exact=True)
        if loc.count()==1 and loc.is_visible() and loc.is_enabled():
            candidates.append(loc)
    if len(candidates)!=1:
        return False
    # Recheck membership on the actual locator, not just elsewhere on the page.
    if not candidates[0].evaluate(r"""e => {
      for(let p=e.parentElement;p&&p!==document.body;p=p.parentElement){
        const s=getComputedStyle(p), t=(p.innerText||'').trim();
        if((['fixed','sticky','absolute'].includes(s.position)||p.matches('dialog[open],[role="dialog"],[aria-modal="true"]')) &&
            t.length<=1600 && /cookie|クッキー/i.test(t)) return true;
      }
      return false;
    }"""):
        return False
    candidates[0].click(timeout=3000)
    return True


def content_issue(page,state,ready_selector=None,loading_selector=None):
    if not state["ready"] or not state["fonts"] or not state["hasBody"] or state["loader"] or state["pendingImages"]:
        return "document/fonts/visible images or loading indicator not ready"
    if ready_selector and not page.locator(ready_selector).first.is_visible():
        return "required content is not visible"
    if loading_selector and any(l.is_visible() for l in page.locator(loading_selector).all()):
        return "specified loading indicator still visible"
    return None


def wait_ready(page, expected, final_url, normalize, *, full=False, initial=False,
               ready_selector=None, loading_selector=None,
               reject=False, timeout=READY_SECONDS):
    """Bounded polling of visible content; does not require networkidle (streaming pages)."""
    started=time.monotonic()
    previous=None
    stable=0
    reason="no readiness samples"
    tried=False
    while time.monotonic()-started<timeout:
        if normalize(page.url)!=final_url:
            raise ValueError("page URL changed during capture")
        state=probe(page,full)
        blocker=known_blocker(state)
        if blocker and state["cookie"] and reject and not tried:
            # A safe control can be rendered after the notice first appears.
            if reject_cookies(page):
                tried=True
                previous=None
                stable=0
                page.wait_for_timeout(SAMPLE_MS)
                continue
        issue=geometry_issue(state,expected)
        readiness=content_issue(page,state,ready_selector,loading_selector)
        if blocker or issue or readiness:
            reason="; ".join(x for x in (blocker,issue,readiness) if x)
        else:
            g=state["geometry"]
            stable=stable+1 if g==previous else 1
            previous=g
            if stable>=STABLE_SAMPLES and (not initial or time.monotonic()-started>=INITIAL_GRACE_SECONDS):
                return g
            reason="waiting for stable geometry"
            page.wait_for_timeout(SAMPLE_MS)
            continue
        previous=None
        stable=0
        page.wait_for_timeout(SAMPLE_MS)
    raise ValueError("capture readiness timeout: "+reason)


def check_after_capture(page, measured, expected, final_url, normalize, *, full=False,
                        ready_selector=None,loading_selector=None):
    if normalize(page.url)!=final_url:
        raise ValueError("page URL changed during capture")
    s=probe(page,full)
    if s["geometry"]!=measured:
        raise CaptureGeometryChanged("page geometry changed during capture")
    issue=geometry_issue(s,expected) or known_blocker(s)
    if issue:
        raise ValueError(issue)
    issue=content_issue(page,s,ready_selector,loading_selector)
    if issue:
        raise ValueError("content became unready during capture: "+issue)


def checked_png(data, role, measured, max_bytes):
    if not 0<len(data)<=max_bytes:
        raise ValueError("PNG exceeds registration size limit or is empty")
    with Image.open(io.BytesIO(data)) as im:
        if im.format!="PNG":
            raise ValueError("capture is not PNG")
        w,h=im.size
        if w*h>MAX_FULL_PIXELS or max(w,h)>MAX_FULL_EDGE:
            raise ValueError("PNG exceeds pixel/edge budget")
        validate_geometry(role, {"width":measured["width"],"height":measured["height"]},
                          {"y":measured["y"],"document_height":measured["document_height"]}, im.size)
        im.verify()
