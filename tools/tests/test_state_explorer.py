"""Offline contracts and a small isolated browser fixture, not live-site experiments."""
from collections import Counter
import copy
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from capture_plan import validate_files
from state_explorer import route_request, scope, write_result
from web_plan import draft_plan, pointer_value
from web_state_graph import digest, destination_matches, run_graph, safe_url

URL = "https://fixture.example/"
NEXT = URL + "next?view=1#panel"


def observation():
    first = {"id": "s0", "key": "a" * 64, "url": URL, "path": []}
    action = {"action": "activate", "target": "next", "replay": {"selector": "a", "url": URL},
              "identity": {"href": NEXT}, "destination": NEXT}
    second = {"id": "s1", "key": "b" * 64, "url": NEXT,
              "path": [{"action": action, "expected_key": "b" * 64}]}
    effect = {"action": "ui_activate", "target": "tooltip", "ui": {"kind": "tooltip", "identity": "c" * 64,
              "frame": [], "selector": ["button"]}, "source_url": NEXT, "destination": None}
    graph = {"schema_version": 1, "status": "OBSERVED", "root": "s0", "initial_error": None,
             "device": "pc", "viewport": {"width": 1440, "height": 900}, "entry_url": URL,
             "allowed_urls": [URL, NEXT, URL + "unobserved"], "observed_at": "2026-12-09T00:00:00+00:00",
             "nodes": [first, second], "edges": [
                 {"from": "s0", "to": "s1", "status": "new_state", "action": action,
                  "motion": {"animation_event_indexes": [0]}},
                 {"from": "s1", "to": "s1", "status": "same_state", "action": effect,
                  "interaction": {"effect_verified": True}},
                 {"from": "s1", "to": None, "status": "unverified", "action": effect,
                  "state_difference": {"expected_key": "b", "actual_key": "other"}}],
             "initial_motion": {"animation_event_indexes": [0]},
             "discoveries": [], "motion_probes": [], "unexpanded": [],
             "expanded_scan": None, "active_motion": False}
    for node in graph["nodes"]:
        node["candidate_stats"] = {"unapproved_navigation": [URL + "unapproved"]}
        node["ui_observations"] = []
        node["ui_observation_omissions"] = []
    for index, (phenomenon, ref) in enumerate([
        ("initial_animation_event", "/initial_motion"),
        ("action_window_animation_event", "/edges/0/motion"),
        ("verified_ui_effect", "/edges/1"),
        ("state_replay_difference", "/edges/2/state_difference")]):
        graph["discoveries"].append({"id": f"discovery-{index}", "phenomenon": phenomenon,
             "device": "pc", "state": "s0" if index < 2 else "s1",
             "engineering": "issue" if index == 3 else "undetermined",
             "discovery": "undetermined" if index == 3 else "candidate",
             "disposition": "pending_plan_review", "evidence": [{"ref": "graph.json#" + ref}],
             "unknown": ["visual appearance"], "design_value": "unassessed",
             "capture_requirement": "review"})
    return graph


def encoded(graph):
    return json.dumps(graph, ensure_ascii=False).encode()


class PlanTests(unittest.TestCase):
    def test_graph_to_plan_and_exact_evidence(self):
        graph = observation()
        raw = encoded(graph)
        plan = draft_plan(raw)
        self.assertEqual(len([t for t in plan["tasks"] if t["kind"] == "full_page"]), 2)
        self.assertEqual(len([t for t in plan["tasks"] if t["kind"] == "detail"]), 2)
        self.assertEqual(len([t for t in plan["tasks"] if t["kind"] == "recording"]), 3)
        self.assertTrue(all(t["replay"] == "not_checked" for t in plan["tasks"]))
        self.assertEqual(plan["discoveries"][3]["disposition"], "deferred")
        self.assertEqual(plan["discoveries"][3]["task_ids"], [])
        tooltip = next(t for t in plan["tasks"] if "discovery-2" in t["discovery_ids"])
        self.assertEqual(tooltip["kind"], "recording")
        self.assertEqual(tooltip["steps"][-1]["action"], "hover")
        self.assertEqual(tooltip["steps"][-1]["expected_url"], NEXT)
        self.assertIsNone(plan["static_only_reason"])
        self.assertTrue(any("unobserved" in item for item in plan["unexplored"]))
        self.assertTrue(any("unapproved" in item for item in plan["unexplored"]))
        for item in plan["evidence"]:
            self.assertEqual(item["sha256"], hashlib.sha256(raw).hexdigest())
            self.assertEqual(item["source"], "graph.json")
            self.assertIsNotNone(pointer_value(graph, item["json_pointer"]))

    def test_no_recording_is_provisional(self):
        graph = observation()
        graph["discoveries"] = [graph["discoveries"][3]]
        plan = draft_plan(encoded(graph))
        self.assertTrue(plan["static_only_reason"])
        self.assertEqual(plan["discoveries"][0]["disposition"], "deferred")
        self.assertTrue(all(t["kind"] != "recording" for t in plan["tasks"]))

    def test_same_recording_path_is_not_duplicated(self):
        graph = observation()
        extra = copy.deepcopy(graph["discoveries"][1])
        extra["id"] = "discovery-extra"
        graph["discoveries"].append(extra)
        plan = draft_plan(encoded(graph))
        self.assertEqual(len([t for t in plan["tasks"] if t["kind"] == "recording"]), 3)
        self.assertEqual(plan["discoveries"][1]["task_ids"], plan["discoveries"][-1]["task_ids"])

    def test_blocked_root_preserves_log_without_plan(self):
        graph = observation()
        graph.update(status="BLOCKED", initial_error="root unavailable", root=None, nodes=[], edges=[], discoveries=[])
        with self.assertRaises(ValueError):
            draft_plan(encoded(graph))
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "run"
            self.assertEqual(write_result(graph, output)["status"], "BLOCKED")
            self.assertTrue((output / "graph.json").is_file())
            self.assertTrue((output / "design-discovery-log.md").is_file())
            self.assertFalse((output / "capture-plan.json").exists())

    def test_saved_plan_passes_existing_validator_without_approval(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "run"
            result = write_result(observation(), output)
            self.assertEqual(result["status"], "VALID_DRAFT")
            self.assertEqual(validate_files(output / "capture-plan.json")["status"], "VALID_DRAFT")
            plan = json.loads((output / "capture-plan.json").read_text(encoding="utf-8"))
            self.assertTrue(all(e["sha256"] == hashlib.sha256((output / "graph.json").read_bytes()).hexdigest()
                                for e in plan["evidence"]))
            self.assertEqual(set(p.name for p in output.iterdir()),
                             {"graph.json", "design-discovery-log.md", "capture-plan.json"})
            with self.assertRaises(FileExistsError):
                write_result(observation(), output)


class ScopeTests(unittest.TestCase):
    def test_exact_query_fragment_and_origin(self):
        entry, urls, assets = scope(URL, [NEXT], ["https://cdn.example/image.png"])
        self.assertEqual(entry, URL)
        self.assertIn(NEXT, urls)
        self.assertIn("https://cdn.example/image.png", assets)
        hosts = {"fixture.example"}
        for url in (URL, NEXT):
            self.assertTrue(safe_url(url, hosts, urls))
        for url in (NEXT.replace("view=1", "view=2"), NEXT.split("#")[0], URL + "next/",
                    "https://outside.example/", "https://[broken"):
            self.assertFalse(safe_url(url, hosts, urls))
        self.assertFalse(destination_matches(URL, URL.rstrip("/"), {}))
        with self.assertRaises(ValueError):
            scope(URL, ["https://outside.example/"], [])
        with self.assertRaises(ValueError):
            scope("http://fixture.example/", [], [])

    def test_request_policy_and_redirect(self):
        def request(url, method="GET", navigation=False, kind="image", status=200,
                    locked=False, initial=None, location=None, dns_failure=False):
            route = Mock()
            route.request.url = url
            route.request.method = method
            route.request.resource_type = kind
            route.request.frame.parent_frame = None
            route.request.is_navigation_request.return_value = navigation
            route.fetch.return_value.status = status
            route.fetch.return_value.headers = {"location": location} if location else {}
            blocked, diagnostic = Counter(), Counter()
            with patch("state_explorer.public_network", side_effect=ValueError("private") if dns_failure else None):
                route_request(route, URL, {URL}, set(), blocked, locked=locked,
                              initial=initial, diagnostics=diagnostic)
            return route, blocked, diagnostic
        for kwargs, reason in [
            ({"url": URL, "method": "POST"}, "non_read"),
            ({"url": URL, "locked": True, "navigation": True}, "ui_locked"),
            ({"url": URL + "other", "navigation": True}, "navigation"),
            ({"url": "https://outside.example/", "navigation": True,
              "initial": {"requests": [], "redirect": None}}, "navigation"),
            ({"url": "https://outside.example/other", "kind": "other"}, "external_resource"),
            ({"url": "https://cdn.example/image.png", "dns_failure": True}, "request_failed")]:
            route, blocked, diagnostic = request(**kwargs)
            route.abort.assert_called_once()
            route.fetch.assert_not_called()
            self.assertEqual(blocked[reason], 1)
            self.assertEqual(sum(diagnostic.values()), 1)
        for kind in ("script", "stylesheet", "image", "font", "media", "xhr", "fetch"):
            route, blocked, _ = request("https://cdn.example/resource", kind=kind, locked=True)
            route.fulfill.assert_called_once()
            self.assertFalse(blocked)
        route, blocked, _ = request(URL, navigation=True, status=302, location="/mobile")
        route.abort.assert_called_once()
        route.fulfill.assert_not_called()
        self.assertEqual(blocked["redirect"], 1)
        initial = {"requests": [], "redirect": None}
        route, blocked, _ = request(URL, navigation=True, status=302, location="/mobile", initial=initial)
        route.fulfill.assert_called_once_with(status=200, content_type="text/html", body="")
        route.abort.assert_not_called()
        self.assertEqual(initial["redirect"], URL + "mobile")
        self.assertEqual(initial["requests"], [URL])
        self.assertFalse(blocked)
        initial = {"requests": [], "redirect": None}
        route, blocked, _ = request(URL, navigation=True, status=302,
                                   location="https://outside.example/", initial=initial)
        self.assertEqual(blocked["redirect"], 1)
        self.assertIsNone(initial["redirect"])

    def test_resource_redirect_rechecks_destination_and_headers(self):
        route = Mock()
        route.request.url = "https://cdn.example/script"
        route.request.method = "GET"
        route.request.resource_type = "script"
        route.request.is_navigation_request.return_value = False
        route.request.headers = {"authorization": "not-forwarded", "cookie": "not-forwarded",
                                 "accept": "*/*"}
        first, final = Mock(), Mock()
        first.status, first.headers = 302, {"location": "https://assets.example/script.js"}
        final.status = 200
        route.fetch.side_effect = [first, final]
        with patch("state_explorer.public_network") as network:
            route_request(route, URL, {URL}, set(), Counter())
        self.assertEqual([c.args[0] for c in network.call_args_list],
                         ["https://cdn.example/script", "https://assets.example/script.js"])
        self.assertEqual(route.fetch.call_args.kwargs["headers"], {"accept": "*/*"})
        route.fulfill.assert_called_once_with(response=final)
        first.dispose.assert_called_once()
        final.dispose.assert_called_once()

        route.reset_mock()
        route.fetch.side_effect = [first]
        with patch("state_explorer.public_network", side_effect=[None, ValueError("private")]):
            blocked = Counter()
            route_request(route, URL, {URL}, set(), blocked)
        route.fetch.assert_called_once()
        route.fulfill.assert_not_called()
        route.abort.assert_called_once()
        self.assertEqual(blocked["request_failed"], 1)

    def test_exhausted_network_retry_blocks_read(self):
        route = Mock()
        route.request.url = URL
        route.request.method = "GET"
        route.request.resource_type = "document"
        route.request.is_navigation_request.return_value = True
        route.fetch.side_effect = ConnectionResetError()
        blocked = Counter()
        with patch("state_explorer.public_network"):
            route_request(route, URL, {URL}, set(), blocked)
        route.fetch.assert_called_once_with(max_redirects=0, max_retries=1, timeout=15000)
        route.abort.assert_called_once()
        route.fulfill.assert_not_called()
        self.assertEqual(blocked, {"request_failed": 1})


@unittest.skipUnless(os.environ.get("DESIGNMEMORY_BROWSER_TESTS") == "1", "browser fixture opt-in")
class BrowserExplorerTests(unittest.TestCase):
    def test_readiness_timeout_retains_signals_without_proposing_a_plan(self):
        from state_explorer import explore
        from web_graph_readiness import wait_exploration_ready

        def loader(route, *args, **kwargs):
            route.fulfill(status=200, content_type="text/html", body="<main>Loading...</main>")

        def short_wait(*args, **kwargs):
            kwargs["timeout"] = 2
            return wait_exploration_ready(*args, **kwargs)

        with patch("state_explorer.public_network"), \
                patch("state_explorer.route_request", side_effect=loader), \
                patch("state_explorer.wait_exploration_ready", side_effect=short_wait):
            graph = explore(URL, [], [], "pc", 5)
        self.assertEqual(graph["status"], "BLOCKED")
        self.assertEqual(graph["initial_attempt"]["stage"], "root_readiness")
        samples = graph["initial_attempt"]["readiness_samples"]
        self.assertTrue(samples[-1]["content_signals"]["loader"])
        self.assertFalse(samples[-1]["eligible"])
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "run"
            self.assertEqual(write_result(graph, output)["status"], "BLOCKED")
            self.assertFalse((output / "capture-plan.json").exists())

    def test_pc_and_mobile_observe_ui_navigation_and_generate_plan(self):
        from datetime import datetime, timezone
        from playwright.sync_api import sync_playwright
        from capture_quality import VIEWPORT
        html = """<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
        <a href="/next">Next</a><a href="/outside">Outside scope</a>
        <details><summary>More</summary><p>Observed panel</p></details>
        <form><button>Submit</button></form><button>Unknown action</button>"""
        next_html = """<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
        <h1>Next observed page</h1>"""
        next_url = URL + "next"
        allowed = {URL, next_url}
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                for device in ("pc", "mobile"):
                    with self.subTest(device=device):
                        locked = set()
                        def configure(context):
                            def route(r):
                                if context in locked or r.request.url not in allowed or r.request.method != "GET":
                                    r.abort()
                                else:
                                    r.fulfill(status=200, content_type="text/html",
                                              body=html if r.request.url == URL else next_html)
                            context.route("**/*", route)
                            context.on("close", lambda _: locked.discard(context))
                        policy = {"fixture": False, "hosts": {"fixture.example"}, "allowed_urls": allowed,
                                  "semantic_replay": True, "interaction_gate": True, "safe_ui": True,
                                  "viewport": VIEWPORT[device], "ui_network_guard": lambda page: locked.add(page.context)}
                        graph = run_graph(browser, playwright, device, URL, policy, configure,
                                          lambda page: None, max_seconds=35)
                        self.assertIsNone(graph["initial_error"])
                        self.assertTrue(any(n["url"] == next_url for n in graph["nodes"]))
                        self.assertTrue(any(e.get("to") and e.get("interaction", {}).get("effect_verified")
                                            for e in graph["edges"]))
                        self.assertTrue(any(e.get("to") and e.get("replay_steps") for e in graph["edges"]))
                        self.assertIn(URL + "outside", graph["nodes"][0]["candidate_stats"]["unapproved_navigation"])
                        self.assertTrue(all(n["url"] in allowed for n in graph["nodes"]))
                        self.assertTrue({"protected_control", "unclassified_intent"} <=
                                        {row["status"] for row in graph["nodes"][0]["ui_observations"]})
                        graph.update(schema_version=1, status="OBSERVED", entry_url=URL,
                                     allowed_urls=sorted(allowed), viewport=VIEWPORT[device],
                                     observed_at=datetime.now(timezone.utc).isoformat())
                        plan = draft_plan(encoded(graph))
                        self.assertTrue(any(d["disposition"] == "adopted" for d in plan["discoveries"]))
                        self.assertTrue(any(t["target_url"] == next_url for t in plan["tasks"]))
                        self.assertTrue(all(t["replay"] == "not_checked" for t in plan["tasks"]))
            finally:
                browser.close()


    def test_initial_mobile_redirect_and_public_cdn_rendering(self):
        from state_explorer import explore
        from playwright.sync_api import Route

        intermediate = URL + "entry"
        mobile = URL + "mobile"
        cdn = "https://cdn.example/render.js"
        asset = "https://assets.example/render.js"
        responses = {
            URL: (302, {"location": intermediate}, ""),
            intermediate: (200, {"content-type": "text/html"},
                           '<script>setTimeout(()=>location.replace("/mobile"),100)</script>'),
            mobile: (200, {"content-type": "text/html"},
                     '<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">'
                     '<main id="content">Loading...</main><script src="'+cdn+'"></script>'),
            cdn: (302, {"location": asset}, ""),
            asset: (200, {"content-type": "application/javascript"},
                    'document.getElementById("content").textContent="Rendered fixture";'),
        }
        visited = []
        original_fulfill = Route.fulfill

        def fetch(route, **kwargs):
            url = kwargs.get("url", route.request.url)
            visited.append(url)
            status, headers, body = responses.get(url, (404, {"content-type": "text/plain"}, ""))
            return type("FixtureResponse", (), {"status": status, "headers": headers,
                        "body": body, "dispose": lambda self: None})()

        def fulfill(route, *, response=None, **kwargs):
            if response is None:
                return original_fulfill(route, **kwargs)
            return original_fulfill(route, status=response.status, headers=response.headers, body=response.body)

        with patch("state_explorer.public_network"), patch.object(Route, "fetch", fetch), \
                patch.object(Route, "fulfill", fulfill):
            graph = explore(URL, [], [], "mobile", 25)
        self.assertEqual(graph["status"], "OBSERVED", graph.get("initial_error"))
        self.assertEqual(graph["requested_entry_url"], URL)
        self.assertEqual(graph["entry_url"], mobile)
        self.assertEqual(graph["allowed_urls"], [mobile])
        self.assertEqual(graph["initial_navigation"], [URL, intermediate, mobile])
        self.assertTrue({URL, intermediate, mobile, cdn, asset}.issubset(visited))
        self.assertEqual(graph["blocked_requests"].get("external_resource", 0), 0)
        plan = draft_plan(encoded(graph))
        self.assertEqual(plan["entry_url"], mobile)
        self.assertTrue(all(task["entry_url"] == mobile for task in plan["tasks"]))

    def test_formal_explorer_scan_motion_and_output(self):
        from state_explorer import explore
        html = """<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
        <style>body{margin:24px} #hover{display:block;width:160px;height:80px;
        background-color:rgb(30,60,90)} #hover:hover{background-color:rgb(200,80,40)}
        main{min-height:1800px}</style>
        <a id="hover" href="/next">Next</a><main>Scrollable document</main>
        <div style="position:fixed;bottom:0">Cookie consent
        <button onclick="this.parentElement.remove()">OK</button></div>"""
        next_url = URL + "next"
        next_html = """<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
        <h1>Next observed page</h1>"""

        # Exercise the formal orchestration, readiness, expanded scan and motion.
        # Substitute only the external transport; never use the public network.
        def fixture_transport(route, entry, documents, resources, blocked, *, locked=False, **kwargs):
            self.assertEqual(entry, URL)
            self.assertEqual(documents, {URL, next_url})
            self.assertEqual(resources, set())
            if locked or route.request.method != "GET" or route.request.url not in documents:
                route.abort()
            else:
                route.fulfill(status=200, content_type="text/html",
                              body=html if route.request.url == URL else next_html)

        with patch("state_explorer.public_network") as network, \
                patch("state_explorer.route_request", side_effect=fixture_transport):
            graph = explore(URL, [next_url], [], "pc", 75)
        network.assert_called_once_with(URL)
        self.assertEqual(graph["status"], "OBSERVED")
        self.assertIsNone(graph["initial_error"])
        self.assertTrue(graph["active_motion"])
        self.assertTrue(graph["expanded_scan_enabled"])
        scan = graph["expanded_scan"]
        self.assertEqual(scan["status"], "observed")
        self.assertTrue(scan["document_scroll_complete"])
        self.assertFalse(scan["coverage_complete"])
        self.assertTrue(any(p["status"] == "observed" and p["style_changes"]
                            for p in scan["hover_probes"]))
        self.assertTrue(any(n["url"] == next_url for n in graph["nodes"]))
        self.assertTrue(any(p["status"] == "observed" and p["action"]["action"] == "hover"
                            for p in graph["motion_probes"]))
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "run"
            self.assertEqual(write_result(graph, output)["status"], "VALID_DRAFT")
            self.assertEqual(validate_files(output / "capture-plan.json")["status"], "VALID_DRAFT")
            plan = json.loads((output / "capture-plan.json").read_text(encoding="utf-8"))
            self.assertTrue(any(t["kind"] == "recording" and t["steps"] and
                                t["steps"][-1]["action"] == "hover" for t in plan["tasks"]))
            self.assertFalse((output / "approval.json").exists())


if __name__ == "__main__":
    unittest.main()
