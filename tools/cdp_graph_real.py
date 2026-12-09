"""Read-only public site graph smoke; fixed allowlist, no arbitrary URL input."""
import argparse
import json
import re
import time
from pathlib import Path
from urllib.parse import urlsplit, urljoin

from playwright.sync_api import sync_playwright
from capture_web import public_network
from capture_quality import (VIEWPORT, NoticeSession, wait_ready, choose_button,
                             REJECT_LABELS, NECESSARY_LABELS, ACCEPT_LABELS, ACCEPT_GRACE_SECONDS)
from designmemory import public_url
from web_state_graph import run_graph, safe_url

SITES={
 "gakuen":("https://gakuen.idolmaster-official.jp/",{"gakuen.idolmaster-official.jp"},{ "","/system","/idol","/media","/introduction"}),
 "bluearchive":("https://bluearchive.jp/",{"bluearchive.jp","www.bluearchive.jp"},{"","/news","/help"}),
 "wutheringwaves":("https://wutheringwaves.kurogames.com/jp/main",{"wutheringwaves.kurogames.com"},
    {"/jp/main","/jp/main/news","/m/jp/main","/m/jp/main/news"} |
    {base+"#"+section for base in ("/jp/main","/m/jp/main")
     for section in ("main","news","resonators","lore","regions")}),
 "zenless":("https://zenless.hoyoverse.com/ja-jp/main",{"zenless.hoyoverse.com"},{"/ja-jp/main","/m/ja-jp/main"}),
}
BENCHMARKS={
 "fullpage-demo":("https://alvarotrigo.com/fullPage/examples/default.html",{
     "https://cdn.jsdelivr.net/npm/fullpage.js/dist/fullpage.min.css":"stylesheet",
     "https://cdn.jsdelivr.net/npm/fullpage.js/dist/fullpage.min.js":"script"}),
 "three-animation":("https://threejs.org/examples/webgl_animation_keyframes.html",{}),
 "swiper-css-mode":("https://swiperjs.com/demos/145-css-mode/core",{
     "https://cdn.jsdelivr.net/npm/swiper@14.0.1/swiper-bundle.min.css":"stylesheet",
     "https://cdn.jsdelivr.net/npm/swiper@14.0.1/swiper-bundle.min.js":"script"}),
 "vue-router-docs":("https://router.vuejs.org/guide/essentials/navigation",{
     "https://posva-sponsors.pages.dev/logos/coderabbitai-light.svg":"image",
     "https://posva-sponsors.pages.dev/logos/controla-light.png":"image",
     "https://posva-sponsors.pages.dev/logos/sendcloud-light.svg":"image"}),
 "mdn-scroll-snap":("https://mdn.github.io/css-examples/scroll-snap/mandatory-proximity.html",{}),
 "three-geometry":("https://threejs.org/examples/webgl_geometry_shapes.html",{}),
 "apg-tabs":("https://www.w3.org/WAI/ARIA/apg/patterns/tabs/examples/tabs-manual/",{}),
 "apg-disclosure":("https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-card/",{}),
 "uswds-accordion":("https://designsystem.digital.gov/components/accordion/",{}),
 "govuk-accordion":("https://design-system.service.gov.uk/components/accordion/default/",{}),
}
BENCHMARK_NAVIGATION={
 "vue-router-docs":{"/guide/advanced/composition-api","/guide/advanced/navigation-failures"},
}
BENCHMARK_DESTINATION_ALIASES={
    "vue-router-docs":{
        "https://router.vuejs.org/guide/advanced/composition-api.html":
            "https://router.vuejs.org/guide/advanced/composition-api",
        "https://router.vuejs.org/guide/advanced/navigation-failures.html":
            "https://router.vuejs.org/guide/advanced/navigation-failures",
    },
}

class GraphNoticeSession(NoticeSession):
    """Reuse the existing scoped cookie controls in a disposable context.

    Prefer rejection/necessary-only. Only an exact, uniquely scoped cookie
    button may be accepted after the existing grace period in auto mode.
    Never accept an age gate, terms, login or arbitrary generic OK.
    """
    def resolve(self,page,state):
        if self.policy=="manual" or not state["cookie"] or self.cookie is not None:
            return super().resolve(page,state)
        now=time.monotonic()
        if self.cookie_seen is None:
            self.cookie_seen=now
        controls=state["controls"]
        for labels,result in ((REJECT_LABELS+("Reject All",),"rejected"),
                              (NECESSARY_LABELS,"necessary-only"),
                              (ACCEPT_LABELS+("確認",),"accepted")):
            if result=="accepted" and (self.policy!="auto" or now-self.cookie_seen<ACCEPT_GRACE_SECONDS):
                break
            if not any(label in controls for label in labels):
                continue
            candidates=choose_button(page,labels,"cookie",controls)
            if len(candidates)!=1:
                return False
            candidates[0].click(timeout=3000)
            self.cookie=result
            return True
        return False


def safe_location_summary(url,hosts):
    """Never emit query values, arbitrary external paths or credentials."""
    from web_state_graph import digest
    try:
        p=urlsplit(url)
        return {"scheme":p.scheme,"host":p.hostname if p.hostname in hosts else None,
                "path":p.path if p.hostname in hosts and re.fullmatch(r"/[A-Za-z0-9/_-]*",p.path) else None,
                "query_present":bool(p.query),"fragment_present":bool(p.fragment),
                "url_hash":digest(url)}
    except ValueError:
        return {"url_hash":digest(url),"invalid":True}


def close_observed_gakuen_promotion(page):
    """Only the observed public character announcement and its ordinary CLOSE link."""
    modal=page.locator(".modal__inner.js-show")
    if modal.count()==0:
        return False
    if modal.count()!=1 or not modal.is_visible():
        raise ValueError("unclassified active modal")
    # No generic backdrop click; do not touch forms, access controls or consent.
    if modal.locator("form,input,select,textarea").count():
        raise ValueError("modal contains form controls")
    img=modal.locator("#modal_box > a.modal__img > img")
    close=modal.locator("a.modal__close.js-modal-close")
    if img.count()!=1 or close.count()!=1 or not close.is_visible():
        raise ValueError("unclassified promotion controls")
    alt=img.get_attribute("alt") or ""
    src=urlsplit(urljoin(page.url,img.get_attribute("src") or ""))
    if ("プロデュース開始" not in alt
            or src.scheme!="https" or src.netloc!="gakuen.idolmaster-official.jp"
            or not src.path.startswith("/assets/img/top/modal/")):
        raise ValueError("unclassified modal content")
    if close.inner_text().strip()!="CLOSE" or close.get_attribute("target") not in (None,"","_self") or close.get_attribute("download") is not None:
        raise ValueError("unclassified close action")
    href=urljoin(page.url,close.get_attribute("href") or "")
    if href.rstrip("#").rstrip("/")!=page.url.rstrip("#").rstrip("/"):
        raise ValueError("close action would navigate away")
    # Standard Playwright actionability; no DOM mutation, no force click.
    close.click(timeout=3500)
    modal.wait_for(state="hidden",timeout=3500)
    return True


def forward_benchmark_request(route, blocked, redirect_observations=None):
    """Fulfill a reviewed-origin request without following arbitrary redirects."""
    response=route.fetch(max_redirects=0,max_retries=0,timeout=15000)
    try:
        if 300<=response.status<400:
            blocked["redirect"]+=1
            if redirect_observations is not None:
                requested=route.request.url
                location=response.headers.get("location")
                target=urljoin(requested,location) if location else None
                hosts={urlsplit(requested).hostname}
                redirect_observations.append({"status":response.status,
                                              "source":safe_location_summary(requested,hosts),
                                              "destination":safe_location_summary(target,hosts) if target else None})
            route.abort()
        else:
            route.fulfill(response=response)
    finally:
        response.dispose()


def run(site,device,diagnose=False,variant="fixed-media",max_seconds=None,active_motion=False,expanded_scan=False,
        anchor_only=False,wide_mobile=False):
    strict=site in BENCHMARKS
    assets={}
    aliases=BENCHMARK_DESTINATION_ALIASES.get(site,{})
    if strict:
        url,assets=BENCHMARKS[site]
        entry=urlsplit(url)
        hosts={entry.hostname}
        paths=({entry.path.rstrip("/")}|BENCHMARK_NAVIGATION.get(site,set())|
              {urlsplit(alias).path for alias in aliases})
        expanded_scan=True
    else:
        url,hosts,paths=SITES[site]
    if site=="zenless" and device=="mobile":url="https://zenless.hoyoverse.com/m/ja-jp/main"
    if site=="wutheringwaves" and device=="mobile":url="https://wutheringwaves.kurogames.com/m/jp/main"
    policy={"fixture":False,"hosts":hosts,"paths":paths,
            "semantic_replay":variant!="baseline","interaction_gate":variant!="baseline",
            "destination_aliases":aliases,
            "volatile_href_ids":(),
            "probe_fixed_viewport":expanded_scan,
            "gakuen_rotating_footer":site=="gakuen" and variant!="baseline"}
    ui_locked=set()
    public_ui=site in ("apg-tabs","apg-disclosure","uswds-accordion","govuk-accordion")
    if wide_mobile and (not public_ui or device!="mobile"):
        raise ValueError("wide mobile is limited to reviewed public UI comparisons on mobile")
    viewport={"width":430,"height":932} if wide_mobile else VIEWPORT[device]
    if public_ui:
        policy["safe_ui"]=not anchor_only
        policy["ui_network_guard"]=lambda page:ui_locked.add(page.context)
        policy["viewport"]=viewport
        expanded_scan=False
    policy["visual_motion"]=site in ("three-geometry","three-animation") and not anchor_only
    policy["scroll_navigation"]=(site=="wutheringwaves" and variant!="baseline") or policy["visual_motion"]
    policy["scan_after_graph"]=site=="vue-router-docs"
    promotion={"closed":0}
    notices_log=[]
    locations=[]
    redirects=[]
    readiness_log=[]
    blocked={"non_public_or_unsafe":0,"navigation":0,"non_read":0,"websocket":0,"media":0,
             "external_host":0,"redirect":0,"ui_network_locked":0}
    media={"allowed":0,"request_budget_blocked":0,"origins":[]}
    with sync_playwright() as p:
        browser=p.chromium.launch()
        try:
            def configure(context):
                checked={}
                def route(r):
                    req=r.request
                    try:
                        if context in ui_locked:
                            blocked["ui_network_locked"]+=1
                            r.abort()
                            return
                        if req.method not in ("GET","HEAD"):
                            blocked["non_read"]+=1
                            r.abort()
                            return
                        u=urlsplit(req.url)
                        if req.is_navigation_request() and not safe_url(req.url,hosts,paths):
                            blocked["navigation"]+=1
                            r.abort()
                            return
                        if strict and u.hostname not in hosts and assets.get(req.url)!=req.resource_type:
                            blocked["external_host"]+=1
                            r.abort()
                            return
                        if u.scheme!="https" or u.username or u.password or u.port not in (None,443):
                            raise ValueError("unsafe request")
                        if req.resource_type=="media" and variant!="fixed-media":
                            blocked["media"]+=1
                            r.abort()
                            return
                        if u.netloc not in checked:
                            public_network(req.url)
                            checked[u.netloc]=True
                        if req.resource_type=="media":
                            # Normal media loading; same public HTTPS guard as other resources.
                            # No application-imposed request count cap.
                            media["allowed"]+=1
                            if u.hostname not in media["origins"]:
                                media["origins"].append(u.hostname)
                        if strict:
                            # Playwright can continue a redirected request without
                            # re-entering this handler. Resolve zero hops and fail
                            # closed instead of allowing an unreviewed destination.
                            forward_benchmark_request(r,blocked,redirects)
                        else:
                            r.continue_()
                    except Exception:
                        blocked["non_public_or_unsafe"]+=1
                        r.abort()
                context.route("**/*",route)
                def ws(route):
                    blocked["websocket"]+=1
                    route.close()
                context.route_web_socket("**/*",ws)
                context.on("close",lambda _:ui_locked.discard(context))
                # A separate page should not execute arbitrary actions.
            def ready(page):
                if not safe_url(page.url,hosts,paths):
                    locations.append(safe_location_summary(page.url,hosts))
                    raise ValueError("URL outside scope")
                # Existing AGENTS/Capture rule permits scoped cookie-only auto
                # consent in disposable public contexts, with rejection first.
                notices=GraphNoticeSession("auto" if site in ("zenless","wutheringwaves") else "reject")
                try:
                    if expanded_scan:
                        from web_graph_readiness import wait_exploration_ready, ExplorationReadinessTimeout
                        try:
                            observation=wait_exploration_ready(page,viewport,public_url(page.url),
                                                              public_url,notices=notices,timeout=8,
                                                              batch=(site=="three-animation"))
                        except ExplorationReadinessTimeout as exc:
                            readiness_log.append({"url":safe_location_summary(page.url,hosts),
                                                  "status":"timeout","samples":exc.readiness_samples,
                                                  "geometry_stable":None,"capture_approved":False})
                            raise
                        readiness_log.append({"url":safe_location_summary(page.url,hosts),
                                              "status":"eligible",**observation})
                    else:
                        wait_ready(page,viewport,public_url(page.url),public_url,
                                   notices=notices,timeout=8)
                finally:
                    notices_log.append({"policy":notices.policy,"cookie":notices.cookie,
                                        "url":safe_location_summary(page.url,hosts)})
                if site=="gakuen" and variant!="baseline" and close_observed_gakuen_promotion(page):
                    promotion["closed"]+=1
                    wait_ready(page,VIEWPORT[device],public_url(page.url),public_url,
                               notices=notices,timeout=8)
            if diagnose:
                from cdp_graph_diagnostics import run_diagnostic
                g=run_diagnostic(browser,p,device,url,policy,configure,ready)
                g["site"]=site
                g["blocked_requests"]=blocked
                return g
            g=run_graph(browser,p,device,url,policy,configure,ready,
                        max_seconds=max_seconds,active_motion=active_motion,expanded_scan=expanded_scan)
        finally:
            browser.close()
    g["site"]=site
    g["benchmark_policy"]="entry origin and reviewed exact resource URLs; redirects refused" if strict else "known-site regression"
    g["variant"]=variant
    g["anchor_only"]=anchor_only
    g["viewport"]=viewport
    g["blocked_requests"]=blocked
    g["media"]=media
    g["promotion"]=promotion
    g["notice_observations"]=notices_log
    g["out_of_scope_locations"]=locations
    g["refused_redirect_observations"]=redirects
    g["exploration_readiness"]=readiness_log
    g["limitations"]=["reviewed non-link UI and allowlisted anchors" if policy.get("safe_ui")
                      else "allowlisted public navigation anchors",
                      "passive animation event windows; optional active hover/scroll samples; no official recordings; media policy="+variant,
                      "no general Recall ground truth; readiness heuristic not visual approval",
                      "DNS guard is not a network sandbox; CI isolated context, fixed sites",
                      "all discovered permitted paths retained; explicit test deadline if provided"]
    g["status"]="BLOCKED" if g["initial_error"] else (
        "OBSERVED" if any(e["to"] and e["from"]!=e["to"] for e in g["edges"]) else "INCONCLUSIVE")
    return g

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--site",choices=tuple(SITES)+tuple(BENCHMARKS),required=True)
    p.add_argument("--device",choices=("pc","mobile"),required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--diagnose",action="store_true")
    p.add_argument("--variant",choices=("baseline","fixed-blocked","fixed-media"),default="fixed-media",
                   help="legacy baseline/blocked are explicit comparison modes only")
    p.add_argument("--max-seconds",type=float,default=None,help="optional experiment deadline; no default")
    p.add_argument("--active-motion",action="store_true",help="probe authorized hover and one viewport scroll per graph state after navigation")
    p.add_argument("--expanded-scan",action="store_true",help="scan the root document and non-navigation hover candidates")
    p.add_argument("--anchor-only",action="store_true",help="comparable link-only control on public UI benchmark pages")
    p.add_argument("--wide-mobile",action="store_true",help="additional 430×932 public UI comparison, same readiness criteria")
    a=p.parse_args()
    a.output.mkdir(parents=True,exist_ok=False)
    try:
        g=run(a.site,a.device,a.diagnose,a.variant,a.max_seconds,a.active_motion,a.expanded_scan,a.anchor_only,a.wide_mobile)
    except Exception as exc:
        g={"site":a.site,"device":a.device,"status":"BLOCKED","initial_error":type(exc).__name__+": "+str(exc)[:180],"nodes":[],"edges":[]}
    if a.diagnose:
        (a.output/"diagnostics.json").write_text(json.dumps(g,ensure_ascii=False,indent=2),encoding="utf-8")
        print(json.dumps({"diagnostics":g},ensure_ascii=False))
        raise SystemExit(0)
    (a.output/"graph.json").write_text(json.dumps(g,ensure_ascii=False,indent=2),encoding="utf-8")
    from web_graph_discovery import write_log
    g.setdefault("device",a.device)
    write_log(g,a.output)
    scan=g.get("expanded_scan") or {}
    print(json.dumps({"site":a.site,"device":a.device,"status":g["status"],
                      "expanded_scan":{"status":scan.get("status"),"reason":scan.get("reason"),
                         "scroll_status":scan.get("scroll_status"),"coverage_complete":scan.get("coverage_complete"),
                         "document_scroll_complete":scan.get("document_scroll_complete"),
                         "observed_scope_drained":scan.get("observed_scope_drained"),
                         "scroll_surfaces":[{"axis":s["target"]["axis"],"status":s["status"],"gestures":len(s["gestures"])}
                                             for s in scan.get("scroll_surfaces",[])],
                         "unexpanded_scroll_surfaces":len(scan.get("unexpanded_scroll_surfaces",[])),
                         "unexplored_surface_types":scan.get("unexplored_surface_types",[]),
                         "viewports":len(scan.get("viewports",[])),"candidates":len(scan.get("candidates",[])),
                         "hover_counts":{s:sum(p["status"]==s for p in scan.get("hover_probes",[])) for s in ("observed","no_change_observed","unverified")},
                         "newly_visible":sum(len(p.get("newly_visible_candidates",[])) for p in scan.get("hover_probes",[])),
                         "nested_hover_counts":{s:sum(p["status"]==s for p in scan.get("nested_hover_probes",[])) for s in ("observed","no_change_observed","unverified")},
                         "unexpanded_nested_hover":len(scan.get("unexpanded_nested_hover",[])),
                         "unexpanded_hover":len(scan.get("unexpanded_hover",[])),
                         "source":scan.get("source"),"event_start_index":scan.get("event_start_index"),
                         "fixed_viewport_probes":scan.get("fixed_viewport_probes",[]),
                         "elapsed_seconds":scan.get("elapsed_seconds")},
                      "discovery_count":len(g.get("discoveries",[])),
                      "motion_probes":[{"from":p["from"],"action":p["action"]["action"],
                          "status":p["status"],"reason":p.get("reason")} for p in g.get("motion_probes",[])],
                      "unexpanded_motion":g.get("unexpanded_motion",[]),
                      "notice_observations":g.get("notice_observations"),"out_of_scope_locations":g.get("out_of_scope_locations"),
                      "exploration_readiness":{"samples":len(g.get("exploration_readiness",[])),
                        "geometry_dynamic":sum(x["geometry_stable"] is False for x in g.get("exploration_readiness",[])),
                        "timeouts":sum(x.get("status")=="timeout" for x in g.get("exploration_readiness",[]))},
                      "initial_error":g.get("initial_error"),"nodes":len(g["nodes"]),"edges":len(g["edges"]),
                      "edge_statuses":[e["status"] for e in g["edges"]],
                      "urls":[n["url"] for n in g["nodes"]],
                      "elapsed_seconds":g.get("elapsed_seconds"),
                      "blocked_requests":g.get("blocked_requests"),"variant":a.variant,"media":g.get("media"),"promotion":g.get("promotion"),
                      "edge_diagnostics":[{"destination":e["action"].get("destination"),"from":e["from"],"to":e["to"],
                           "status":e["status"],"stage":e.get("stage"),"reason":e.get("reason"),
                           "source_semantic_equal":e.get("source_semantic_equal"),
                           "source_evidence_equal":e.get("source_evidence_equal"),
                           "source_normalizations":e.get("source_normalizations"),
                           "interaction":e.get("interaction"),
                           "evidence_status":e.get("evidence_status"),
                           "event_count":e.get("evidence",{}).get("event_count"),
                           "state_difference":e.get("state_difference"),
                           "readiness_retries":e.get("readiness_retries")} for e in g["edges"]]},ensure_ascii=False))
    # A blocked real site is a recorded limitation, not a passing capability test.
