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

# Cookie-only consent, with privacy-preserving choices preferred.
REJECT_LABELS = ("Reject all", "Reject all cookies", "Decline all",
                 "すべて拒否", "すべてのCookieを拒否", "すべてのクッキーを拒否")
NECESSARY_LABELS = ("Necessary only", "Only necessary cookies", "Essential cookies only",
                    "必要なCookieのみ", "必須Cookieのみ", "必要なクッキーのみ")
ACCEPT_LABELS = ("Accept all", "Accept all cookies", "Accept cookies", "I agree",
                 "同意する", "すべて同意", "すべて許可", "すべてのCookieを許可", "OK")
DISMISS_LABELS = ("Close", "Skip", "Dismiss", "閉じる", "スキップ", "×", "✕")
COOKIE_POLICIES = ("auto", "reject", "reject-or-ok", "manual")
ACCEPT_GRACE_SECONDS = 2

# Reuse the exact same scope predicate for discovery and the actual button.
# Site DOM is untrusted; no DOM modifications, arbitrary scripts or generic OK clicks.
SCOPE = r"""
  const textOf = e => (e.innerText||'').trim();
  const modalLike = e => e.matches('dialog[open],[role="dialog"],[aria-modal="true"]');
  const scope = e => {
    const s=getComputedStyle(e);
    return modalLike(e) || ['fixed','sticky','absolute'].includes(s.position);
  };
  const protectedText = /年齢確認|生年月日|歳以上|利用規約|使用許諾|ログイン|サインイン|会員登録|地域選択|本人確認|支払い|購入手続|CAPTCHA|age verification|date of birth|years old|terms of (use|service)|license agreement|sign in|log in|sign up|register account|select (country|region)|verify (your identity|you are human)|payment|checkout/i;
  const classify = e => {
    const t=textOf(e);
    if (!scope(e) || !t || t.length>1600 || protectedText.test(t) ||
        e.querySelector('input[type="password"],input[type="email"],input[type="date"]')) return null;
    if (/cookie|クッキー/i.test(t) &&
        /同意|使用|利用|設定|拒否|accept|consent|reject|necessary|privacy/i.test(t)) return 'cookie';
    if ((modalLike(e)||getComputedStyle(e).position==='fixed') &&
        /キャンペーン|お知らせ|イベント告知|campaign|announcement|promotion/i.test(t)) return 'promotion';
    return null;
  };
"""
PROBE = r"""(full) => {
  const root = document.scrollingElement || document.documentElement;
  const vv = window.visualViewport;
  const visible = e => {
    const r=e.getBoundingClientRect(), s=getComputedStyle(e);
    return r.width>0 && r.height>0 && s.visibility!=='hidden' && s.display!=='none' &&
      Number(s.opacity)>0 && (!e.checkVisibility || e.checkVisibility({checkOpacity:true,checkVisibilityCSS:true})) &&
      r.right>0 && r.left<innerWidth && (full || (r.bottom>0 && r.top<innerHeight));
  };
""" + SCOPE + r"""
  const containers = [...document.querySelectorAll('body *')].filter(e => scope(e)&&visible(e));
  const noticeControls = (kind) => {
    const notices=containers.filter(e=>classify(e)===kind);
    const controls=[...new Set(notices.flatMap(e=>[...e.querySelectorAll('button,[role="button"],input[type="button"],input[type="submit"],a')]
      .filter(visible).map(b=>(b.innerText||b.value||b.getAttribute('aria-label')||'').trim()).filter(Boolean)))];
    return {present:notices.length>0,controls};
  };
  const cookies=noticeControls('cookie'), promotions=noticeControls('promotion');
  // Informational links are not consent choices. Unknown controls block acknowledgement.
  const cookieChoices=new Set(containers.filter(e=>cookies.present && classify(e)==='cookie').flatMap(e=>
    [...e.querySelectorAll('button,input,select,a,[role="button"],[role="link"],[role="checkbox"],[role="switch"],[role="radio"]')]
      .filter(b=>visible(b) && !(b.matches('a[href]:not([role="button"])') &&
        /^(詳細確認|詳細を見る|プライバシーポリシー|Learn more|Privacy policy)$/i.test(textOf(b))))));
  const modal=containers.some(e=>modalLike(e)&&classify(e)!=='cookie');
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
    loader, modal, cookie:cookies.present, controls:cookies.controls, cookieChoices:cookieChoices.size,
    promotion:promotions.present, promotionControls:promotions.controls,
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
    if state.get("promotion"):
        return "promotion notice unresolved; inspect normal UI"
    if state["modal"]:
        return "modal dialog unresolved; inspect normal UI"
    return None


BUTTON_SCOPE = r"""(e,kind) => {""" + SCOPE + r"""
  // A nested cookie panel must not override an enclosing protected dialog.
  let found=false;
  for(let p=e.parentElement;p&&p!==document.body;p=p.parentElement){
    if (!found || modalLike(p)) {
      if (protectedText.test(textOf(p)) || p.querySelector('input[type="password"],input[type="email"],input[type="date"]')) return false;
      const actual=classify(p);
      if (actual && actual!==kind) return false;
      if (modalLike(p) && actual!==kind) return false;
      if (actual===kind) found=true;
    }
  }
  return found;
}"""


def choose_button(page, labels, kind, controls):
    """Return one actionable scoped button, or no choice; never click a generic link."""
    candidates=[]
    for label in labels:
        if label not in controls:
            continue
        loc=page.get_by_role("button",name=label,exact=True)
        if loc.count()==1 and loc.is_visible() and loc.is_enabled() and loc.evaluate(BUTTON_SCOPE,kind):
            candidates.append(loc)
    return candidates


def cookie_action(page, policy, *, allow_accept=False):
    state=probe(page)
    if policy=="manual" or not state["cookie"]:
        return None
    # Do not fall through to acceptance if a privacy-preserving control was found
    # but is ambiguous, disabled, or cannot be safely scoped.
    controls=state["controls"]
    accept_labels=ACCEPT_LABELS if policy=="auto" else ("OK",)
    for labels,result in ((REJECT_LABELS,"rejected"),(NECESSARY_LABELS,"necessary-only"),
                          (accept_labels,"accepted")):
        if result=="accepted" and (not allow_accept or policy not in ("auto","reject-or-ok")):
            break
        if result=="accepted" and policy=="reject-or-ok" and state["cookieChoices"]!=1:
            break
        if not any(label in controls for label in labels):
            continue
        candidates=choose_button(page,labels,"cookie",controls)
        if len(candidates)!=1:
            return None
        candidates[0].click(timeout=3000)
        return result
    return None


def reject_cookies(page):
    """Compatibility helper: rejection only."""
    return cookie_action(page,"reject") is not None


def dismiss_promotion(page, state):
    candidates=choose_button(page,DISMISS_LABELS,"promotion",state["promotionControls"])
    if len(candidates)!=1:
        return False
    candidates[0].click(timeout=3000)
    return True


class NoticeSession:
    """Per disposable context; existing review values only, no persisted consent storage."""
    def __init__(self, policy="auto"):
        if policy not in COOKIE_POLICIES:
            raise ValueError("invalid cookie policy")
        self.policy=policy
        self.cookie=None
        self.promotion=False
        self.cookie_seen=None

    def resolve(self,page,state):
        if self.policy=="manual":
            return False
        if state["cookie"] and self.cookie is None:
            now=time.monotonic()
            if self.cookie_seen is None:
                self.cookie_seen=now
            result=cookie_action(page,self.policy,
                                 allow_accept=now-self.cookie_seen>=ACCEPT_GRACE_SECONDS)
            if result is not None:
                self.cookie=result
                return True
        elif not state["cookie"]:
            self.cookie_seen=None
            if state.get("promotion") and not self.promotion and dismiss_promotion(page,state):
                self.promotion=True
                return True
        return False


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
               notices=None, timeout=READY_SECONDS):
    """Bounded polling of visible content; does not require networkidle (streaming pages)."""
    started=time.monotonic()
    previous=None
    stable=0
    reason="no readiness samples"
    notices=notices if notices is not None else NoticeSession("manual")
    while time.monotonic()-started<timeout:
        if normalize(page.url)!=final_url:
            raise ValueError("page URL changed during capture")
        state=probe(page,full)
        blocker=known_blocker(state)
        if blocker and state["ready"] and notices.resolve(page,state):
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


# Compare the native Full Page with the actual viewport states captured during
# traversal. This is a coarse *rejection* heuristic, never a visual approval.
# Exclude the outer edges where ordinary fixed UI can legitimately differ.
def full_page_conflicts(data, details):
    """Return inconsistent detail roles; no images/diagnostics are persisted."""
    conflicts=[]
    with Image.open(io.BytesIO(data)) as full_image:
        full=full_image.convert("RGB")
        for role,y,detail_data in details:
            with Image.open(io.BytesIO(detail_data)) as detail_image:
                detail=detail_image.convert("RGB")
                w,h=detail.size
                if w!=full.width or y<0 or y+h>full.height:
                    raise ValueError("full/detail geometry mismatch")
                x0,x1=int(w*0.10),int(w*0.90)
                y0,y1=int(h*0.15),int(h*0.80)
                if x1<=x0 or y1<=y0:
                    raise ValueError("full/detail viewport too small")
                aa=detail.crop((x0,y0,x1,y1)).resize((16,12),Image.Resampling.LANCZOS)
                bb=full.crop((x0,y+y0,x1,y+y1)).resize((16,12),Image.Resampling.LANCZOS)
                scores=[sum(abs(x-z) for x,z in zip(a,b))/3
                        for a,b in zip(aa.getdata(),bb.getdata())]
                # Broad content changes, not a single changed icon or edge.
                if sum(scores)/len(scores)>=25 and sum(s>35 for s in scores)/len(scores)>=0.30:
                    conflicts.append(role)
    return conflicts
