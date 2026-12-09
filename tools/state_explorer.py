"""Explore an explicitly authorized public website and propose a Capture Plan."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
import math
from pathlib import Path
from urllib.parse import urldefrag, urlsplit

from capture_quality import VIEWPORT, NoticeSession
from capture_web import public_network
from designmemory import origin, public_url
from web_graph_discovery import write_log
from web_graph_readiness import wait_exploration_ready
from web_state_graph import run_graph, safe_url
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


def route_request(route, entry, documents, resources, blocked, *, locked=False):
    """Allow read requests only; never follow an unreviewed HTTP redirect."""
    request = route.request
    if locked or request.method not in ("GET", "HEAD"):
        blocked["ui_locked" if locked else "non_read"] += 1
        route.abort()
        return
    try:
        url = public_url(request.url)
        if urlsplit(url).scheme != "https" or urlsplit(url).port is not None:
            raise ValueError("unsafe scheme or port")
        if request.is_navigation_request():
            if url not in documents:
                blocked["navigation"] += 1
                route.abort()
                return
        elif origin(url) != origin(entry) and url not in resources:
            blocked["external_resource"] += 1
            route.abort()
            return
        public_network(url)
        response = route.fetch(max_redirects=0, max_retries=0, timeout=15000)
        try:
            if 300 <= response.status < 400:
                blocked["redirect"] += 1
                route.abort()
            else:
                route.fulfill(response=response)
        finally:
            response.dispose()
    except Exception:
        blocked["request_failed"] += 1
        route.abort()


def explore(entry, urls, resources, device, max_seconds):
    from playwright.sync_api import sync_playwright
    if not math.isfinite(max_seconds) or max_seconds <= 0:
        raise ValueError("exploration budget must be finite and positive")
    entry, urls, resources = scope(entry, urls, resources)
    public_network(entry)
    hosts = {urlsplit(entry).hostname}
    documents = {urldefrag(url).url for url in urls}
    viewport = dict(VIEWPORT[device])
    blocked = Counter()
    locked = set()
    policy = {"fixture": False, "hosts": hosts, "allowed_urls": urls,
              "semantic_replay": True, "interaction_gate": True, "safe_ui": True,
              "viewport": viewport, "ui_network_guard": lambda page: locked.add(page.context),
              "scroll_navigation": True, "visual_motion": True,
              "probe_fixed_viewport": True}

    def configure(context):
        def route_handler(route):
            route_request(route, entry, documents, resources, blocked,
                          locked=context in locked)
        context.route("**/*", route_handler)
        context.route_web_socket("**/*", lambda ws: ws.close())
        context.on("close", lambda _: locked.discard(context))
        # Never explore popup pages. The first page belongs to run_graph.
        def on_page(page):
            if len(context.pages) > 1:
                page.close()
        context.on("page", on_page)

    def ready(page):
        if not safe_url(page.url, hosts, urls):
            raise ValueError("URL outside approved scope")
        notices = NoticeSession("reject")
        wait_exploration_ready(page, viewport, page.url, lambda value: value,
                               notices=notices, timeout=8)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            graph = run_graph(browser, playwright, device, entry, policy,
                              configure, ready, max_seconds=max_seconds,
                              active_motion=True, expanded_scan=True)
        finally:
            browser.close()
    graph.update(schema_version=1, entry_url=entry, allowed_urls=sorted(urls),
                 viewport=viewport, observed_at=datetime.now(timezone.utc).isoformat(),
                 blocked_requests=dict(blocked),
                 status="BLOCKED" if graph.get("initial_error") or not graph.get("root") else "OBSERVED",
                 limitations=[
                     "Public HTTPS exact navigation scope; outside links are proposals only.",
                     "Third-party resources require explicit URLs; redirects and WebSockets are blocked.",
                     "UI input locks subsequent network requests in its disposable context.",
                     "Exploration deadline stops new attempts; an in-flight replay may finish later.",
                     "DNS validation is not a network sandbox. Use an isolated execution environment.",
                     "Finite observations, not complete site coverage or formal visual approval."])
    return graph


def write_result(graph, output):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    raw = (json.dumps(graph, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    (output / "graph.json").write_bytes(raw)
    write_log(graph, output)
    if graph["status"] == "BLOCKED":
        return {"status": "BLOCKED", "graph": str(output / "graph.json")}
    plan = draft_plan(raw)
    (output / "capture-plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n",
                                               encoding="utf-8")
    with (output / "design-discovery-log.md").open("a", encoding="utf-8") as stream:
        stream.write("\n## Capture Plan候補（未承認）\n\n")
        for item in plan["discoveries"]:
            stream.write("- " + item["id"] + ": " + item["disposition"] + " / " + item["reason"] + "\n")
        stream.write("\n正式なタスク・根拠・未探索範囲は capture-plan.json を参照。\n")
    return {"status": "VALID_DRAFT", "graph": str(output / "graph.json"),
            "plan": str(output / "capture-plan.json"), "tasks": len(plan["tasks"]),
            "discoveries": len(plan["discoveries"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--device", choices=("pc", "mobile"), required=True)
    parser.add_argument("--allow-url", action="append", default=[])
    parser.add_argument("--allow-resource", action="append", default=[])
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
