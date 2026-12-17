"""Regression tests for the plan contract, not browser execution."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from capture_plan import validate_files, validate_plan


class CapturePlanTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((ROOT / "templates/capture-plan-template.json").read_text(encoding="utf-8"))
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def write(self, name, value):
        path = self.root / name
        path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
        return path

    def approval(self, path, plan):
        return self.write("approval.json", {
            "schema_version": 1, "plan_id": plan["plan_id"], "revision": plan["revision"],
            "plan_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "approved_by": "synthetic", "approved_at": "2026-12-09T00:00:00+00:00",
            "approval_reference": "synthetic-test-only"})

    def discovery(self):
        self.plan["evidence"] = [{"id": "graph", "source": "synthetic graph",
                                  "sha256": "a" * 64, "json_pointer": "/discoveries/0",
                                  "observed_at": "2026-12-09T00:00:00Z"}]
        self.plan["discoveries"] = [{"id": "candidate", "evidence_ids": ["graph"],
                                     "disposition": "adopted", "reason": "compare",
                                     "task_ids": ["home-full"], "duplicate_of": None}]
        self.plan["tasks"][0]["discovery_ids"] = ["candidate"]

    def test_draft_and_exact_approval(self):
        path = self.write("plan.json", self.plan)
        self.assertEqual(validate_files(path)["status"], "VALID_DRAFT")
        receipt = self.approval(path, self.plan)
        self.assertEqual(validate_files(path, receipt)["status"], "APPROVAL_RECORD_MATCHED")
        path.write_bytes(path.read_bytes() + b" ")
        with self.assertRaises(ValueError):
            validate_files(path, receipt)

    def test_delegated_request_record_preserves_exact_binding(self):
        path = self.write("plan.json", self.plan)
        receipt = self.approval(path, self.plan)
        data = json.loads(receipt.read_bytes())
        data.update(approval_basis="delegated_request", approved_by="synthetic agent",
                    approval_reference="fixture request scope")
        self.write(receipt.name, data)
        self.assertEqual(validate_files(path, receipt)["status"], "APPROVAL_RECORD_MATCHED")
        data["approval_basis"] = "unknown"
        self.write(receipt.name, data)
        with self.assertRaises(ValueError):
            validate_files(path, receipt)
        data["approval_basis"] = "delegated_request"
        data["plan_sha256"] = "0" * 64
        self.write(receipt.name, data)
        with self.assertRaises(ValueError):
            validate_files(path, receipt)

    def test_recording_and_discovery(self):
        self.discovery()
        self.plan["tasks"][0].update(kind="recording", capture_set_id=None)
        self.plan["static_only_reason"] = None
        self.plan["tasks"][0]["evidence_ids"] = ["graph"]
        self.plan["tasks"][0]["replay"] = "confirmed"
        validate_plan(self.plan)

    def test_reject_invalid_contracts(self):
        mutations = [
            lambda p: p.update(schema_version=2),
            lambda p: p.update(revision=True),
            lambda p: p.update(status="READY_TO_ANALYZE"),
            lambda p: p.update(static_only_reason=None),
            lambda p: p.update(tasks=[]),
            lambda p: p["tasks"][0].update(required="true"),
            lambda p: [t.update(required=False) for t in p["tasks"]],
            lambda p: p["tasks"][0].update(id=p["tasks"][1]["id"]),
            lambda p: p["tasks"][0].update(target_url="https://other.invalid/"),
            lambda p: p["tasks"][0].update(evidence_ids=["missing"]),
            lambda p: p["tasks"][0].update(replay="confirmed"),
            lambda p: p["allowed_urls"].append("https://other.invalid/"),
            lambda p: p["allowed_urls"].append("https://user@example.invalid/"),
            lambda p: p.update(previous_plan_sha256="a" * 64),
            lambda p: p["tasks"][0].update(discovery_ids=["missing"]),
            lambda p: p["tasks"][0].update(kind="recording"),
        ]
        for index, mutate in enumerate(mutations):
            with self.subTest(index=index):
                plan = copy.deepcopy(self.plan)
                mutate(plan)
                with self.assertRaises(ValueError):
                    validate_plan(plan)

    def test_discovery_mapping_and_duplicate(self):
        self.discovery()
        validate_plan(self.plan)
        self.plan["discoveries"][0]["task_ids"] = []
        with self.assertRaises(ValueError):
            validate_plan(self.plan)
        self.plan["tasks"][0]["discovery_ids"] = []
        self.plan["discoveries"][0].update(disposition="duplicate", duplicate_of="candidate")
        with self.assertRaises(ValueError):
            validate_plan(self.plan)

    def test_revision_keeps_discoveries_and_requires_new_approval(self):
        self.discovery()
        old = self.write("old.json", self.plan)
        receipt = self.approval(old, self.plan)
        self.plan.update(revision=2, previous_plan_sha256=hashlib.sha256(old.read_bytes()).hexdigest(),
                         revision_reason="synthetic revision")
        new = self.write("new.json", self.plan)
        with self.assertRaises(ValueError):
            validate_files(new)
        with self.assertRaises(ValueError):
            validate_files(new, receipt, old)
        self.assertEqual(validate_files(new, self.approval(new, self.plan), old)["status"], "APPROVAL_RECORD_MATCHED")
        self.plan["tasks"].pop()
        new = self.write("new.json", self.plan)
        with self.assertRaises(ValueError):
            validate_files(new, previous_path=old)
        self.plan["changed_tasks"] = [{"task_id": "home-detail", "reason": "synthetic removal"}]
        new = self.write("new.json", self.plan)
        self.assertEqual(validate_files(new, previous_path=old)["status"], "VALID_DRAFT")
        self.plan["discoveries"] = []
        self.plan["tasks"][0]["discovery_ids"] = []
        new = self.write("new.json", self.plan)
        with self.assertRaises(ValueError):
            validate_files(new, previous_path=old)

    def test_operation_path(self):
        target = "https://example.invalid/#panel"
        self.plan["allowed_urls"].append(target)
        task = self.plan["tasks"][0]
        task["capture_set_id"] = "panel-open"
        task["target_url"] = target
        task["steps"] = [{"action": "click", "target": "open panel", "locator": "role button name Open",
                          "identity_sha256": None, "expected_url": target,
                          "expected_state": "panel open", "timeout_ms": 5000}]
        validate_plan(self.plan)
        task["steps"][0]["locator"] = None
        with self.assertRaises(ValueError):
            validate_plan(self.plan)
        task["steps"][0]["locator"] = "role button name Open"
        task["steps"][0]["expected_url"] = self.plan["entry_url"]
        with self.assertRaises(ValueError):
            validate_plan(self.plan)

    def test_strict_ids_and_hashes(self):
        self.discovery()
        for key, value in (("plan_id", "example\n"),):
            plan = copy.deepcopy(self.plan)
            plan[key] = value
            with self.assertRaises(ValueError):
                validate_plan(plan)
        self.plan["evidence"][0]["sha256"] += "\n"
        with self.assertRaises(ValueError):
            validate_plan(self.plan)

    def test_json_pointer_contract(self):
        self.discovery()
        for pointer in ("", "/a~1b/~0", "/line\n"):
            with self.subTest(pointer=pointer):
                self.plan["evidence"][0]["json_pointer"] = pointer
                validate_plan(self.plan)
        for pointer in ("\n", "no-slash", "/bad~2", "/bad~\n"):
            with self.subTest(pointer=pointer):
                self.plan["evidence"][0]["json_pointer"] = pointer
                with self.assertRaises(ValueError):
                    validate_plan(self.plan)

    def test_capture_sets(self):
        plan = copy.deepcopy(self.plan)
        plan["tasks"][1]["state"] = "different state"
        with self.assertRaises(ValueError):
            validate_plan(plan)
        plan["tasks"][1]["capture_set_id"] = "different-state"
        validate_plan(plan)
        plan["tasks"][1].update(kind="variant_image", variant=None)
        with self.assertRaises(ValueError):
            validate_plan(plan)
        plan["tasks"][1]["variant"] = "observed variant"
        validate_plan(plan)
        plan["tasks"][1]["capture_set_id"] = None
        with self.assertRaises(ValueError):
            validate_plan(plan)

    def test_revision_identity_and_evidence(self):
        self.discovery()
        old = self.write("old.json", self.plan)
        self.plan.update(revision=2, previous_plan_sha256=hashlib.sha256(old.read_bytes()).hexdigest(),
                         revision_reason="synthetic revision")
        for mutate in (
            lambda p: p["viewport"].update(width=1200),
            lambda p: p["evidence"][0].update(sha256="b" * 64),
            lambda p: (p["evidence"].append(dict(p["evidence"][0], id="new-graph")),
                       p["discoveries"][0].update(evidence_ids=["new-graph"])),
        ):
            plan = copy.deepcopy(self.plan)
            mutate(plan)
            with self.assertRaises(ValueError):
                validate_files(self.write("new.json", plan), previous_path=old)
        plan = copy.deepcopy(self.plan)
        plan["entry_url"] = "https://other.invalid/"
        plan["allowed_urls"] = [plan["entry_url"]]
        for task in plan["tasks"]:
            task.update(entry_url=plan["entry_url"], target_url=plan["entry_url"])
        plan["changed_tasks"] = [{"task_id": task["id"], "reason": "changed origin"} for task in plan["tasks"]]
        with self.assertRaises(ValueError):
            validate_files(self.write("new.json", plan), previous_path=old)
        self.plan["evidence"].append(dict(self.plan["evidence"][0], id="new-graph"))
        self.plan["discoveries"][0]["evidence_ids"].append("new-graph")
        self.assertEqual(validate_files(self.write("new.json", self.plan), previous_path=old)["status"], "VALID_DRAFT")

    def test_duplicate_json_and_cli_exit(self):
        path = self.root / "bad.json"
        path.write_text('{"schema_version": 1, "schema_version": 1}', encoding="utf-8")
        result = subprocess.run([sys.executable, str(ROOT / "tools/capture_plan.py"), str(path)],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("INVALID", result.stderr)
        valid = subprocess.run([sys.executable, str(ROOT / "tools/capture_plan.py"),
                                str(self.write("plan.json", self.plan))], capture_output=True, text=True)
        self.assertEqual(valid.returncode, 0)
        self.assertEqual(json.loads(valid.stdout)["status"], "VALID_DRAFT")


if __name__ == "__main__":
    unittest.main()
