import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from designmemory import register, validate, read_md, public_url
from markdown_format import resource_name, analysis_name
from analyze import append, validate_all

REPO = Path(__file__).resolve().parents[2]


class RegistrationTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "repo"
        self.root.mkdir()
        for rel in ("library", "library/references", "library/references/web",
                    "library/references/game", "library/references/graphics",
                    "library/references/video", "library/creations", "library/knowledge"):
            folder = self.root / rel
            folder.mkdir(parents=True, exist_ok=True)
            (folder / (folder.name + "_index.md")).write_text("# fixture\n", encoding="utf-8")
        self.capture = Path(self.tmp.name) / "capture"
        self.capture.mkdir()
        self.manifest = self.capture / "manifest.json"
        self.url = "https://example.com/"
        for role, size, color in (("desktop", (20, 10), "blue"), ("mobile", (10, 20), "red")):
            Image.new("RGB", size, color).save(self.capture / (role + ".png"))
        self.data = {"requested_url": self.url, "url": self.url, "page_title": "Example",
                     "assets": [{"path": r + ".png", "role": r} for r in ("desktop", "mobile")],
                     "errors": []}

    def tearDown(self):
        self.tmp.cleanup()

    def run_register(self, apply=True, allow=False):
        self.manifest.write_text(json.dumps(self.data), encoding="utf-8")
        return register(self.root, self.manifest, apply, allow)

    def test_plan_and_register_and_idempotency(self):
        plan = self.run_register(False)
        self.assertEqual(validate(self.root)["entries"], 0)
        self.assertEqual(plan["status"], "CAPTURED")
        result = self.run_register()
        self.assertEqual(result["new_assets"], 2)
        self.assertEqual(validate(self.root)["entries"], 2)
        again = self.run_register()
        self.assertEqual(again["resource_id"], result["resource_id"])
        self.assertEqual(again["reused_assets"], 2)
        self.assertEqual(again["changed"], [])

    def test_update_preserves_id_favorite_analysis_and_assets(self):
        self.data["favorite"] = True
        self.data["assets"] = self.data["assets"][:1]
        result = self.run_register()
        folder = self.root / result["path"]
        resource, _ = read_md(folder / resource_name(folder))
        original = resource["assets"][0]
        manifest = self.capture / "analysis.json"
        manifest.write_text(json.dumps({
            "analysis_version": 3, "resource_id": resource["id"],
            "source_commit": "a" * 64, "analyst": "fixture", "model": None,
            "evidence": [{"id": "e1", "path": original["path"], "sha256": original["sha256"]}],
            "overview": "synthetic fixture",
            "layout": {"views":[{"evidence_id":"e1", "regions":[{"id":"panel","name":"Panel","kind":"content","box":[1,1,15,8]}],
                         "observations":[{"aspect":"structure","statement":"Panel","regions":["panel"]}],
                         "interpretation":"fixture","application":"fixture","constraints":"fixture","limitations":[]}], "groups":[]},
            "elements": [{"id": "panel", "name": "Panel", "scope": "web-ui",
                          "regions": [{"evidence_id": "e1", "box": [1, 1, 15, 8]}],
                          "features": [{"aspect": "surface", "statement": "flat blue"}],
                          "nuance": "fixture inference", "application": "fixture use",
                          "constraints": "fixture only"}],
            "limitations": ["synthetic fixture only"]
        }), encoding="utf-8")
        analysis = append(self.root, manifest, True)
        analysis_path = folder / analysis_name(folder)
        analysis_before = analysis_path.read_bytes()
        images_before = {p: p.read_bytes() for p in (folder / "assets").iterdir()}
        del self.data["favorite"]
        Image.new("RGB", (20, 10), "green").save(self.capture / "desktop.png")
        update = self.run_register()
        d, _ = read_md(folder / resource_name(folder))
        self.assertEqual(update["resource_id"], result["resource_id"])
        self.assertTrue(d["favorite"])
        self.assertEqual(len(d["assets"]), 2)
        self.assertEqual(analysis_path.read_bytes(), analysis_before)
        self.assertTrue(all(p.read_bytes() == b for p, b in images_before.items()))
        self.assertEqual(validate_all(self.root)["runs"], 1)
        self.assertEqual(append(self.root, manifest, True)["status"], "UNCHANGED")

    def test_url_only_requires_explicit_fallback(self):
        self.data["assets"] = []
        self.data["errors"] = ["capture unavailable"]
        with self.assertRaises(ValueError):
            self.run_register()
        result = self.run_register(allow=True)
        self.assertEqual(result["status"], "URL_ONLY")
        self.assertFalse((self.root / result["path"] / "assets").exists())

    def test_invalid_hash_and_layout(self):
        result = self.run_register()
        folder = self.root / result["path"]
        (folder / "Layout").mkdir()
        with self.assertRaises(ValueError):
            validate(self.root)
        (folder / "Layout").rmdir()
        next((folder / "assets").iterdir()).write_bytes(b"changed")
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_reject_category_first(self):
        (self.root / "library/references/web/Image").mkdir()
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_reject_id_root(self):
        (self.root / "library/resources").mkdir()
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_reject_fake_png_and_escape(self):
        (self.capture / "desktop.png").write_bytes(b"not png")
        with self.assertRaises(Exception):
            self.run_register()
        self.assertEqual(validate(self.root)["entries"], 0)
        self.data["assets"][0]["path"] = "../desktop.png"
        with self.assertRaises(ValueError):
            self.run_register()

    def test_distinct_query_urls_and_partial(self):
        self.data["assets"] = self.data["assets"][:1]
        first = self.run_register()
        self.assertEqual(first["status"], "PARTIAL")
        self.data["url"] = self.url + "?tab=pricing"
        second = self.run_register()
        self.assertNotEqual(first["resource_id"], second["resource_id"])
        self.assertNotEqual(first["path"], second["path"])
        self.assertEqual(len(second["cross_resource_duplicates"]), 1)

    def test_metadata_and_markdown_quality(self):
        self.data.update(site_title="Example | test", source_slug="example", page_label="Home",
                         page_slug="home", tags=["a|b", "<test>"])
        result = self.run_register()
        folder = self.root / result["path"]
        path = folder / resource_name(folder)
        raw = path.read_text(encoding="utf-8")
        self.assertEqual(path.name, "example_home.md")
        self.assertFalse(raw.startswith("---"))
        self.assertNotIn("<!--", raw)
        self.assertNotIn("## 評価", raw)
        self.assertTrue(raw.endswith("</details>\n"))
        self.assertLess(raw.index("![Desktop]"), raw.index("<details>"))
        d, _ = read_md(path)
        self.assertEqual(d["tags"], ["a|b", "<test>"])
        self.assertEqual(d["capture_status"], "CAPTURED")
        self.assertEqual(self.run_register()["changed"], [])

    def test_reject_private_or_credential_url(self):
        for url in ("http://127.0.0.1/", "http://localhost/", "https://x.test/",
                    "https://user:password@example.com/", "https://example.com/?token=secret"):
            with self.assertRaises(ValueError):
                public_url(url)


if __name__ == "__main__":
    unittest.main()
