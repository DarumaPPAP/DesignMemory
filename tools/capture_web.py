"""Capture public Web references in a disposable Playwright context."""
import argparse
import ipaddress
import json
import socket
import sys
import time
from pathlib import Path
from urllib.parse import urlsplit

from designmemory import now, origin, public_url, sha, MAX_IMAGE
from scroll_capture import traverse, capture_full_after_scroll, MAX_FRAMES, MAX_SECONDS, CaptureGeometryChanged
from capture_quality import VIEWPORT, context_options, wait_ready, check_after_capture, checked_png, NoticeSession, full_page_conflicts
from capture_composition import add_composition


def public_network(url):
    normalized=public_url(url)
    host=urlsplit(normalized).hostname
    addresses=socket.getaddrinfo(host,None,type=socket.SOCK_STREAM)
    if not addresses or not all(ipaddress.ip_address(x[4][0]).is_global for x in addresses):
        raise ValueError("hostname resolves to a non-public address")
    return normalized


class CaptureStateChanged(ValueError):
    pass


def capture(url, output, interactive=False, max_frames=MAX_FRAMES, full_page=True, *, device,
            cookie_policy="auto", ready_selector=None, loading_selector=None,
            configure_context=None, prepare=None):
    from playwright.sync_api import sync_playwright
    if device not in VIEWPORT:
        raise ValueError("device must be pc or mobile")
    notices=NoticeSession("manual" if interactive else cookie_policy)
    requested=public_network(url)
    output.mkdir(parents=True,exist_ok=False)
    manifest={"device":device,"requested_url":requested,"url":requested,"site_title":None,
              "page_title":None,"assets":[],"errors":[],"candidates":[]}
    role="desktop" if device=="pc" else "mobile"
    expected=VIEWPORT[device]
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=not interactive)
        try:
            context=browser.new_context(**context_options(p,device))
            try:
                allowed={}
                def route_request(route):
                    try:
                        target=route.request.url
                        host=urlsplit(target).netloc
                        if host not in allowed:
                            allowed[host]=public_network(target)
                        route.continue_()
                    except Exception:
                        route.abort()
                if configure_context is None:
                    context.route("http://**/*",route_request)
                    context.route("https://**/*",route_request)
                else:
                    configure_context(context)
                page=context.new_page()
                response=page.goto(requested,wait_until="domcontentloaded",timeout=30000)
                if response is None or not response.ok:
                    raise ValueError(f"navigation failed: {response.status if response else 'no response'}")
                # Resolve a normal client redirect before pinning the final URL.
                page.wait_for_timeout(1000)
                if interactive:
                    print(f"{role}: Cookie/初回告知を正規UIで解消し、対象ページを確認してください。",file=sys.stderr)
                    input("通常画面を表示した状態でEnter（画像の最終承認は別途必要）: ")
                final=public_network(page.url)
                if configure_context is not None and final!=requested:
                    raise ValueError("planned entry URL changed")
                if origin(final)!=origin(requested):
                    raise ValueError("cross-origin navigation; manual review required")
                manifest["url"]=final
                manifest["site_title"]=urlsplit(final).netloc
                manifest["page_title"]=page.title() or final

                def ready(page,full=False,initial=False,timeout=30):
                    return wait_ready(page,expected,final,public_url,full=full,initial=initial,
                                      ready_selector=ready_selector,loading_selector=loading_selector,
                                      notices=notices,timeout=timeout)
                # One same-origin pre-capture client redirect is allowed; no assets exist yet.
                try:
                    ready(page,initial=True)
                except ValueError:
                    redirected=public_network(page.url)
                    if configure_context is not None or notices.cookie is not None or notices.promotion or redirected==final or origin(redirected)!=origin(requested):
                        raise
                    final=redirected
                    manifest["url"]=final
                    manifest["page_title"]=page.title() or final
                    ready(page,initial=True)
                state_guard = None
                if prepare is not None:
                    state_guard = prepare(page)
                    final = public_network(page.url)
                    manifest["url"] = final
                    ready(page, initial=True)
                    state_guard()
                manifest["page_title"]=page.title() or final
                started=time.monotonic()

                def settle(page):
                    remaining=MAX_SECONDS-(time.monotonic()-started)
                    if remaining<=0:
                        raise ValueError("scroll capture time limit")
                    return ready(page,timeout=min(30,remaining))

                def screenshot(kind,measured,full=False):
                    if full:
                        # After actual traversal, also check images throughout the full document.
                        remaining=MAX_SECONDS-(time.monotonic()-started)
                        if remaining<=0:
                            raise ValueError("scroll capture time limit")
                        if ready(page,full=True,timeout=min(30,remaining))!=measured:
                            raise CaptureGeometryChanged("full page geometry changed before screenshot")
                    check_after_capture(page,measured,expected,final,public_url,full=full,
                                        ready_selector=ready_selector,loading_selector=loading_selector)
                    if state_guard is not None:
                        state_guard()
                    data=page.screenshot(full_page=full,scale="css",timeout=15000)
                    if state_guard is not None:
                        state_guard()
                    check_after_capture(page,measured,expected,final,public_url,full=full,
                                        ready_selector=ready_selector,loading_selector=loading_selector)
                    checked_png(data,kind,measured,MAX_IMAGE)
                    if full:
                        details=((a["role"],a["scroll"]["y"],(output/a["path"]).read_bytes())
                                 for a in manifest["assets"] if not a["role"].endswith("-full"))
                        conflicts=full_page_conflicts(data,details)
                        if conflicts:
                            # Reject native candidate; retain Details for bounded composition.
                            raise ValueError("native Full Page differs from actual Detail states: "+", ".join(conflicts))
                    name=kind+".png"
                    (output/name).write_bytes(data)
                    manifest["assets"].append({"path":name,"role":kind,"captured_at":now(),
                        "viewport":{"width":measured["width"],"height":measured["height"]},
                        "scroll":{"y":measured["y"],"document_height":measured["document_height"]},
                        "visual_review":{"state":"pending","sha256":sha(data),"url":final,
                                         "cookie":notices.cookie or "unknown",
                                         "overlay":"dismissed" if notices.promotion else "unknown","note":""}})

                def discard_batch():
                    for a in manifest["assets"]:
                        (output/a["path"]).unlink(missing_ok=True)
                    manifest["assets"].clear()

                # A single bounded restart can recover from lazy content changing document height.
                # Never combine screenshots from different geometry generations.
                for attempt in range(2):
                    bottom=None
                    try:
                        remaining=MAX_SECONDS-(time.monotonic()-started)
                        if remaining<=0:
                            raise ValueError("scroll capture time limit")
                        bottom=traverse(page,role,screenshot,max_frames=max_frames,max_seconds=remaining,settle_fn=settle)
                        if full_page:
                            capture_full_after_scroll(page,role,bottom,screenshot,settle_fn=settle)
                        elif bottom["document_height"]!=bottom["height"]:
                            manifest["errors"].append(role+"-full: explicitly disabled; detail fallback")
                        break
                    except CaptureStateChanged as exc:
                        discard_batch()
                        manifest["errors"].append(role+": "+str(exc)[:260])
                        break
                    except CaptureGeometryChanged as exc:
                        discard_batch()
                        if attempt==0 and time.monotonic()-started<MAX_SECONDS:
                            continue
                        manifest["errors"].append(role+": "+str(exc)[:260])
                    except Exception as exc:
                        # A navigation change invalidates the entire batch. Other failures keep only
                        # already validated pending Detail frames; never treat them as approved.
                        if public_url(page.url)!=final:
                            discard_batch()
                        manifest["errors"].append((role+"-full: " if bottom else role+" scroll: ")+str(exc)[:260])
                        if bottom is None:
                            manifest["errors"].append(role+"-full: traversal incomplete")
                        break

                if public_url(page.url)==final:
                    try:
                        links=page.locator("a[href]").evaluate_all("(as) => as.map(a => a.href).slice(0, 100)")
                        for link in links:
                            try:
                                u=public_url(link)
                                if origin(u)==origin(final) and u!=final and u not in manifest["candidates"]:
                                    manifest["candidates"].append(u)
                            except ValueError:
                                pass
                            if len(manifest["candidates"])==8:
                                break
                    except Exception:
                        pass
            except Exception as exc:
                manifest["errors"].append(role+": "+str(exc)[:260])
            finally:
                context.close()
        finally:
            browser.close()
    if full_page and not any(a["role"].endswith("-full") for a in manifest["assets"]):
        details = manifest["assets"]
        if details and details[0]["scroll"]["document_height"] > details[0]["viewport"]["height"]:
            try:
                add_composition(manifest,output)
            except Exception as exc:
                manifest["errors"].append(role+"-full composition: "+str(exc)[:260])
    path=output/"manifest.json"
    path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
    return path


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("url")
    parser.add_argument("--output",required=True,type=Path)
    parser.add_argument("--device",required=True,choices=("pc","mobile"))
    parser.add_argument("--interactive",action="store_true")
    consent=parser.add_mutually_exclusive_group()
    consent.add_argument("--reject-cookies",dest="cookie_policy",action="store_const",const="reject",
                         help="reject/necessary-only; never accept")
    consent.add_argument("--no-auto-consent",dest="cookie_policy",action="store_const",const="manual",
                         help="no automatic notice clicks")
    parser.set_defaults(cookie_policy="auto")
    parser.add_argument("--ready-selector",help="observed main content selector that must be visible")
    parser.add_argument("--loading-selector",help="observed loader selector that must be hidden")
    parser.add_argument("--max-frames",type=int,choices=range(1,MAX_FRAMES+1),default=MAX_FRAMES,metavar="1-40")
    full=parser.add_mutually_exclusive_group()
    full.add_argument("--full-page",dest="full_page",action="store_true")
    full.add_argument("--no-full-page",dest="full_page",action="store_false")
    parser.set_defaults(full_page=True)
    args=parser.parse_args()
    try:
        print(capture(args.url,args.output,args.interactive,args.max_frames,args.full_page,
                      device=args.device,cookie_policy=args.cookie_policy,ready_selector=args.ready_selector,
                      loading_selector=args.loading_selector))
    except Exception as e:
        print(f"Capture failed: {e}",file=sys.stderr)
        sys.exit(1)
