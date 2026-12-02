import json
import tempfile
import unittest
from pathlib import Path
import sys

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from designmemory import register, sha, validate
from markdown_format import read_md, resource_name, analysis_name, legacy_analysis_name, page_genre_name, nav_name
from analyze import append, validate_all
from read_analysis import select
from capture_fixture import approve_fixture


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
        manifest.write_text(json.dumps(approve_fixture({"requested_url": "https://example.com/",
                                       "url": "https://example.com/",
                                       "site_title": "Example", "page_label": "Home",
                                       "assets": [{"path": "desktop.png", "role": "desktop"}],
                                       "errors": []}, self.capture)), encoding="utf-8")
        result = register(self.root, manifest, True)
        self.folder = self.root / result["path"]
        self.resource_path = self.folder / resource_name(self.folder)
        self.resource = read_md(self.resource_path)[0]
        asset = self.resource["assets"][0]
        self.image = self.folder / asset["path"]
        self.analysis_path = self.folder / analysis_name(self.folder)
        self.manifest = self.capture / "analysis.json"
        self.data = {"analysis_version": 3, "resource_id": self.resource["id"], "source_commit": "a" * 64,
                     "analyst": "synthetic test", "model": None,
                     "evidence": [{"id": "e1", "path": asset["path"], "sha256": asset["sha256"]}],
                     "overview": "blue fixture",
                     "layout": {"views":[{"evidence_id":"e1",
                        "regions":[{"id":"panel","name":"Panel","kind":"content","box":[1,1,15,8]},
                                   {"id":"space","name":"Space","kind":"space","box":[15,1,20,8]}],
                        "observations":[{"aspect":"structure","statement":"Panel and margin",
                                         "regions":["panel","space"]}],
                        "interpretation":"fixture inference","application":"fixture use",
                        "constraints":"fixture only","limitations":[]}],
                        "groups":[{"id":"row","name":"Row","members":[{"evidence_id":"e1","region_id":"panel"},
                                  {"evidence_id":"e1","region_id":"space"}],"element_ids":["panel"],
                                  "observation":"Adjacent","interpretation":"fixture",
                                  "application":"fixture","constraints":"fixture only"}]},
                     "elements": [{"id":"panel","name":"Panel","scope":"web-ui",
                                   "regions":[{"evidence_id":"e1","box":[1,1,15,8]}],
                                   "features":[{"aspect":"surface","statement":"flat blue"}],
                                   "nuance":"fixture inference","application":"fixture use",
                                   "constraints":"fixture only"}],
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
        self.assertIn("## Run一覧", body)
        self.assertNotIn(a["run_id"], body)
        self.assertEqual(d["runs"][0]["run_id"], a["run_id"])
        self.assertTrue(all((self.folder / x["path"]).exists() for x in a["derived"]))
        self.assertEqual(validate_all(self.root)["runs"], 2)
        layout = (self.folder/page_genre_name(self.folder,"layout")).read_text(encoding="utf-8")
        ui = (self.folder/page_genre_name(self.folder,"ui")).read_text(encoding="utf-8")
        self.assertIn("全体Layout分析（Macro）", layout)
        self.assertIn("グループ・セクション分析（Meso）", layout)
        self.assertIn("個別デザイン要素の分析（Micro）", ui)
        self.assertNotIn("個別デザイン要素の分析（Micro）", layout)
        self.assertIn("#run-2", body)
        self.assertFalse((self.folder/page_genre_name(self.folder,"effect")).exists())

    def test_selective_run_retrieval(self):
        self.run_append()
        result=select(self.root,self.folder.parent.name,self.folder.name,"ui",query="Panel",run=1,detail=True)
        self.assertEqual(result["status"],"OK")
        self.assertEqual(result["matched_runs"],1)
        self.assertIn("## Run 1",result["matches"][0]["markdown"])
        self.assertNotIn("Metadata / 登録情報",result["matches"][0]["markdown"])
        self.assertEqual(select(self.root,self.folder.parent.name,self.folder.name,"ui",query="missing")["status"],"NO_MATCH")

    def test_reject_wrong_hash_and_unregistered_evidence(self):
        self.data["evidence"][0]["sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            self.run_append()
        self.data["evidence"][0]["path"] = "../other.png"
        with self.assertRaises(ValueError):
            self.run_append()
        self.assertFalse(self.analysis_path.exists())

    def test_reject_missing_observation_reference(self):
        self.data["elements"][0]["regions"][0]["evidence_id"] = "e99"
        with self.assertRaises(ValueError):
            self.run_append()

    def test_reject_dynamic_claim_category_and_missing_limit(self):
        self.data["elements"][0]["features"][0]["aspect"] = "motion"
        with self.assertRaises(ValueError):
            self.run_append()
        self.data["elements"][0]["features"][0]["aspect"] = "color"
        self.data["limitations"] = []
        with self.assertRaises(ValueError):
            self.run_append()

    def test_out_of_bounds_and_derived_integrity(self):
        self.data["elements"][0]["regions"][0]["box"] = [0,0,100,10]
        with self.assertRaises(ValueError):
            self.run_append()
        self.data["elements"][0]["regions"][0]["box"] = [1,1,15,8]
        result = self.run_append()
        crop = next(a for a in result["derived"] if a["kind"]=="crop")
        with Image.open(self.folder/crop["path"]) as im:
            self.assertEqual(im.size,(14,7))
            self.assertEqual(im.getpixel((0,0)),(0,0,255))
        validate(self.root)
        (self.folder/crop["path"]).write_bytes(b"changed")
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_unowned_derived_is_rejected(self):
        (self.folder/"assets/analysis-r01-fake.png").write_bytes(b"x")
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_registration_metadata_bytes_and_legacy(self):
        from markdown_format import md_bytes
        import uuid
        raw = self.resource_path.read_bytes()
        marker = b"\n---\n\n<details>\n<summary>Metadata / \xe7\x99\xbb\xe9\x8c\xb2\xe6\x83\x85\xe5\xa0\xb1</summary>"
        self.assertEqual(raw.count(marker),1)
        old_id=str(uuid.uuid4())
        title=self.resource["title"]+"：デザイン分析"
        old_body="# "+title+"\n\n[登録資料]("+self.resource_path.name+")\n\n## 分析記録 — "+old_id+"\n\n旧分析本文。\n"
        data={"schema_version":2,"kind":"analysis","resource_id":self.resource["id"],"title":title,
              "runs":[{"run_id":old_id,"analyzed_at":"2026-12-01T00:00:00Z","analyst":"test",
                       "model":None,"source_commit":"a"*64,"coverage":"static-image",
                       "evidence":self.data["evidence"],"input_sha256":"b"*64}]}
        legacy_path = self.folder/legacy_analysis_name(self.folder)
        legacy_path.write_bytes(md_bytes(data,old_body))
        link=("\n## 分析\n\n[詳細分析]("+legacy_path.name+")\n").encode()
        self.resource_path.write_bytes(raw.replace(marker,link+marker,1))
        validate_all(self.root)
        before=self.resource_path.read_bytes()
        self.run_append()
        self.assertEqual(self.resource_path.read_bytes(),before.replace(legacy_path.name.encode(),self.analysis_path.name.encode()))
        self.assertFalse(legacy_path.exists())
        new,body=read_md(self.analysis_path)
        self.assertEqual(new["runs"][0],data["runs"][0])
        self.assertIn("旧形式の分析記録（比較用）",body)
        self.assertIn("旧分析本文。",body)
        self.assertLess(body.index("Run一覧"),body.index("旧形式の分析記録"))
        self.assertEqual(validate_all(self.root)["runs"],2)

    def test_layout_required_and_bounds(self):
        layout=self.data.pop("layout")
        with self.assertRaises(ValueError):
            self.run_append()
        self.data["layout"]=layout
        view=layout["views"][0]
        view["regions"][0]["box"]=[0,0,21,10]
        with self.assertRaises(ValueError):
            self.run_append()
        view["regions"][0]["box"]=[1,1,15,8]
        view["observations"][0]["regions"]=["unknown"]
        with self.assertRaises(ValueError):
            self.run_append()
        view["observations"][0]["regions"]=["panel","space"]
        layout["groups"][0]["members"][0]["region_id"]="unknown"
        with self.assertRaises(ValueError):
            self.run_append()
        self.assertFalse(self.analysis_path.exists())

    def test_layout_map_and_wireframe_integrity(self):
        result=self.run_append()
        records={x["kind"]:x for x in result["derived"]}
        self.assertIn("layout-map",records)
        self.assertIn("wireframe",records)
        for kind in ("layout-map","wireframe"):
            with Image.open(self.folder/records[kind]["path"]) as im:
                self.assertGreater(im.width,20)
                self.assertGreaterEqual(im.height,10)
        self.assertEqual(records["layout-map"]["regions"],self.data["layout"]["views"][0]["regions"])
        self.assertEqual(self.run_append()["status"],"UNCHANGED")
        validate_all(self.root)
        # A changed PNG with a matching updated hash still fails recipe/pixel validation.
        from markdown_format import md_bytes
        d,body=read_md(self.analysis_path)
        record=next(r for r in d["runs"][0]["derived"] if r["kind"]=="wireframe")
        path=self.folder/record["path"]
        with Image.open(path) as im:
            changed=im.copy()
        changed.putpixel((0,0),(255,0,255))
        changed.save(path)
        record["sha256"]=sha(path.read_bytes())
        self.analysis_path.write_bytes(md_bytes(d,body))
        with self.assertRaisesRegex(ValueError,"pixels differ"):
            validate_all(self.root)

    def test_v2_new_write_rejected(self):
        self.data["analysis_version"]=2
        self.data.pop("layout")
        with self.assertRaisesRegex(ValueError,"version 3"):
            self.run_append()

    def test_v2_history_readable_and_preserved(self):
        import copy, uuid
        from analyze import manifest_digest
        from visual_elements import validate_manifest, generate, render_document
        from markdown_format import md_bytes
        old=copy.deepcopy(self.data)
        old["analysis_version"]=2
        old.pop("layout")
        pictures, data=generate(old,validate_manifest(self.folder,self.resource,old),1)
        for name,content in data.items():
            (self.folder/name).write_bytes(content)
        run={"run_id":str(uuid.uuid4()),"analyzed_at":"2026-12-01T00:00:00Z",
             "analyst":old["analyst"],"model":None,"source_commit":old["source_commit"],
             "coverage":"static-image","evidence":old["evidence"],"input_sha256":manifest_digest(old),
             "analysis_version":2,"recipe_version":1,"element_manifest":old,"derived":pictures}
        title=self.resource["title"]+"：デザイン分析"
        meta={"schema_version":2,"kind":"analysis","resource_id":self.resource["id"],"title":title,"runs":[run]}
        body=render_document(title,self.resource_path.name,[run],"")
        legacy_path = self.folder/legacy_analysis_name(self.folder)
        legacy_path.write_bytes(md_bytes(meta,body))
        raw=self.resource_path.read_text(encoding="utf-8")
        marker="\n---\n\n<details>\n<summary>Metadata / 登録情報</summary>"
        self.resource_path.write_text(raw.replace(marker,"\n## 分析\n\n[詳細分析]("+legacy_path.name+")\n"+marker,1),encoding="utf-8")
        validate_all(self.root)
        self.manifest.write_text(json.dumps(old),encoding="utf-8")
        self.assertEqual(append(self.root,self.manifest,True)["status"],"UNCHANGED")
        self.run_append()
        d,body=read_md(self.analysis_path)
        self.assertEqual(d["runs"][0],run)
        self.assertIn("Run一覧",body)
        self.assertFalse(legacy_path.exists())
        self.assertTrue(all((self.folder/k).read_bytes()==v for k,v in data.items()))
        self.assertEqual(validate_all(self.root)["runs"],2)

    def test_title_knowledge_provenance_and_registration(self):
        from markdown_format import md_bytes, nav_name
        from design_knowledge import validate_source
        result=self.run_append()
        folder=self.folder
        source=folder.parent
        index=source/nav_name(source)
        sd,body=read_md(index)
        doc=source/(source.name+"_layout.md")
        d=next(r for r in result["derived"] if r["kind"]=="wireframe")
        link=folder.name+"/"+d["path"]
        analysis=folder.name+"/"+self.analysis_path.name
        meta={"schema_version":2,"kind":"design-knowledge","source_id":sd["id"],
              "genre":"layout","title":sd["title"]+" — Layout",
              "items":[{"id":"panel-layout","name":"Panel layout","scope":"page",
              "evidence":[{"page":folder.name,"resource_id":self.resource["id"],
                           "run_id":result["run_id"],"path":d["path"],"sha256":d["sha256"]}]}]}
        text="# "+meta["title"]+"\n\n[Title]("+index.name+")\n\n## Panel layout\n\n"
        text+="![Panel]("+link+")\n\n"
        for label in ("観測した特徴","抽出した技法（解釈）","応用方法","適用上の注意"):
            text+="**"+label+"**\n\nFixture.\n\n"
        text+="**根拠**\n\n[Analysis]("+analysis+") / [Image]("+link+")\n"
        doc.write_bytes(md_bytes(meta,text))
        with self.assertRaisesRegex(ValueError,"index link"):
            validate(self.root)
        index.write_bytes(md_bytes(sd,body+"\n## デザイン知識\n\n[Layout]("+doc.name+")\n"))
        self.assertEqual(validate_source(source,sd),1)
        self.assertEqual(validate_all(self.root)["runs"],1)
        before=doc.read_bytes()
        register(self.root,self.capture/"manifest.json",True)
        self.assertEqual(doc.read_bytes(),before)
        self.assertEqual(validate_source(source,sd),1)
        meta["items"][0]["evidence"][0]["sha256"]="0"*64
        doc.write_bytes(md_bytes(meta,text))
        with self.assertRaisesRegex(ValueError,"run/hash"):
            validate(self.root)
        doc.write_bytes(before)
        meta["items"][0]["evidence"][0]["sha256"]=d["sha256"]
        meta["items"][0]["scope"]="cross-page"
        doc.write_bytes(md_bytes(meta,text))
        with self.assertRaisesRegex(ValueError,"scope"):
            validate(self.root)
        doc.write_bytes(before)
        meta["items"][0]["scope"]="page"
        meta["items"][0]["evidence"][0]["page"]="../outside"
        doc.write_bytes(md_bytes(meta,text))
        with self.assertRaisesRegex(ValueError,"evidence page"):
            validate(self.root)
        doc.write_bytes(before)
        self.assertEqual(validate_all(self.root)["runs"],1)

    def test_genre_projection_and_source_index_integrity(self):
        self.data["elements"][0]["genre"] = "effect"
        self.run_append()
        effect = self.folder/page_genre_name(self.folder, "effect")
        self.assertTrue(effect.is_file())
        self.assertFalse((self.folder/page_genre_name(self.folder, "ui")).exists())
        meta, body = read_md(self.analysis_path)
        self.assertEqual(meta["document_format"], "genre-v1")
        self.assertIn(effect.name+"#run-1", body)
        index = self.folder.parent/nav_name(self.folder.parent)
        self.assertIn(effect.name, index.read_text(encoding="utf-8"))
        original = effect.read_bytes()
        effect.write_bytes(original.replace(b"fixture use", b"unverified use"))
        with self.assertRaisesRegex(ValueError,"genre content mismatch"):
            validate(self.root)
        effect.write_bytes(original)
        old = index.read_bytes()
        index.write_bytes(old.replace(effect.name.encode(), b"missing.md"))
        with self.assertRaisesRegex(ValueError,"page analysis index mismatch"):
            validate(self.root)
        index.write_bytes(old)
        self.assertEqual(validate_all(self.root)["runs"],1)

    def test_invalid_primary_genre(self):
        self.data["elements"][0]["genre"] = "motion"
        with self.assertRaisesRegex(ValueError,"primary analysis genre"):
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
