"""Explore an explicitly authorized public website and propose a Capture Plan."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
import math
import time
from pathlib import Path
from urllib.parse import urldefrag, urljoin, urlsplit

from capture_quality import VIEWPORT, NoticeSession
from capture_web import public_network
from designmemory import origin, public_url
from web_graph_discovery import write_log
from web_graph_readiness import wait_exploration_ready
from web_state_graph import navigation_race, run_graph, safe_url
from web_plan import draft_plan

ROOT = Path(__file__).resolve().parents[1]


def scope(entry, urls, resources):
    entry = public_url(entry)
    urls = {entry, *(public_url(url) for url in urls)}
    if any(urlsplit(url).scheme != "https" or urlsplit(url).port is not None
           or origin(url) != origin(entry) for url in urls):
        raise ValueError("navigation requires one public HTTPS origin on its default port")
    resources = {urldefrag(public_url(url)).url for url in resources}
    if any(urlsplit(url).scheme != "https" or urlsplit(url).port is not None
           for url in resources):
        raise ValueError("external resources require explicit HTTPS URLs")
    return entry, urls, resources


RENDER_RESOURCES = frozenset({"script", "stylesheet", "image", "font", "media",
                              "xhr", "fetch", "manifest", "texttrack"})
REDIRECT_STATUS = frozenset({301, 302, 303, 307, 308})
MAX_REDIRECTS = 5


def https_url(value):
    url = public_url(value)
    if urlsplit(url).scheme != "https" or urlsplit(url).port is not None:
        raise ValueError("unsafe scheme or port")
    return url


def route_request(route, entry, documents, resources, blocked, *, locked=False,
                  initial=None, diagnostics=None):
    """Separate document navigation from public rendering reads.

    Never hand an unchecked HTTP redirect back to the browser: Playwright
    routing does not guarantee a fresh handler invocation for redirect hops.
    """
    request = route.request
    navigation = request.is_navigation_request()
    kind = request.resource_type
    url = request.url

    def record(reason, value):
        if diagnostics is not None:
            try:
                host = urlsplit(value).hostname or "unknown"
            except ValueError:
                host = "invalid"
            diagnostics[(host, kind, reason)] += 1

    def reject(reason, value):
        blocked[reason] += 1
        record(reason, value)
        route.abort()

    if request.method not in ("GET", "HEAD"):
        reject("non_read", url)
        return
    if navigation and locked:
        reject("ui_locked", url)
        return
    try:
        url = https_url(url)
        if navigation:
            initial_main = initial is not None and request.frame.parent_frame is None
            if initial_main:
                if origin(url) != origin(entry) or len(initial["requests"]) >= MAX_REDIRECTS + 1:
                    reject("navigation", url)
                    return
                initial["requests"].append(url)
            elif url not in documents:
                reject("navigation", url)
                return
        elif (kind not in RENDER_RESOURCES and origin(url) != origin(entry)
              and url not in resources):
            reject("external_resource", url)
            return
        for hop in range(MAX_REDIRECTS + 1):
            public_network(url)
            options = {"max_redirects": 0, "max_retries": 1, "timeout": 15000}
            if hop:
                # Do not forward authorization, cookies or arbitrary custom
                # headers from the original origin to a redirect destination.
                options.update(url=url, headers={k: v for k, v in request.headers.items()
                               if k.lower() in ("accept", "accept-language", "user-agent", "range", "origin")})
            response = route.fetch(**options)
            try:
                if response.status not in REDIRECT_STATUS:
                    if response.status >= 400:
                        record("http_" + str(response.status), url)
                    route.fulfill(response=response)
                    return
                location = response.headers.get("location")
                if not location or hop == MAX_REDIRECTS:
                    reject("redirect", url)
                    return
                target = https_url(urljoin(url, location))
                if navigation:
                    # Root navigation is resolved by an explicit new goto;
                    # the final URL is pinned before graph discovery/replay.
                    if (initial_main and origin(target) == origin(entry)
                            and target not in initial["requests"]):
                        initial["redirect"] = target
                        # Complete only the intermediate navigation. Aborting it
                        # races Chromium's error document against the next goto.
                        route.fulfill(status=200, content_type="text/html", body="")
                    else:
                        reject("redirect", target)
                    return
                if (kind not in RENDER_RESOURCES and origin(target) != origin(entry)
                        and target not in resources):
                    reject("external_resource", target)
                    return
                url = target
            finally:
                response.dispose()
    except Exception:
        reject("request_failed", url)


def diagnostic_rows(diagnostics):
    return [{"host": host, "resource_type": kind, "reason": reason, "count": count}
            for (host, kind, reason), count in sorted(diagnostics.items())]


def goto_initial(page, url, initial):
    for _ in range(MAX_REDIRECTS + 1):
        initial["redirect"] = None
        response = page.goto(url, wait_until="domcontentloaded", timeout=15000)
        if initial["redirect"] is None:
            return response
        url = initial["redirect"]
    raise ValueError("initial redirect limit reached")


def explore(entry, urls, resources, device, max_seconds):
    from playwright.sync_api import sync_playwright
    if not math.isfinite(max_seconds) or max_seconds <= 0:
        raise ValueError("exploration budget must be finite and positive")
    entry, urls, resources = scope(entry, urls, resources)
    public_network(entry)
    hosts = {urlsplit(entry).hostname}
    documents = {urldefrag(url).url for url in urls}
    viewport = dict(VIEWPORT[device])
    requested_entry = entry
    blocked, diagnostics = Counter(), Counter()
    locked = set()
    initial = {"requests": [], "redirect": None}
    initial_context = None
    initial_pending = True
    policy = {"fixture": False, "hosts": hosts, "allowed_urls": urls,
              "semantic_replay": True, "interaction_gate": True, "safe_ui": True,
              "viewport": viewport, "ui_network_guard": lambda page: locked.add(page.context),
              "scroll_navigation": True, "visual_motion": True,
              "probe_fixed_viewport": True}

    def configure(context):
        nonlocal initial_context
        if initial_context is None:
            initial_context = context
        def route_handler(route):
            route_request(route, entry, documents, resources, blocked,
                          locked=context in locked, diagnostics=diagnostics,
                          initial=initial if initial_pending and context == initial_context else None)
        context.route("**/*", route_handler)
        context.route_web_socket("**/*", lambda ws: ws.close())
        context.on("close", lambda _: locked.discard(context))
        # Never explore popup pages. The first page belongs to run_graph.
        def on_page(page):
            if len(context.pages) > 1:
                page.close()
        context.on("page", on_page)

    def ready(page):
        nonlocal entry, initial_pending
        notices = NoticeSession("reject-or-ok")
        if initial_pending and page.context == initial_context:
            # Permit only automatic same-origin initial navigation, without
            # any exploratory input. Freeze the actual ready URL thereafter.
            deadline = time.monotonic() + 10
            page.wait_for_timeout(1000)
            while True:
                if initial["redirect"] is not None:
                    response = goto_initial(page, initial["redirect"], initial)
                    if response is None or not response.ok:
                        raise ValueError("initial redirect navigation unsuccessful")
                actual = https_url(page.url)
                if origin(actual) != origin(requested_entry):
                    raise ValueError("initial URL outside approved origin")
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise ValueError("initial navigation did not settle")
                try:
                    wait_exploration_ready(page, viewport, actual, lambda value: value,
                                           notices=notices, timeout=min(8, remaining))
                except Exception as exc:
                    if (initial["redirect"] is None and page.url == actual
                            and not navigation_race(exc)) or time.monotonic() >= deadline:
                        raise
                    continue
                if page.url != actual or initial["redirect"] is not None:
                    continue
                urls.discard(entry)
                urls.add(actual)
                documents.clear()
                documents.update(urldefrag(url).url for url in urls)
                entry = actual
                initial_pending = False
                return
        if not safe_url(page.url, hosts, urls):
            raise ValueError("URL outside approved scope")
        wait_exploration_ready(page, viewport, page.url, lambda value: value,
                               notices=notices, timeout=8)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            graph = run_graph(browser, playwright, device, entry, policy,
                              configure, ready, max_seconds=max_seconds,
                              active_motion=True, expanded_scan=True,
                              navigate_initial=lambda page, url: goto_initial(page, url, initial))
        finally:
            browser.close()
    graph.update(schema_version=1, entry_url=entry, allowed_urls=sorted(urls),
                 viewport=viewport, observed_at=datetime.now(timezone.utc).isoformat(),
                 blocked_requests=dict(blocked), request_diagnostics=diagnostic_rows(diagnostics),
                 requested_entry_url=requested_entry, initial_navigation=initial["requests"],
                 status="BLOCKED" if graph.get("initial_error") or not graph.get("root") else "OBSERVED",
                 limitations=[
                     "Public HTTPS exact navigation scope; outside links are proposals only.",
                     "Public rendering GET/HEAD resources are permitted; non-read requests and WebSockets are blocked.",
                     "Initial same-origin automatic navigation is resolved and pinned; later document redirects are not silently accepted.",
                     "UI input blocks document navigation, not rendering reads.",
                     "Resource redirects are fetched hop by hop; redirected relative-resource base and browser redirect semantics may differ.",
                     "Exploration deadline stops new attempts; an in-flight replay may finish later.",
                     "DNS validation is not a network sandbox. Use an isolated execution environment.",
                     "Finite observations, not complete site coverage or formal visual approval."])
    return graph


def write_result(graph, output):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    raw = (json.dumps(graph, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    (output / "graph.json").write_bytes(raw)
    if graph["status"] == "BLOCKED":
        write_log(graph, output)
        return {"status": "BLOCKED", "graph": str(output / "graph.json")}
    try:
        plan = draft_plan(raw)
    except ValueError:
        write_log(graph, output)
        raise
    write_log(graph, output, plan)
    (output / "capture-plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n",
                                               encoding="utf-8")
    return {"status": "VALID_DRAFT", "graph": str(output / "graph.json"),
            "plan": str(output / "capture-plan.json"), "tasks": len(plan["tasks"]),
            "discoveries": len(plan["discoveries"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--device", choices=("pc", "mobile"), required=True)
    parser.add_argument("--allow-url", action="append", default=[])
    parser.add_argument("--allow-resource", action="append", default=[],
                        help="additional public HTTPS URLs for nonstandard resource types")
    parser.add_argument("--max-seconds", type=float, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    if output.is_relative_to(ROOT) and not output.is_relative_to(ROOT / ".cache"):
        parser.error("repository outputs must be under .cache/")
    if output.exists():
        parser.error("output already exists")
    try:
        graph = explore(args.url, args.allow_url, args.allow_resource, args.device, args.max_seconds)
        result = write_result(graph, output)
    except (OSError, ValueError) as error:
        print(json.dumps({"status": "BLOCKED", "reason": str(error)}, ensure_ascii=False))
        return 1
    print(json.dumps(result, ensure_ascii=False))
    return int(result["status"] == "BLOCKED")


if __name__ == "__main__":
    raise SystemExit(main())
