"""Capture public Web references in a disposable Playwright context."""
import argparse
import ipaddress
import json
import socket
import sys
from pathlib import Path
from urllib.parse import urlsplit

from designmemory import now, origin, public_url, sha


def public_network(url):
    normalized = public_url(url)
    host = urlsplit(normalized).hostname
    addresses = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
    if not addresses or not all(ipaddress.ip_address(x[4][0]).is_global for x in addresses):
        raise ValueError("hostname resolves to a non-public address")
    return normalized


def capture(url, output):
    from playwright.sync_api import sync_playwright

    requested = public_network(url)
    output.mkdir(parents=True, exist_ok=False)
    manifest = {"requested_url": requested, "url": requested, "site_title": None,
                "page_title": None, "assets": [], "errors": [], "candidates": []}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            for role, width, height in (("desktop", 1440, 900), ("mobile", 390, 844)):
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
                    final = public_network(page.url)
                    if manifest["assets"] and final != manifest["url"]:
                        raise ValueError("viewport redirected to a different URL; not merged")
                    manifest["url"] = final
                    manifest["site_title"] = urlsplit(final).netloc
                    manifest["page_title"] = page.title() or final
                    def screenshot(kind, full=False):
                        name = kind + ".png"
                        page.screenshot(path=str(output / name), full_page=full, timeout=15000)
                        if public_url(page.url) != final:
                            (output / name).unlink(missing_ok=True)
                            raise ValueError("page navigated during capture")
                        manifest["assets"].append({"path": name, "role": kind, "captured_at": now(),
                                                   "viewport": {"width": width, "height": height},
                                                   "visual_review": {"state": "pending",
                                                       "sha256": sha((output / name).read_bytes()),
                                                       "url": final, "cookie": "unknown",
                                                       "overlay": "unknown", "note": ""}})
                    screenshot(role)
                    if role == "desktop":
                        try:
                            if page.evaluate("document.documentElement.scrollHeight") <= 12000:
                                screenshot("desktop-full", True)
                            else:
                                manifest["errors"].append("desktop-full: page exceeds 12000 CSS px")
                        except Exception as e:
                            manifest["errors"].append("desktop-full: " + str(e)[:300])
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
    args = parser.parse_args()
    try:
        print(capture(args.url, args.output))
    except Exception as e:
        print(f"Capture failed: {e}", file=sys.stderr)
        sys.exit(1)
