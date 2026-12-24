"""Small isolated collection fixtures; no external site or OBS recording."""
import copy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from capture_execute import execute, observed_path
from capture_plan import validate_files
from web_plan import draft_plan
from material_gate import check_scope, make_reference, require_analysis_material
from capture_quality import VIEWPORT

ROOT = Path(__file__).resolve().parents[2]
URL = "https://fixture.example/"
STAMP = "2026-12-09T12:00:00+00:00"


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def plan_for(device="pc"):
    plan = json.loads((ROOT / "templates/capture-plan-template.json").read_text(encoding="utf-8"))
    plan.update(plan_id="fixture-" + device, device=device, entry_url=URL, allowed_urls=[URL],
                viewport={"width": 24, "height": 16})
    for task in plan["tasks"]:
        task.update(entry_url=URL, target_url=URL)
    return plan


def save_plan(job, plan):
    path = write(job / "capture-plan.json", plan)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    write(job / "approval.json", {"schema_version": 1, "plan_id": plan["plan_id"], "revision": plan["revision"],
          "plan_sha256": digest, "approved_by": "synthetic fixture", "approved_at": STAMP,
          "approval_reference": "fixture approval only"})
    return digest


def review_result(job, plan, digest, task, material, trace, **extra):
    result = {"schema_version": 1, "plan_sha256": digest, "task_id": task["id"],
              "material": make_reference(job, material), "trace": make_reference(job, trace)}
    result["review"] = {"reviewer": "synthetic test", "reviewed_at": STAMP,
        "note": "Fixture expectations only", "rights_reference": "locally generated synthetic fixture",
        "registration_note": "fixture existing role", "state": task["state"],
        "variant": task["variant"], "region": task["region"], "conditions_confirmed": True,
        "registration_eligible": True, "material_sha256": result["material"]["sha256"],
        "trace_sha256": result["trace"]["sha256"], **extra}
    return write(job / "results" / (task["id"] + ".json"), result)


class GateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.job = self.root / "pc"
        self.plan = plan_for()
        self.digest = save_plan(self.job, self.plan)
        self.scope = write(self.root / "scope.json", {"schema_version": 1, "approved_by": "synthetic",
                           "approved_at": STAMP, "approval_reference": "fixture scope",
                           "plans": [{"plan": "pc/capture-plan.json", "sha256": self.digest}]})
        self.batch = self.job / "captures" / "home-normal"
        self.batch.mkdir(parents=True)
        self.image = self.batch / "desktop.png"
        Image.new("RGB", (24, 16), (30, 60, 90)).save(self.image)
        image_hash = make_reference(self.batch, self.image)["sha256"]
        self.asset = {"path": self.image.name, "role": "desktop", "viewport": self.plan["viewport"],
                      "scroll": {"y": 0, "document_height": 16}, "captured_at": STAMP,
                      "visual_review": {"state": "normal", "sha256": image_hash, "url": URL,
                                        "cookie": "absent", "overlay": "absent", "note": "fixture"}}
        self.manifest = write(self.batch / "manifest.json", {"device": "pc", "url": URL,
                              "requested_url": URL, "assets": [self.asset], "errors": []})
        self.trace_data = {"plan_sha256": self.digest, "capture_set_id": "home-normal", "device": "pc",
                           "viewport": self.plan["viewport"], "status": "observed", "entry_url": URL,
                           "target_url": URL, "observed_state": "normal fixture", "captured_at": STAMP,
                           "steps": [], "assets": {self.image.name: {"sha256": image_hash,
                           **{k: self.asset[k] for k in ("role", "viewport", "scroll", "captured_at")}}}}
        self.trace = write(self.batch / "trace.json", self.trace_data)
        self.refresh_results()

    def refresh_results(self):
        for task in self.plan["tasks"]:
            if task["kind"] != "recording":
                review_result(self.job, self.plan, self.digest, task, self.manifest, self.trace)

    def status(self, expected):
        result = check_scope(self.scope)
        self.assertEqual(result["status"], expected, result)
        return result

    def test_full_page_equivalent_and_detail_same_set(self):
        self.status("READY_TO_ANALYZE")
        self.assertTrue(all(t["status"] == "PASS" for t in check_scope(self.scope)["plans"][0]["tasks"]))

    def test_delegated_request_scope_still_requires_material(self):
        receipt = self.job / "approval.json"
        record = json.loads(receipt.read_bytes())
        record.update(approval_basis="delegated_request", approved_by="synthetic agent",
                      approval_reference="fixture request scope")
        write(receipt, record)
        scope = json.loads(self.scope.read_bytes())
        scope.update(approval_basis="delegated_request", approved_by="synthetic agent",
                     approval_reference="fixture request scope")
        write(self.scope, scope)
        self.status("READY_TO_ANALYZE")
        scope["approval_basis"] = "unknown"
        write(self.scope, scope)
        with self.assertRaises(ValueError):
            check_scope(self.scope)
        scope["approval_basis"] = "delegated_request"
        write(self.scope, scope)
        (self.job / "results" / "home-full.json").unlink()
        self.status("BLOCKED")

    def test_missing_review_and_tamper(self):
        path = self.job / "results" / "home-full.json"
        original = path.read_bytes()
        result = json.loads(original)
        result["review"] = None
        write(path, result)
        self.status("BLOCKED")
        path.write_bytes(original)
        Image.new("RGB", (24, 16), (20, 60, 90)).save(self.image)
        self.status("BLOCKED")

    def test_changed_approval_and_scope(self):
        original = (self.job / "capture-plan.json").read_bytes()
        (self.job / "capture-plan.json").write_bytes(original + b"\n")
        self.status("BLOCKED")
        (self.job / "capture-plan.json").write_bytes(original)
        scope = json.loads(self.scope.read_bytes())
        scope["plans"].append({"plan": "mobile/capture-plan.json", "sha256": "0" * 64})
        write(self.scope, scope)
        self.status("BLOCKED")

    def test_geometry_review_and_separate_acquisition_block(self):
        self.asset["scroll"]["document_height"] = 32
        write(self.manifest, {"device": "pc", "url": URL, "requested_url": URL,
                              "assets": [self.asset], "errors": []})
        self.refresh_results()
        self.status("BLOCKED")
        self.asset["scroll"]["document_height"] = 16
        write(self.manifest, {"device": "pc", "url": URL, "requested_url": URL,
                              "assets": [self.asset], "errors": []})
        self.refresh_results()
        duplicate_trace = write(self.batch / "second-trace.json", self.trace_data)
        review_result(self.job, self.plan, self.digest, self.plan["tasks"][1], self.manifest, duplicate_trace)
        self.status("BLOCKED")

    def test_unconfirmed_registration_and_path_escape(self):
        path = self.job / "results" / "home-detail.json"
        data = json.loads(path.read_bytes())
        data["review"]["registration_eligible"] = False
        write(path, data)
        self.status("BLOCKED")
        self.refresh_results()
        data = json.loads(path.read_bytes())
        data["material"]["path"] = "../scope.json"
        write(path, data)
        self.status("BLOCKED")

    def test_analysis_bound_to_exact_approved_material_and_device(self):
        resource = {"source_url": URL, "device": "pc"}
        analysis = {"analysis_version": 3, "evidence": [{"sha256": self.asset["visual_review"]["sha256"]}]}
        require_analysis_material(self.scope, resource, analysis)
        for bad in ({"source_url": URL + "other", "device": "pc"}, {"source_url": URL, "device": "mobile"}):
            with self.assertRaises(ValueError):
                require_analysis_material(self.scope, bad, analysis)
        analysis["evidence"][0]["sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            require_analysis_material(self.scope, resource, analysis)

    def test_scroll_draft_requires_framing_before_handoff(self):
        graph = {"schema_version": 1, "status": "OBSERVED", "device": "mobile", "root": "s0",
                 "viewport": VIEWPORT["mobile"], "entry_url": URL, "allowed_urls": [URL], "observed_at": STAMP,
                 "nodes": [{"id": "s0", "key": "a" * 64, "url": URL, "path": []}],
                 "motion_probes": [{"from": "s0", "status": "observed", "scroll_delta": 525,
                                    "action": {"action": "scroll", "target": "@page"}}],
                 "discoveries": [{"id": "motion", "phenomenon": "sampled_scroll",
                                  "evidence": [{"ref": "graph.json#/motion_probes/0"}]}]}
        job = self.root / "mobile"
        plan = draft_plan(write(job / "graph.json", graph).read_bytes())
        task = next(t for t in plan["tasks"] if t["kind"] == "recording")
        self.assertEqual(task["steps"][0]["action"], "swipe")
        save_plan(job, plan)
        self.assertEqual(validate_files(job / "capture-plan.json")["status"], "VALID_DRAFT")
        with self.assertRaisesRegex(ValueError, "scroll input or end condition"):
            execute(job, [], [])
        self.assertFalse((job / "recording-handoff.json").exists())
        task["required"] = False
        plan["static_only_reason"] = "Motion optional"
        save_plan(job, plan)
        self.assertFalse(execute(job, [], [])["recording_handoff"])
        task["end_condition"] = "Compact header visible with the first card fully in view"
        save_plan(job, plan)
        self.assertFalse(execute(job, [], [])["recording_handoff"])
        task["steps"][0]["target"] = "Short upward swipe over the page body"
        save_plan(job, plan)
        self.assertTrue(execute(job, [], [])["recording_handoff"])
        self.assertEqual(json.loads((job / "recording-handoff.json").read_bytes())["tasks"], [task])

    def test_recording_handoff_rejects_stale_revision_when_scroll_becomes_pending(self):
        job = self.root / "revised-mobile"
        plan = plan_for("mobile")
        task = copy.deepcopy(plan["tasks"][0])
        task.update(id="motion", required=False, kind="recording", capture_set_id=None,
                    end_condition="Compact header and first card fully visible",
                    steps=[{"action": "swipe", "target": "Short upward swipe over the page body",
                            "locator": None, "identity_sha256": None, "expected_url": URL,
                            "expected_state": "Card visible", "timeout_ms": 1000}])
        plan["tasks"].append(task)
        plan["static_only_reason"] = "Motion optional"
        digest = save_plan(job, plan)
        self.assertTrue(execute(job, [], [])["recording_handoff"])
        handoff = job / "recording-handoff.json"
        original = handoff.read_bytes()
        self.assertEqual(json.loads(original)["plan_sha256"], digest)
        self.assertTrue(execute(job, [], [])["recording_handoff"])
        (job / "previous-plan.json").write_bytes((job / "capture-plan.json").read_bytes())
        plan.update(revision=2, previous_plan_sha256=digest,
                    revision_reason="Framing requires another trial",
                    changed_tasks=[{"task_id": task["id"], "reason": "Reopen framing"}])
        task["end_condition"] = "Pending: define the intended resting composition after a trial input."
        revised_digest = save_plan(job, plan)
        self.assertNotEqual(revised_digest, digest)
        self.assertEqual(validate_files(job / "capture-plan.json", job / "approval.json",
                                        job / "previous-plan.json")["status"], "APPROVAL_RECORD_MATCHED")
        with self.assertRaisesRegex(ValueError, "existing recording handoff differs"):
            execute(job, [], [])
        self.assertEqual(handoff.read_bytes(), original)
        # The same approved r2 in a new job has no usable recording task.
        fresh = self.root / "fresh-mobile"
        fresh.mkdir()
        for name in ("capture-plan.json", "approval.json", "previous-plan.json"):
            (fresh / name).write_bytes((job / name).read_bytes())
        self.assertFalse(execute(fresh, [], [])["recording_handoff"])
        self.assertFalse((fresh / "recording-handoff.json").exists())

    def test_scroll_review_requires_observed_input_and_matching_framing(self):
        from material_gate import verify_review, verify_trace
        task = copy.deepcopy(self.plan["tasks"][0])
        task.update(kind="recording", capture_set_id=None, end_condition="First card fully visible",
                    steps=[{"action": "scroll", "target": "Wheel over body", "expected_url": URL, "expected_state": "Card visible",
                            "identity_sha256": None, "timeout_ms": 1000}])
        step = {"action": "scroll", "url": URL, "state": "Card visible", "elapsed_ms": 250}
        self.trace_data["steps"] = [step]
        with self.assertRaisesRegex(ValueError, "actual scroll input"):
            verify_trace(self.trace_data, self.plan, task, self.digest)
        step.update(input="Wheel down 120 CSS px", settled_view="First card visible")
        verify_trace(self.trace_data, self.plan, task, self.digest)
        result = json.loads((self.job / "results" / (task["id"] + ".json")).read_bytes())
        review = result["review"]
        review.update(framing_confirmed=True, reviewed_end_condition="Different target", framing_note="Checked")
        with self.assertRaisesRegex(ValueError, "planned end condition"):
            verify_review(review, result, task)
        review.update(reviewed_end_condition=task["end_condition"], framing_confirmed=False,
                      framing_note="Passed card and bounced back")
        with self.assertRaisesRegex(ValueError, "overshoot"):
            verify_review(review, result, task)
        review.update(framing_confirmed=True, framing_note="Card remained visible through settling")
        verify_review(review, result, task)

    def test_recording_handoff_and_gate(self):
        task = copy.deepcopy(self.plan["tasks"][0])
        task.update(id="motion", kind="recording", capture_set_id=None, quality_conditions=["60fps"],
                    steps=[])
        self.plan["tasks"].append(task)
        self.plan["static_only_reason"] = None
        self.digest = save_plan(self.job, self.plan)
        scope = json.loads(self.scope.read_bytes())
        scope["plans"][0]["sha256"] = self.digest
        write(self.scope, scope)
        self.trace_data["plan_sha256"] = self.digest
        write(self.trace, self.trace_data)
        self.refresh_results()
        # Empty selected set: handoff only. Must not recapture approved PNGs.
        self.assertTrue(execute(self.job, [], [])["recording_handoff"])
        handoff = json.loads((self.job / "recording-handoff.json").read_bytes())
        self.assertEqual(handoff["tasks"], [task])
        self.assertEqual(handoff["plan_sha256"], self.digest)
        self.status("BLOCKED")
        clip = self.job / "clip.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                        "color=c=blue:s=24x16:r=60:d=0.2", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                        str(clip)], check=True, capture_output=True, timeout=30)
        trace = copy.deepcopy(self.trace_data)
        trace.update(capture_set_id=None, environment={"platform": "Windows", "runner": "Local Codex",
            "method": "OBS WGC", "obs_version": "synthetic fixture", "chrome_version": "fixture",
            "encoder": "fixture", "gpu": "fixture", "display": "fixture", "quality_note": "fixture", "fps": 60},
            time_basis="operation_log_unsynced")
        trace_path = write(self.job / "motion-trace.json", trace)
        kwargs = {"playback_reviewed": False, "audio_reviewed": False, "cookie": "absent", "overlay": "absent"}
        review_result(self.job, self.plan, self.digest, task, clip, trace_path, **kwargs)
        self.status("BLOCKED")
        kwargs["playback_reviewed"] = True
        review_result(self.job, self.plan, self.digest, task, clip, trace_path, **kwargs)
        self.status("READY_TO_ANALYZE")
        analysis = {"analysis_version": 4, "capture": {"url": URL, "end_url": URL}}
        require_analysis_material(self.scope, {"source_url": URL, "device": "pc"}, analysis, clip)
        # Exercise the actual v4 append CLI with a Gate-approved synthetic clip.
        from designmemory import register
        from markdown_format import analysis_name, read_md, resource_name
        from dynamic_analysis import inspect
        root = self.root / "repo"
        for rel in ("library", "library/references", "library/references/web",
                    "library/references/web/pc", "library/references/web/mobile",
                    "library/references/game", "library/references/graphics",
                    "library/references/video", "library/creations", "library/knowledge"):
            folder = root / rel
            folder.mkdir(parents=True, exist_ok=True)
            (folder / (folder.name + "_index.md")).write_text("# fixture\n", encoding="utf-8")
        registered = register(root, self.manifest, True)
        folder = root / registered["path"]
        resource, _ = read_md(folder / resource_name(folder))
        last = inspect(clip)["frame_count"] - 1
        analysis.update(resource_id=resource["id"], source_commit="a"*64, analyst="synthetic fixture",
                        model=None, samples=[0,last], actions=[],
                        elements=[{"id":"surface","name":"Blue surface","genre":"visual-design",
                                   "trigger":None,"states":[{"frame":0,"observation":"Synthetic blue frame"},
                                                           {"frame":last,"observation":"Synthetic blue frame"}],
                                   "audio_observation":None,"interpretation":"Constant surface",
                                   "application":"Synthetic fixture only","constraints":"No motion inferred"}],
                        limitations=["Generated clip, not an OBS recording."])
        analysis["capture"].update(sha256=make_reference(self.job,clip)["sha256"],
                                   captured_at=STAMP, device="desktop", method="synthetic fixture",
                                   review={"state":"normal","cookie":"absent","overlay":"absent",
                                           "note":"Synthetic fixture oracle"},
                                   playback_reviewed=True, audio_reviewed=False)
        analysis_manifest = write(self.job/"analysis.json",analysis)
        args = [sys.executable,str(ROOT/"tools/analyze.py"),"--root",str(root),"append",
                "--manifest",str(analysis_manifest),"--material-scope",str(self.scope),"--clip",str(clip)]
        analysis_path = folder/analysis_name(folder)
        for apply, expected in (([], "PLAN"), (["--apply"], "APPENDED"), (["--apply"], "UNCHANGED")):
            proc = subprocess.run(args+apply,capture_output=True,text=True,encoding="utf-8",timeout=60)
            self.assertEqual(proc.returncode,0,proc.stdout+proc.stderr)
            self.assertEqual(json.loads(proc.stdout)["status"],expected)
            if not apply:
                self.assertFalse(analysis_path.exists())
        saved = analysis_path.read_bytes()
        run = read_md(analysis_path)[0]["runs"][0]
        self.assertEqual((folder/run["media"]["path"]).read_bytes(),clip.read_bytes())
        self.assertEqual(read_md(folder/resource_name(folder))[0],resource)
        trace["environment"]["runner"] = "Cloud"
        write(trace_path, trace)
        review_result(self.job, self.plan, self.digest, task, clip, trace_path, **kwargs)
        self.status("BLOCKED")
        proc = subprocess.run(args+["--apply"],capture_output=True,text=True,encoding="utf-8",timeout=60)
        self.assertNotEqual(proc.returncode,0,proc.stdout)
        self.assertEqual(analysis_path.read_bytes(),saved)

    def test_analysis_cli_requires_complete_scope(self):
        result = subprocess.run([sys.executable, str(ROOT / "tools" / "analyze.py"), "append",
                                 "--manifest", str(self.manifest)], capture_output=True,
                                text=True, timeout=30)
        self.assertEqual(result.returncode, 2)
        self.assertIn("--material-scope", result.stderr)

    def test_no_approval_no_capture(self):
        (self.job / "approval.json").unlink()
        with patch("capture_execute.capture") as capture:
            with self.assertRaises(ValueError):
                execute(self.job, [], None)
            capture.assert_not_called()


@unittest.skipUnless(os.environ.get("DESIGNMEMORY_BROWSER_TESTS") == "1", "browser fixture opt-in")
class CollectionBrowserTests(unittest.TestCase):
    def test_real_capture_path_pending_until_review(self):
        from capture_execute import approved_job
        html = """<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
        <style>body{background:#123456;color:white;margin:20px}</style><main>Fixture</main>
        <div style="position:fixed;bottom:0">Cookie consent
        <button onclick="this.parentElement.remove()">OK</button></div>"""
        with tempfile.TemporaryDirectory() as temp:
            job = Path(temp) / "pc"
            plan = plan_for()
            plan["viewport"] = VIEWPORT["pc"]
            digest = save_plan(job, plan)
            def transport(route, entry, documents, resources, blocked, *, locked=False, **kwargs):
                if route.request.url == URL and route.request.method == "GET" and not locked:
                    route.fulfill(status=200, content_type="text/html", body=html)
                else:
                    route.abort()
            with patch("capture_web.public_network", side_effect=lambda url: url), \
                    patch("capture_execute.route_request", side_effect=transport):
                collected = execute(job, [], None)
            self.assertEqual(collected["status"], "PENDING_REVIEW", collected)
            self.assertEqual(approved_job(job)[1], digest)
            batch = job / "captures" / "home-normal"
            manifest_path = batch / "manifest.json"
            manifest = json.loads(manifest_path.read_bytes())
            self.assertEqual(len(manifest["assets"]), 1)
            self.assertEqual(manifest["assets"][0]["visual_review"]["state"], "pending")
            self.assertEqual(manifest["assets"][0]["visual_review"]["cookie"], "accepted")
            scope = write(Path(temp) / "scope.json", {"schema_version": 1, "approved_by": "fixture",
                          "approved_at": STAMP, "approval_reference": "fixture scope",
                          "plans": [{"plan": "pc/capture-plan.json", "sha256": digest}]})
            self.assertEqual(check_scope(scope)["status"], "BLOCKED")
            manifest["assets"][0]["visual_review"].update(state="normal", overlay="absent",
                                                        note="synthetic known fixture")
            write(manifest_path, manifest)
            for task in plan["tasks"]:
                review_result(job, plan, digest, task, manifest_path, batch / "trace.json")
            result = check_scope(scope)
            self.assertEqual(result["status"], "READY_TO_ANALYZE", result)
            before = (batch / "trace.json").read_bytes()
            self.assertEqual(execute(job, [], None)["status"], "BLOCKED")
            self.assertEqual((batch / "trace.json").read_bytes(), before)

    def test_observed_graph_route_replayed_in_capture_context(self):
        from playwright.sync_api import sync_playwright
        from web_state_graph import run_graph
        from web_plan import draft_plan
        target = URL + "next"
        pages = {
            URL: """<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
                <main><a id="next" href="/next">Next fixture</a></main>""",
            target: """<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
                <main><h1>Observed destination</h1></main>"""}
        allowed = set(pages)

        def respond(route):
            if route.request.method == "GET" and route.request.url in allowed:
                route.fulfill(status=200, content_type="text/html", body=pages[route.request.url])
            else:
                route.abort()

        policy = {"fixture": False, "hosts": {"fixture.example"}, "allowed_urls": allowed,
                  "semantic_replay": True, "interaction_gate": True, "safe_ui": True,
                  "viewport": VIEWPORT["pc"]}
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                graph = run_graph(browser, playwright, "pc", URL, policy,
                                  lambda context: context.route("**/*", respond),
                                  lambda page: None, max_seconds=25)
            finally:
                browser.close()
        self.assertIsNone(graph["initial_error"], graph["initial_error"])
        self.assertTrue(any(n["url"] == target for n in graph["nodes"]))
        graph.update(schema_version=1, status="OBSERVED", entry_url=URL, allowed_urls=sorted(allowed),
                     viewport=VIEWPORT["pc"], observed_at=STAMP)
        with tempfile.TemporaryDirectory() as temp:
            job = Path(temp) / "pc"
            raw_graph = write(job / "graph.json", graph)
            plan = draft_plan(raw_graph.read_bytes())
            digest = save_plan(job, plan)
            task = next(t for t in plan["tasks"] if t["target_url"] == target)
            self.assertTrue(task["steps"])
            self.assertEqual(task["steps"][0]["action"], "click")
            with patch("capture_web.public_network", side_effect=lambda url: url), \
                    patch("capture_execute.route_request", side_effect=lambda route, *args, **kwargs: respond(route)):
                result = execute(job, [], [task["capture_set_id"]])
            self.assertEqual(result["status"], "PENDING_REVIEW", result)
            batch = job / "captures" / task["capture_set_id"]
            trace = json.loads((batch / "trace.json").read_bytes())
            self.assertEqual(trace["status"], "observed")
            self.assertEqual(trace["entry_url"], URL)
            self.assertEqual(trace["target_url"], target)
            self.assertEqual(trace["observed_state"], task["state"])
            self.assertEqual(trace["steps"][0]["url"], target)
            self.assertEqual(trace["steps"][0]["identity_sha256"], task["steps"][0]["identity_sha256"])
            self.assertTrue(trace["steps"][0]["interaction"]["input_sent"])
            manifest_path = batch / "manifest.json"
            manifest = json.loads(manifest_path.read_bytes())
            self.assertTrue(manifest["assets"])
            for asset in manifest["assets"]:
                asset["visual_review"].update(state="normal", cookie="absent", overlay="absent",
                                              note="synthetic known destination fixture")
            write(manifest_path, manifest)
            for item in plan["tasks"]:
                if item["capture_set_id"] == task["capture_set_id"]:
                    review_result(job, plan, digest, item, manifest_path, batch / "trace.json")
            from material_gate import check_job
            checked = check_job(job, digest)
            self.assertEqual(checked["status"], "BLOCKED")  # other required sets remain uncollected
            selected = [r for r in checked["tasks"] if r["task_id"] in
                        {t["id"] for t in plan["tasks"] if t["capture_set_id"] == task["capture_set_id"]}]
            self.assertTrue(selected and all(r["status"] == "PASS" for r in selected), selected)


if __name__ == "__main__":
    unittest.main()
