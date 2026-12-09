"""Identity-checked public navigation, natural input and occlusion diagnostics."""
import json
import re
from urllib.parse import urljoin,urlsplit
from web_explore import locator

IDENTITY = """el => {
  const region=el.closest('header,nav,main,footer,[role="navigation"]');
  return {tag:el.localName,href:el.href||'',region:region?region.localName:'',
    regionId:region?region.id:'',
    label:(el.getAttribute('aria-label')||el.innerText||Array.from(el.querySelectorAll('img')).map(x=>x.alt).join(' ')||'').trim(),
    title:el.getAttribute('title')||'',id:el.id||''};
}"""

def anchor_identity(loc):
    from web_state_graph import digest
    raw=loc.evaluate(IDENTITY)
    return {"tag":raw["tag"],"href":raw["href"],"region":raw["region"],
            "region_hash":digest(raw["regionId"]),"label_hash":digest(raw["label"]),
            "title_hash":digest(raw["title"]),"id_hash":digest(raw["id"])}


def resolve_anchor(page,action):
    identity=action["identity"]
    try:
        loc=locator(page,action)
        if anchor_identity(loc)==identity:
            return loc,"verified_dom_path"
    except Exception:
        pass
    # A fixed read-only JS filter over anchor elements. Match full approved resolved
    # href and the original landmark/name/id/title fingerprint, not destination alone.
    all_links=page.locator("a[href]")
    indexes=all_links.evaluate_all("(els,href)=>els.map((e,i)=>e.href===href?i:-1).filter(i=>i>=0)",identity["href"])
    matches=[]
    for i in indexes:
        loc=all_links.nth(i)
        if anchor_identity(loc)==identity:
            matches.append(loc)
    if len(matches)!=1:
        raise ValueError("identity fallback ambiguous or missing")
    return matches[0],"verified_scoped_href"


def hit_stack(loc):
    return loc.evaluate("""el=>{
      const r=el.getBoundingClientRect();
      const x=r.left+r.width/2,y=r.top+r.height/2;
      const inside=x>=0&&y>=0&&x<innerWidth&&y<innerHeight;
      const describe=e=>{
        const s=getComputedStyle(e),b=e.getBoundingClientRect();
        const safe=v=>String(v||'').replace(/[^a-zA-Z0-9_-]/g,'');
        return {tag:e.localName,id:safe(e.id),
          classes:typeof e.className==='string'?e.className.split(/\\s+/).map(safe):[],
          role:safe(e.getAttribute('role')),position:s.position,zIndex:s.zIndex,
          pointerEvents:s.pointerEvents,opacity:s.opacity,visibility:s.visibility,
          rect:[b.x,b.y,b.width,b.height].map(Math.round)};
      };
      const stack=inside?document.elementsFromPoint(x,y):[];
      const top=stack[0],ancestors=[];
      for(let n=top;n;n=n.parentElement)ancestors.push(describe(n));
      return {target:describe(el),inViewport:inside,
        hitWithin:!!top&&(top===el||el.contains(top)),stack:stack.map(describe),ancestors,
        media:Array.from(document.querySelectorAll('video,audio')).map(m=>({
          tag:m.localName,readyState:m.readyState,networkState:m.networkState,
          paused:m.paused,error:m.error?m.error.code:null}))};
    }""")


def failure_kind(exc):
    msg=str(exc).lower()
    for needle,kind in (("intercepts pointer events","pointer_intercepted"),
                        ("not visible","not_visible"),("not stable","not_stable"),
                        ("outside of the viewport","outside_viewport"),("timeout","timeout")):
        if needle in msg:return kind
    return type(exc).__name__


class InteractionFailure(ValueError):
    def __init__(self,report):
        super().__init__(report.get("failure","interaction failed"))
        self.report=report


def run_interaction(page,action,device,policy):
    from web_state_graph import destination_matches,digest,safe_url
    report={"stage":"locator_resolution","input_sent":False}
    loc=None
    def validate():
        if not policy["fixture"]:
            actual=urljoin(page.url,loc.get_attribute("href") or "")
            if actual!=action["destination"] or not safe_url(actual,policy["hosts"],policy["allowed_urls"]):
                raise ValueError("navigation target changed or not permitted")
            if loc.get_attribute("target") not in (None,"","_self") or loc.get_attribute("download") is not None:
                raise ValueError("popup/download excluded")
            if anchor_identity(loc)!=action["identity"]:
                raise ValueError("anchor identity changed")
    try:
        if policy["fixture"]:
            loc=locator(page,action)
            report["locator_method"]="fixture_path"
        else:
            loc,report["locator_method"]=resolve_anchor(page,action)
        validate()
        report["stage"]="actionability"
        report["before"]=hit_stack(loc)
        # Playwright trial may scroll; it never forces an input through another element.
        if device=="mobile":loc.tap(timeout=3500,trial=True)
        else:loc.click(timeout=3500,trial=True)
        report["after_trial"]=hit_stack(loc)
        report["stage"]="input"
        validate()
        if device=="mobile":loc.tap(timeout=3500)
        else:loc.click(timeout=3500)
        report["input_sent"]=True
        report["stage"]="transition"
        if not policy["fixture"]:
            # The link may trigger delayed navigation; don't evaluate the old document
            # as if it were the destination. Same input is never retried.
            page.wait_for_url(lambda actual:destination_matches(actual,action["destination"],policy),
                              wait_until="domcontentloaded",timeout=15000)
            if not safe_url(page.url,policy["hosts"],policy["allowed_urls"]):
                raise ValueError("out of allowed navigation scope")
        else:
            page.wait_for_timeout(350)
        return report
    except Exception as exc:
        report["failure"]=failure_kind(exc)
        report["reason"]=str(exc).split("\n",1)[0][:180]
        if report["stage"]=="transition" and action.get("destination"):
            actual=urlsplit(page.url)
            expected=urlsplit(action["destination"])
            report["location_at_failure"]={
                "url_hash":digest(page.url),"same_origin":(actual.scheme,actual.netloc)==(expected.scheme,expected.netloc),
                "same_path":actual.path.rstrip("/")==expected.path.rstrip("/"),
                "html_alias_path":actual.path.removesuffix(".html")==expected.path.removesuffix(".html"),
                "query_present":bool(actual.query),"fragment_present":bool(actual.fragment),
                "allowed":safe_url(page.url,policy["hosts"],policy["allowed_urls"])}
        if loc is not None:
            try:report["after_failure"]=hit_stack(loc)
            except Exception:pass
        raise InteractionFailure(report) from exc
