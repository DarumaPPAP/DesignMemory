import json
import tempfile
import unittest
from pathlib import Path
import sys

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from designmemory import register, sha
from markdown_format import read_md, resource_name, analysis_name
from analyze import append, validate_all


class AnalysisTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "repo"
        for rel in ("library", "library/references", "library/references/web",
                    "library/references/game", "library/references/graphics",
                    "library/references/video", "library/creations", "library/knowledge"):
            folder = self.root / rel
            folder.mkdir(parents=True, exist_ok=True)
            (folder / (folder.name + "_index.md")).write_text("# fixture\n", encoding="utf-8")
        self.capture = Path(self.tmp.name) / "capture"
        self.capture.mkdir()
        Image.new("RGB", (20, 10), "blue").save(self.capture / "desktop.png")
        manifest = self.capture / "manifest.json"
        manifest.write_text(json.dumps({"requested_url": "https://example.com/",
                                       "url": "https://example.com/",
                                       "site_title": "Example", "page_label": "Home",
                                       "assets": [{"path": "desktop.png", "role": "desktop"}],
                                       "errors": []}), encoding="utf-8")
        result = register(self.root, manifest, True)
        self.folder = self.root / result["path"]
        self.resource_path = self.folder / resource_name(self.folder)
        self.resource = read_md(self.resource_path)[0]
        asset = self.resource["assets"][0]
        self.image = self.folder / asset["path"]
        self.analysis_path = self.folder / analysis_name(self.folder)
        self.manifest = self.capture / "analysis.json"
        self.data = {"resource_id": self.resource["id"], "source_commit": "a" * 64,
                     "analyst": "synthetic test", "model": None,
                     "evidence": [{"id": "e1", "path": asset["path"], "sha256": asset["sha256"]}],
                     "observations": [{"id": "o1", "aspect": "color", "statement": "blue fixture",
                                       "evidence": [{"id": "e1", "region": "whole image"}]}],
                     "interpretations": [{"statement": "fixture inference", "based_on": ["o1"]}],
                     "techniques": [{"principle": "fixture", "application": "fixture use",
                                     "constraints": "fixture only", "based_on": ["o1"]}],
                     "limitations": ["synthetic image only"]}

    def run_append(self, apply=True):
        self.manifest.write_text(json.dumps(self.data), encoding="utf-8")
        return append(self.root, self.manifest, apply)

    def test_append_plan_duplicate_and_history(self):
        original = self.resource_path.read_bytes()
        self.assertEqual(self.run_append(False)["status"], "PLAN")
        self.assertFalse(self.analysis_path.exists())
        self.assertEqual(self.resource_path.read_bytes(), original)
        before = sha(self.image.read_bytes())
        a = self.run_append()
        self.assertEqual(a["status"], "APPENDED")
        self.assertEqual(read_md(self.resource_path)[0], self.resource)
        self.assertEqual(sha(self.image.read_bytes()), before)
        saved = self.analysis_path.read_bytes()
        self.assertEqual(self.run_append()["status"], "UNCHANGED")
        self.assertEqual(self.analysis_path.read_bytes(), saved)
        self.data["model"] = "another test model"
        self.run_append()
        d, body = read_md(self.analysis_path)
        self.assertEqual(len(d["runs"]), 2)
        self.assertIn(a["run_id"], body)
        self.assertEqual(validate_all(self.root)["runs"], 2)

    def test_reject_wrong_hash_and_unregistered_evidence(self):
        self.data["evidence"][0]["sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            self.run_append()
        self.data["evidence"][0]["path"] = "../other.png"
        with self.assertRaises(ValueError):
            self.run_append()
        self.assertFalse(self.analysis_path.exists())

    def test_reject_missing_observation_reference(self):
        self.data["interpretations"][0]["based_on"] = ["o99"]
        with self.assertRaises(ValueError):
            self.run_append()

    def test_reject_dynamic_claim_category_and_missing_limit(self):
        self.data["observations"][0]["aspect"] = "motion"
        with self.assertRaises(ValueError):
            self.run_append()
        self.data["observations"][0]["aspect"] = "color"
        self.data["limitations"] = []
        with self.assertRaises(ValueError):
            self.run_append()

    def test_url_only_rejected(self):
        manifest = self.capture / "url-only.json"
        manifest.write_text(json.dumps({"requested_url": "https://example.com/news",
                                        "url": "https://example.com/news",
                                        "assets": [], "errors": ["unavailable"]}), encoding="utf-8")
        r = register(self.root, manifest, True, True)
        self.data["resource_id"] = r["resource_id"]
        with self.assertRaisesRegex(ValueError, "URL_ONLY"):
            self.run_append()


if __name__ == "__main__":
    unittest.main()
