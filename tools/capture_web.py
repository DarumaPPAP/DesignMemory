"""Capture public Web references in a disposable Playwright context."""
import argparse
import ipaddress
import json
import socket
import sys
from pathlib import Path
from urllib.parse import urlsplit

from designmemory import now, origin, public_url, sha, MAX_IMAGE
from scroll_capture import traverse, measure, capture_full_after_scroll, MAX_FRAMES


def public_network(url):
    normalized = public_url(url)
    host = urlsplit(normalized).hostname
    addresses = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
    if not addresses or not all(ipaddress.ip_address(x[4][0]).is_global for x in addresses):
        raise ValueError("hostname resolves to a non-public address")
    return normalized


def capture(url, output, interactive=False, max_frames=MAX_FRAMES, full_page=True, *, device):
    from playwright.sync_api import sync_playwright

    if device not in ("pc", "mobile"):
        raise ValueError("device must be pc or mobile")
    requested = public_network(url)
    output.mkdir(parents=True, exist_ok=False)
    manifest = {"device": device, "requested_url": requested, "url": requested, "site_title": None,
                "page_title": None, "assets": [], "errors": [], "candidates": []}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not interactive)
        try:
            for role, width, height in ((("desktop", 1440, 900),) if device == "pc" else (("mobile", 390, 844),)):
                context = browser.new_context(viewport={"width": width, "height": height},
                                              device_scale_factor=1, is_mobile=role == "mobile",
                                              has_touch=role == "mobile", service_workers="block")
                try:
                    # Guard against obvious non-public HTTP requests. This is not a
                    # network sandbox; execute only in an isolated browser environment.
                    allowed = {}
                    def route_request(route):
                        try:
                            target = route.request.url
                            host = urlsplit(target).netloc
                            if host not in allowed:
                                allowed[host] = public_network(target)
                            route.continue_()
                        except Exception:
                            route.abort()
                    context.route("http://**/*", route_request)
                    context.route("https://**/*", route_request)
                    page = context.new_page()
                    response = page.goto(requested, wait_until="domcontentloaded", timeout=30000)
                    if response is None or not response.ok:
                        raise ValueError(f"navigation failed: {response.status if response else 'no response'}")
                    page.wait_for_timeout(800)
                    if interactive:
                        print(f"{role}: Cookie/初回告知を正規UIで解消し、対象ページを確認してください。", file=sys.stderr)
                        input("通常画面を表示した状態でEnter（画像の最終承認は別途必要）: ")
                    final = public_network(page.url)
                    if manifest["assets"] and final != manifest["url"]:
                        raise ValueError("viewport redirected to a different URL; not merged")
                    manifest["url"] = final
                    manifest["site_title"] = urlsplit(final).netloc
                    manifest["page_title"] = page.title() or final
                    def screenshot(kind, measured, full=False):
                        name = kind + ".png"
                        page.screenshot(path=str(output / name), full_page=full, scale="css", timeout=15000)
                        if public_url(page.url) != final or measure(page) != measured:
                            (output / name).unlink(missing_ok=True)
                            raise ValueError("page URL or geometry changed during capture")
                        if (output / name).stat().st_size > MAX_IMAGE:
                            (output / name).unlink(missing_ok=True)
                            raise ValueError("PNG exceeds registration size limit")
                        manifest["assets"].append({"path": name, "role": kind, "captured_at": now(),
                                                   "viewport": {"width": measured["width"], "height": measured["height"]},
                                                   "scroll": {"y": measured["y"], "document_height": measured["document_height"]},
                                                   "visual_review": {"state": "pending",
                                                       "sha256": sha((output / name).read_bytes()),
                                                       "url": final, "cookie": "unknown",
                                                       "overlay": "unknown", "note": ""}})
                    bottom = None
                    try:
                        bottom = traverse(page,role,screenshot,max_frames=max_frames)
                    except Exception as e:
                        manifest["errors"].append(role+" scroll: "+str(e)[:300])
                    if bottom is None:
                        manifest["errors"].append(role+"-full: traversal incomplete")
                    elif not full_page:
                        if bottom["document_height"] != bottom["height"]:
                            manifest["errors"].append(role+"-full: explicitly disabled; detail fallback")
                    else:
                        try:
                            capture_full_after_scroll(page,role,bottom,screenshot)
                        except Exception as e:
                            manifest["errors"].append(role+"-full: "+str(e)[:300])
                    if role in ("desktop", "mobile"):
                        try:
                            links = page.locator("a[href]").evaluate_all("(as) => as.map(a => a.href).slice(0, 100)")
                            for link in links:
                                try:
                                    u = public_url(link)
                                    if origin(u) == origin(final) and u != final and u not in manifest["candidates"]:
                                        manifest["candidates"].append(u)
                                except ValueError:
                                    pass
                                if len(manifest["candidates"]) == 8:
                                    break
                        except Exception:
                            pass
                except Exception as e:
                    manifest["errors"].append(role + ": " + str(e)[:300])
                finally:
                    context.close()
        finally:
            browser.close()
    path = output / "manifest.json"
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--device", required=True, choices=("pc", "mobile"))
    parser.add_argument("--interactive", action="store_true")
    parser.add_argument("--max-frames", type=int, choices=range(1,MAX_FRAMES+1), default=MAX_FRAMES, metavar="1-40")
    full = parser.add_mutually_exclusive_group()
    full.add_argument("--full-page", dest="full_page", action="store_true", help="capture full page (default)")
    full.add_argument("--no-full-page", dest="full_page", action="store_false", help="explicit detail-only fallback")
    parser.set_defaults(full_page=True)
    args = parser.parse_args()
    try:
        print(capture(args.url,args.output,args.interactive,args.max_frames,args.full_page,device=args.device))
    except Exception as e:
        print(f"Capture failed: {e}", file=sys.stderr)
        sys.exit(1)
