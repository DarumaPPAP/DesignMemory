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
from capture_fixture import approve_fixture
from capture_composition import add_composition, digest

REPO = Path(__file__).resolve().parents[2]


class RegistrationTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "repo"
        self.root.mkdir()
        for rel in ("library", "library/references", "library/references/web",
                    "library/references/web/pc", "library/references/web/mobile",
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
        self.data = {"device": "pc", "requested_url": self.url, "url": self.url, "page_title": "Example",
                     "assets": [{"path": "desktop.png", "role": "desktop"}],
                     "errors": []}
        approve_fixture(self.data, self.capture)

    def tearDown(self):
        self.tmp.cleanup()

    def run_register(self, apply=True, allow=False):
        self.manifest.write_text(json.dumps(self.data), encoding="utf-8")
        return register(self.root, self.manifest, apply, allow)

    def test_stitched_full_page_provenance_and_idempotency(self):
        im=Image.new("RGB",(100,160))
        for y in range(160):
            im.paste((y,255-y,(y*13)%256),(0,y,100,y+1))
        self.data["assets"]=[]
        for i,y in enumerate((0,60)):
            role="desktop" if not i else "desktop-scroll-001"
            name=role+".png"
            im.crop((0,y,100,y+100)).save(self.capture/name)
            self.data["assets"].append({"role":role,"path":name,"viewport":{"width":100,"height":100},
                                        "scroll":{"y":y,"document_height":160}})
        approve_fixture(self.data,self.capture)
        asset=add_composition(self.data,self.capture)
        self.assertEqual(asset["visual_review"]["state"],"pending")
        with self.assertRaises(ValueError):
            self.run_register(False)
        asset["visual_review"]["state"]="normal"
        result=self.run_register()
        self.assertEqual(result["full_page"],"stitched")
        self.assertEqual(self.run_register()["changed"],[])
        self.assertEqual(validate(self.root)["entries"],2)
        path=self.capture/asset["path"]
        Image.new("RGB",(100,160),"red").save(path)
        asset["visual_review"]["sha256"]=digest(path.read_bytes())
        with self.assertRaisesRegex(ValueError,"pixels do not match"):
            self.run_register(False)

    def test_stitch_incompatible_overlap_is_not_saved(self):
        self.data["assets"]=[]
        for i,y in enumerate((0,60)):
            role="desktop" if not i else "desktop-scroll-001"
            name=role+".png"
            Image.new("RGB",(100,100),"black" if i else "white").save(self.capture/name)
            self.data["assets"].append({"role":role,"path":name,"viewport":{"width":100,"height":100},
                                        "scroll":{"y":y,"document_height":160}})
        approve_fixture(self.data,self.capture)
        with self.assertRaisesRegex(ValueError,"visually incompatible"):
            add_composition(self.data,self.capture)
        self.assertFalse((self.capture/"desktop-full-stitched.png").exists())

    def test_plan_and_register_and_idempotency(self):
        plan = self.run_register(False)
        self.assertEqual(validate(self.root)["entries"], 0)
        self.assertEqual(plan["status"], "CAPTURED")
        result = self.run_register()
        self.assertEqual(result["new_assets"], 1)
        self.assertEqual(validate(self.root)["entries"], 2)
        again = self.run_register()
        self.assertEqual(again["resource_id"], result["resource_id"])
        self.assertEqual(again["reused_assets"], 1)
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
        approve_fixture(self.data, self.capture)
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

    def test_same_url_separate_device_resources_and_indexes(self):
        pc = self.run_register()
        pc_path = self.root / pc["path"]
        pc_before = (pc_path / resource_name(pc_path)).read_bytes()
        self.data["device"] = "mobile"
        self.data["assets"] = [{"path": "mobile.png", "role": "mobile"}]
        approve_fixture(self.data, self.capture)
        mobile = self.run_register()
        self.assertEqual(mobile["status"], "CAPTURED")
        self.assertNotEqual(pc["resource_id"], mobile["resource_id"])
        self.assertIn("/web/pc/", pc["path"])
        self.assertIn("/web/mobile/", mobile["path"])
        self.assertEqual(validate(self.root)["entries"], 4)
        self.assertEqual((pc_path / resource_name(pc_path)).read_bytes(), pc_before)
        self.assertEqual(self.run_register()["changed"], [])
        self.assertIn("example/example_index.md", (self.root / "library/references/web/mobile/mobile_index.md").read_text())
        self.data["url"] = "https://mobile-only.example.com/"
        self.data["requested_url"] = self.data["url"]
        approve_fixture(self.data, self.capture)
        other = self.run_register()
        self.assertIn("/web/mobile/", other["path"])
        self.assertNotIn("mobile-only", (self.root / "library/references/web/pc/pc_index.md").read_text())
        self.assertIn("mobile-only", (self.root / "library/references/web/mobile/mobile_index.md").read_text())
        self.data["device"] = "pc"
        with self.assertRaisesRegex(ValueError, "cross-device"):
            self.run_register()
        self.data.pop("device")
        with self.assertRaisesRegex(ValueError, "manifest device"):
            self.run_register()

    def test_distinct_query_urls_and_partial(self):
        self.data["assets"] = self.data["assets"][:1]
        first = self.run_register()
        self.assertEqual(first["status"], "CAPTURED")
        self.data["url"] = self.url + "?tab=pricing"
        approve_fixture(self.data, self.capture)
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

    def test_review_required_before_dry_run_or_write(self):
        review = self.data["assets"][0].pop("visual_review")
        for apply in (False, True):
            with self.assertRaisesRegex(ValueError, "visual_review"):
                self.run_register(apply)
        self.assertEqual(validate(self.root)["entries"], 0)
        self.data["assets"][0]["visual_review"] = review
        review["state"] = "pending"
        with self.assertRaisesRegex(ValueError, "approved normal"):
            self.run_register()
        review["state"] = "blocked"
        with self.assertRaisesRegex(ValueError, "approved normal"):
            self.run_register()
        self.assertEqual(validate(self.root)["entries"], 0)

    def test_cookie_and_overlay_gate_per_viewport(self):
        desktop_assets = self.data["assets"]
        self.data["device"] = "mobile"
        self.data["assets"] = [{"path": "mobile.png", "role": "mobile"}]
        approve_fixture(self.data, self.capture)
        mobile = self.data["assets"][0]["visual_review"]
        mobile["cookie"] = "unresolved"
        with self.assertRaisesRegex(ValueError, "cookie notice unresolved"):
            self.run_register()
        mobile["cookie"] = "rejected"
        mobile["overlay"] = "visible"
        with self.assertRaisesRegex(ValueError, "initial overlay unresolved"):
            self.run_register()
        self.assertEqual(validate(self.root)["entries"], 0)
        self.data["device"] = "pc"
        self.data["assets"] = desktop_assets
        self.data["errors"] = []
        result = self.run_register()
        self.assertEqual(result["status"], "CAPTURED")
        folder = self.root / result["path"]
        d, body = read_md(folder / resource_name(folder))
        self.assertEqual(set(d["capture_reviews"]), {"assets/desktop.png"})
        self.assertIn("通常画面の目視確認済み", body)
        self.assertFalse((folder / "assets/mobile.png").exists())

    def test_accepted_cookie_still_requires_visual_review(self):
        review=self.data["assets"][0]["visual_review"]
        review["cookie"]="accepted"
        review["state"]="pending"
        with self.assertRaisesRegex(ValueError,"approved normal"):
            self.run_register()
        review["state"]="normal"
        review["overlay"]="visible"
        with self.assertRaisesRegex(ValueError,"initial overlay unresolved"):
            self.run_register()
        review["overlay"]="absent"
        result=self.run_register()
        self.assertEqual(result["status"],"CAPTURED")
        folder=self.root/result["path"]
        d,_=read_md(folder/resource_name(folder))
        self.assertEqual(d["capture_reviews"]["assets/desktop.png"]["cookie"],"accepted")
        self.assertEqual(validate(self.root)["entries"],2)
        self.assertEqual(self.run_register()["changed"],[])

    def test_review_bound_to_bytes_and_url(self):
        review = self.data["assets"][0]["visual_review"]
        digest = review["sha256"]
        review["sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "review image hash"):
            self.run_register()
        review["sha256"] = digest
        review["url"] = self.url + "other"
        with self.assertRaisesRegex(ValueError, "review target URL"):
            self.run_register()
        review["url"] = self.url
        review["note"] = ""
        with self.assertRaisesRegex(ValueError, "concrete observation"):
            self.run_register()
        self.assertEqual(validate(self.root)["entries"], 0)

    def test_legacy_capture_preserved_and_reviewed_on_reuse(self):
        from markdown_format import md_bytes
        result = self.run_register()
        folder = self.root / result["path"]
        path = folder / resource_name(folder)
        d, body = read_md(path)
        original_assets = d["assets"]
        for key in ("capture_reviews","capture_geometry","latest_capture","scroll_coverage"):
            d.pop(key)
        path.write_bytes(md_bytes(d,body))
        validate(self.root)
        reused = self.run_register()
        self.assertEqual(reused["new_assets"], 0)
        self.assertEqual(reused["reused_assets"], 1)
        updated, _ = read_md(path)
        self.assertEqual(updated["assets"], original_assets)
        self.assertEqual(len(updated["capture_reviews"]), 1)
        self.assertEqual(self.run_register()["changed"], [])
        updated["capture_reviews"]["assets/desktop.png"]["state"] = "pending"
        path.write_bytes(md_bytes(updated, body))
        with self.assertRaisesRegex(ValueError, "approved normal"):
            validate(self.root)

    def test_scroll_coverage_and_reuse(self):
        self.data["assets"][0]["scroll"]["document_height"]=26
        for n,y in enumerate((8,16),1):
            name=f"desktop-scroll-{n:03d}.png"
            Image.new("RGB",(20,10),(10*n,20,30)).save(self.capture/name)
            self.data["assets"].append({"path":name,"role":name[:-4],
                                        "scroll":{"y":y,"document_height":26}})
        approve_fixture(self.data,self.capture)
        result=self.run_register()
        self.assertEqual(result["status"],"CAPTURED")
        self.assertEqual(result["scroll_coverage"]["desktop"]["ranges"],[[0,26]])
        self.assertEqual(self.run_register()["changed"],[])
        folder=self.root/result["path"]
        self.data["assets"].pop(1)
        self.data["errors"]=["desktop: middle frame obstructed"]
        result=self.run_register()
        self.assertEqual(result["status"],"PARTIAL")
        self.assertEqual(result["scroll_coverage"]["desktop"]["ranges"],[[0,10],[16,26]])
        d,body=read_md(folder/resource_name(folder))
        self.assertEqual(d["capture_status"],"PARTIAL")
        self.assertIn("過去の取得画像",body)
        self.assertEqual(len(d["assets"]),3)
        self.assertEqual(validate(self.root)["entries"],2)

    def test_top_only_long_page_is_partial(self):
        self.data["assets"][0]["scroll"]["document_height"]=100
        result=self.run_register()
        self.assertEqual(result["status"],"PARTIAL")
        self.assertEqual(result["scroll_coverage"]["desktop"]["state"],"partial")

    def test_missing_or_invalid_scroll_geometry(self):
        asset=self.data["assets"][0]
        g=asset.pop("scroll")
        with self.assertRaisesRegex(ValueError,"scroll geometry"):
            self.run_register()
        asset["scroll"]=g
        g["y"]=1
        g["document_height"]=100
        with self.assertRaisesRegex(ValueError,"document top"):
            self.run_register()
        g["y"]=0
        asset["viewport"]["width"]=21
        with self.assertRaisesRegex(ValueError,"PNG size"):
            self.run_register()
        self.assertEqual(validate(self.root)["entries"],0)

    def test_reject_private_or_credential_url(self):
        for url in ("http://127.0.0.1/", "http://localhost/", "https://x.test/",
                    "https://user:password@example.com/", "https://example.com/?token=secret"):
            with self.assertRaises(ValueError):
                public_url(url)


if __name__ == "__main__":
    unittest.main()
