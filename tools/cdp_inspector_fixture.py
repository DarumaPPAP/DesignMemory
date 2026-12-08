"""Controlled fixture: explicit actions, NOT an automatic State Explorer."""
import time
from playwright.sync_api import sync_playwright

from capture_quality import context_options
from web_inspect import Inspector

URL = "https://designmemory-fixture.invalid/"
HTML = """<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
body {margin:0;background:white;font:16px sans-serif}
main {padding:24px}
button {display:block; width:180px; height:48px; margin:16px; background:#224466;color:white}
#hover {transition: transform 100ms ease-out}
@media (hover:hover) {#hover:hover {transform:scale(1.1)}}
#hover::after {content:"";display:block;opacity:0;transition:opacity 100ms}
#hover:hover::after {opacity:1}
#loader {animation: intro 180ms linear;position:fixed;inset:0;background:#ccc;z-index:2}
@keyframes intro {from {opacity:1} to {opacity:0}}
#menu[hidden] {display:none}
#menu {width:180px;height:50px;background:#447799}
#delegated {padding:8px}
#desktop-only {display:block}
@media(max-width:600px){#desktop-only{display:none}}
</style></head><body>
<div id="loader">Loading</div>
<main id="main"><h1>Fixture</h1><button id="hover">Hover</button>
<div id="delegated"><button id="toggle">Menu</button></div>
<div id="menu" hidden>Menu content</div>
<button id="nav">Navigate</button><div id="desktop-only">Desktop region</div>
</main><script>
document.querySelector('#loader').addEventListener('animationend', e=>e.target.remove(), {once:true});
document.querySelector('#delegated').addEventListener('click', e=>{
 if(e.target.id==='toggle') document.querySelector('#menu').hidden=!document.querySelector('#menu').hidden;
});
document.querySelector('#nav').addEventListener('click', ()=>{
 history.pushState({}, '', '#detail'); document.querySelector('h1').textContent='Detail';
});
</script></body></html>"""


def run_fixture(device, executable=None):
    started = time.monotonic()
    with sync_playwright() as p:
        browser = p.chromium.launch(**({"executable_path": executable} if executable else {}))
        try:
            context = browser.new_context(**context_options(p, device))
            try:
                # No real network: fulfill the sole synthetic document; abort all other requests.
                context.route("**/*", lambda route: route.fulfill(
                    status=200, content_type="text/html", body=HTML)
                    if route.request.url == URL and route.request.is_navigation_request()
                    else route.abort())
                page = context.new_page()
                page.set_default_timeout(5000)
                inspector = Inspector(context, page)
                inspector.start_monitoring()
                page.goto(URL, wait_until="domcontentloaded", timeout=10000)
                page.locator("#loader").wait_for(state="detached")
                baseline = inspector.snapshot()
                before = inspector.focus("#hover")
                parent = inspector.focus("#delegated")
                after = None
                if device == "pc":
                    page.locator("#hover").hover()
                    page.wait_for_function("getComputedStyle(document.querySelector('#hover')).transform !== 'none'")
                    page.wait_for_timeout(160)
                    after = inspector.focus("#hover")
                    page.mouse.move(0, 0)
                menu = page.locator("#toggle")
                menu.tap() if device == "mobile" else menu.click()
                page.locator("#menu").wait_for(state="visible")
                menu_snapshot = inspector.snapshot()
                nav = page.locator("#nav")
                nav.tap() if device == "mobile" else nav.click()
                page.wait_for_url("**/#detail")
                page.wait_for_timeout(100)
                report = inspector.report()
                ids = {x["id"] for x in (baseline["structure"] or {}).get("layout_rows", [])}
                menu_ids = {x["id"] for x in (menu_snapshot["structure"] or {}).get("layout_rows", [])}
                events = report["events"]
                checks = {
                    "dom_layout": "hover" in ids and "toggle" in ids and "menu" not in ids,
                    "accessibility": (baseline["ax_roles"] or {}).get("button", 0) >= 3,
                    "layout_metrics": baseline["metrics"] is not None and
                        baseline["metrics"].get("cssLayoutViewport", {}).get("clientWidth") ==
                        (1440 if device == "pc" else 390),
                    "responsive_region": ("desktop-only" in ids) == (device == "pc"),
                    "initial_animation": any(e.get("animation_name") == "intro" for e in events),
                    "initial_navigation": any(e["event"] == "Page.frameNavigated" and
                                              e.get("main_frame") for e in events),
                    "lifecycle": any(e["event"] == "Page.lifecycleEvent" for e in events),
                    "network": report["event_counts"].get("Network.requestWillBeSent", 0) >= 1,
                    "delegated_listener": parent is not None and "click" in (parent["listener_types"] or []),
                    "menu_state": "menu" in menu_ids,
                    "same_document_navigation": any(e["event"] == "Page.navigatedWithinDocument" for e in events),
                    "no_truncation": report["dropped_events"] == 0 and
                        (baseline["structure"] or {}).get("omitted_rows") == 0 and
                        (menu_snapshot["structure"] or {}).get("omitted_rows") == 0,
                    "no_protocol_error": not report["errors"],
                }
                if device == "pc":
                    checks["hover_transform"] = bool(before and after and
                        (before["computed"] or {}).get("transform") == "none" and
                        (after["computed"] or {}).get("transform") not in (None, "none"))
                    checks["hover_css"] = bool(after and any(":hover" in x for x in
                                                               (after["matched_selectors"] or [])))
                    checks["hover_animation"] = any(e.get("animation_type") == "CSSTransition" for e in events)
                return {"status": "PASS" if all(checks.values()) else "FAIL",
                        "fixture": True, "device": device, "browser_version": browser.version,
                        "elapsed_seconds": round(time.monotonic() - started, 3),
                        "checks": checks, "baseline": baseline, "hover_before": before,
                        "hover_after": after, "ancestor": parent, "menu": menu_snapshot,
                        "cdp": report,
                        "limitations": ["explicit fixture actions, not automatic discovery",
                                        "no screenshot or formal recording, no Capture Plan",
                                        "mobile hover not tested; touch menu and navigation tested",
                                        "iframe/OOPIF, canvas, shadow DOM and arbitrary JS animation not covered"]}
            finally:
                context.close()
        finally:
            browser.close()
