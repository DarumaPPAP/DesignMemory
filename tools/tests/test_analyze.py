import json
import tempfile
import unittest
from pathlib import Path
import sys
import subprocess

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
                    "library/references/web/pc", "library/references/web/mobile",
                    "library/references/game", "library/references/graphics",
                    "library/references/video", "library/creations", "library/knowledge"):
            folder = self.root / rel
            folder.mkdir(parents=True, exist_ok=True)
            (folder / (folder.name + "_index.md")).write_text("# fixture\n", encoding="utf-8")
        self.capture = Path(self.tmp.name) / "capture"
        self.capture.mkdir()
        Image.new("RGB", (20, 10), "blue").save(self.capture / "desktop.png")
        manifest = self.capture / "manifest.json"
        manifest.write_text(json.dumps(approve_fixture({"device": "pc", "requested_url": "https://example.com/",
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
        self.assertIn("## 分析履歴と確認範囲", body)
        self.assertNotIn(a["run_id"], body)
        self.assertEqual(d["runs"][0]["run_id"], a["run_id"])
        self.assertTrue(all((self.folder / x["path"]).exists() for x in a["derived"]))
        self.assertEqual(validate_all(self.root)["runs"], 2)
        layout = (self.folder/page_genre_name(self.folder,"layout")).read_text(encoding="utf-8")
        ui = (self.folder/page_genre_name(self.folder,"ui")).read_text(encoding="utf-8")
        self.assertIn("## 全体構成", layout)
        self.assertIn("### Layout Map", layout)
        self.assertIn("### Wireframe", layout)
        lookup=select(self.root,self.folder.parent.name,self.folder.name,"layout",query="全体構成",run=2,detail=True,device="pc")
        self.assertEqual(lookup["status"],"OK")
        self.assertIn("### Layout Map",lookup["matches"][0]["markdown"])
        self.assertIn("## Row", layout)
        self.assertIn("### 領域間の関係", layout)
        self.assertIn("## Panel", ui)
        self.assertIn("[Panel]("+page_genre_name(self.folder,"ui")+"#run-2-item-1)", body)
        self.assertIn("![Panel]", ui.split("| 分析対象 |")[0])
        self.assertIn("flat blue", ui.split("| 分析対象 |")[0])
        self.assertNotIn("[Run ", ui + body)
        self.assertIn('name="run-1-item-1"', ui.split("## 過去の分析")[1])
        self.assertNotIn("#run-1-item-1", ui.split("## 過去の分析")[0])
        self.assertIn("### Anatomy / 観測した表現", ui)
        self.assertNotIn("## Run ",ui)
        self.assertNotIn("### Anatomy / 観測した表現", layout)
        self.assertIn("#run-2", body)
        self.assertFalse((self.folder/page_genre_name(self.folder,"effect")).exists())

    def test_recapture_keeps_previous_observations_out_of_current_page(self):
        self.run_append()
        self.assertIn("blue fixture", read_md(self.resource_path)[1])
        manifest = self.capture/"manifest.json"
        capture = json.loads(manifest.read_text(encoding="utf-8"))
        Image.new("RGB", (20, 10), "red").save(self.capture/"desktop.png")
        manifest.write_text(json.dumps(approve_fixture(capture, self.capture)), encoding="utf-8")
        register(self.root, manifest, True)
        resource, page = read_md(self.resource_path)
        self.assertNotIn("blue fixture", page)
        self.assertNotIn("Panel", page)
        self.assertIn("過去の静止画", page)
        self.assertEqual(validate_all(self.root)["runs"], 1)

        asset = next(a for a in resource["assets"] if a["path"] in resource["latest_capture"])
        self.data["evidence"][0].update(path=asset["path"], sha256=asset["sha256"])
        self.data["overview"] = "red fixture"
        self.data["elements"][0]["features"][0]["statement"] = "flat red"
        self.run_append()
        self.assertIn("red fixture", read_md(self.resource_path)[1])
        index = read_md(self.folder.parent/nav_name(self.folder.parent))[1]
        ui = self.folder.name+"/"+page_genre_name(self.folder,"ui")
        self.assertIn(f"[最新の静止画]({ui}#run-2)", index)
        self.assertIn(f"[過去の静止画]({ui}#run-1)", index)
        visual = read_md(self.folder/page_genre_name(self.folder,"visual-design"))[1]
        self.assertIn("blue fixture", visual.split('name="run-1-item-1"')[1])
        self.assertEqual(validate_all(self.root)["runs"], 2)

    def test_layout_search_uses_display_title_and_original_filename(self):
        self.run_append()
        _, layout = read_md(self.folder/page_genre_name(self.folder, "layout"))
        title = next(line[3:] for line in layout.splitlines() if line.startswith("## 全体構成 — "))
        for query in (title, "desktop.png", "全体構成 — desktop.png"):
            with self.subTest(query=query):
                result = select(self.root, self.folder.parent.name, self.folder.name, "layout",
                                query=query, detail=True, device="pc")
                self.assertEqual(result["status"], "OK")
                match = result["matches"][0]
                self.assertEqual(match["selection"], "matched-items")
                self.assertEqual(match["items"], [{"name":title, "anchor":"#run-1-item-1"}])

    def test_overview_is_unique_and_index_follows_each_crop(self):
        import copy
        second = copy.deepcopy(self.data["elements"][0])
        second.update(id="second", name="Other")
        second["regions"][0]["box"] = [15,1,20,8]
        second["features"][0]["statement"] = "another detail"
        self.data["elements"].append(second)
        self.run_append()
        meta, index = read_md(self.analysis_path)
        for genre in ("ui", "layout", "visual-design"):
            _, body = read_md(self.folder/page_genre_name(self.folder,genre))
            preview = next(line for line in body.splitlines() if line.startswith("!["))
            image_path = preview.split("](")[1]
            self.assertEqual(sum(line.startswith("![") and line.endswith(image_path)
                                 for line in body.splitlines()), 1)
        _, ui = read_md(self.folder/page_genre_name(self.folder,"ui"))
        self.assertEqual(ui.count("flat blue"), 1)
        _, visual = read_md(self.folder/page_genre_name(self.folder,"visual-design"))
        self.assertEqual(visual.count("blue fixture"), 1)
        section = visual.split('name="run-1-item-1"')[1].split('<a name=')[0]
        self.assertIn("blue fixture", section)
        self.assertIn("[元画像 1]", section)
        for crop in meta["runs"][0]["derived"]:
            if crop["kind"] != "crop":
                continue
            name = next(e["name"] for e in self.data["elements"] if e["id"] == crop["element_id"])
            row = next(line for line in index.splitlines() if f"| [{name}](" in line)
            self.assertIn("[切り抜き]("+crop["path"]+")", row)
            self.assertIn("[元画像]("+crop["source_path"]+")", row)

    def test_same_evidence_different_observation_remains_visible(self):
        self.run_append()
        self.data["elements"][0]["features"][0]["statement"] = "another observation"
        self.run_append()
        _, body = read_md(self.folder/page_genre_name(self.folder,"ui"))
        current = body.split("## 過去の分析")[0]
        self.assertIn("flat blue", current)
        self.assertIn("another observation", current)
        self.assertIn("#run-1-item-1", current)
        self.assertIn("#run-2-item-1", current)

    def test_selective_run_retrieval(self):
        self.run_append()
        result=select(self.root,self.folder.parent.name,self.folder.name,"ui",device="pc",query="Panel",run=1,detail=True)
        self.assertEqual(result["status"],"OK")
        self.assertEqual(result["matched_runs"],1)
        self.assertIn("## Panel",result["matches"][0]["markdown"])
        self.assertEqual(result["matches"][0]["items"][0]["anchor"],"#run-1-item-1")
        self.assertIn("synthetic image only",result["matches"][0]["markdown"])
        self.assertNotIn("Metadata / 登録情報",result["matches"][0]["markdown"])
        self.assertEqual(select(self.root,self.folder.parent.name,self.folder.name,"ui",device="pc",query="missing")["status"],"NO_MATCH")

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

    def test_append_preserves_crlf_registration_metadata(self):
        from markdown_format import MARKER
        raw = self.resource_path.read_bytes().replace(b"\n", b"\r\n")
        self.resource_path.write_bytes(raw)
        marker = MARKER.replace("\n", "\r\n").encode("utf-8")
        self.run_append()
        updated = self.resource_path.read_bytes()
        self.assertEqual(updated.split(marker)[1], raw.split(marker)[1])
        self.assertNotIn(b"\n", updated.replace(b"\r\n", b""))
        validate_all(self.root)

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
        self.assertEqual(self.resource_path.read_bytes().split(marker)[1],before.split(marker)[1])
        self.assertIn(b"## "+ "デザイン分析".encode(),self.resource_path.read_bytes())
        self.assertNotIn(legacy_path.name.encode(),self.resource_path.read_bytes())
        self.assertFalse(legacy_path.exists())
        new,body=read_md(self.analysis_path)
        self.assertEqual(new["runs"][0],data["runs"][0])
        self.assertIn("旧形式の分析記録（比較用）",body)
        self.assertIn("旧分析本文。",body)
        self.assertLess(body.index("分析履歴と確認範囲"),body.index("旧形式の分析記録"))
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

    def test_recipe4_compact_duplicate_group_and_retrieval(self):
        view=self.data["layout"]["views"][0]
        group=self.data["layout"]["groups"][0]
        group.update(observation=view["observations"][0]["statement"],
                     **{k:view[k] for k in ("interpretation","application","constraints")})
        self.run_append()
        meta,_=read_md(self.analysis_path)
        self.assertEqual(meta["runs"][0]["recipe_version"],4)
        layout_path=self.folder/page_genre_name(self.folder,"layout")
        _,layout=read_md(layout_path)
        self.assertIn("同一記述を参照",layout)
        self.assertEqual(layout.count("fixture inference"),1)
        hit=select(self.root,self.folder.parent.name,self.folder.name,"layout",query="Row",run=1,detail=True,device="pc")
        self.assertIn("fixture inference",hit["matches"][0]["markdown"])
        self.assertIn("Panel and margin",hit["matches"][0]["markdown"])
        self.assertEqual(self.run_append()["status"],"UNCHANGED")
        self.assertEqual(validate_all(self.root)["runs"],1)

    def test_recipe3_history_keeps_pixels_and_markdown(self):
        from analyze import manifest_digest
        from visual_elements import validate_manifest, generate
        from analysis_projection import project_documents
        from markdown_format import md_bytes
        self.run_append()
        meta,body=read_md(self.analysis_path)
        run=meta["runs"][0]
        run["recipe_version"]=3
        records,data=generate(self.data,validate_manifest(self.folder,self.resource,self.data),1,recipe_version=3)
        run["derived"]=records
        for name,content in data.items():
            (self.folder/name).write_bytes(content)
        body,docs=project_documents(self.folder,meta,"")
        self.analysis_path.write_bytes(md_bytes(meta,body))
        for name,content in docs.items():
            (self.folder/name).write_bytes(content)
        self.assertEqual(validate_all(self.root)["runs"],1)
        self.assertEqual(self.run_append()["status"],"UNCHANGED")
        self.data["model"]="another analysis"
        self.run_append()
        current,_=read_md(self.analysis_path)
        self.assertEqual(current["runs"][0],run)
        self.assertEqual(current["runs"][1]["recipe_version"],4)
        self.assertTrue(all((self.folder/k).read_bytes()==v for k,v in data.items()))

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
        self.assertIn("分析履歴と確認範囲",body)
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
        # Old bold sections remain valid; new H3 sections enforce sequence and content.
        c_text=text
        for label in ("観測した特徴","抽出した技法（解釈）","応用方法","適用上の注意","根拠"):
            c_text=c_text.replace("**"+label+"**","### "+label)
        c_text=c_text.replace("[Analysis]("+analysis+")","[Analysis]("+analysis+"#run-1)")
        direct=folder.name+"/"+page_genre_name(folder,"layout")+"#run-1-item-1"
        c_text+="\n[Direct]("+direct+")\n"
        doc.write_bytes(md_bytes(meta,c_text))
        self.assertEqual(validate_source(source,sd),1)
        doc.write_bytes(md_bytes(meta,c_text.replace("#run-1-item-1","#run-1-item-999")))
        with self.assertRaisesRegex(ValueError,"unknown/broken design knowledge link"):
            validate_source(source,sd)
        doc.write_bytes(md_bytes(meta,c_text.replace("### 応用方法\n\nFixture.","### 応用方法")))
        with self.assertRaisesRegex(ValueError,"empty technique section"):
            validate_source(source,sd)
        doc.write_bytes(md_bytes(meta,c_text))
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

    def test_site_index_is_image_free_and_home_first(self):
        from markdown_format import md_bytes
        capture_manifest = self.capture / "site-index.json"
        for slug, label in (("ja-jp-character", "キャラクター"), ("ja-jp-main", "ホーム")):
            url = "https://second.example.com/" + slug.replace("ja-jp-", "ja-jp/")
            capture_manifest.write_text(json.dumps(approve_fixture({
                "device": "pc", "requested_url": url, "url": url,
                "site_title": "Second", "page_slug": slug, "page_label": label,
                "assets": [{"path": "desktop.png", "role": "desktop"}], "errors": []
            }, self.capture)), encoding="utf-8")
            result = register(self.root, capture_manifest, True)
            folder = self.root / result["path"]
            resource, body = read_md(folder / resource_name(folder))
            self.assertIn("![Desktop]", body)
            data = json.loads(json.dumps(self.data))
            data["resource_id"] = resource["id"]
            asset = resource["assets"][0]
            data["evidence"] = [{"id": "e1", "path": asset["path"], "sha256": asset["sha256"]}]
            self.manifest.write_text(json.dumps(data), encoding="utf-8")
            append(self.root, self.manifest, True)
        index = folder.parent / nav_name(folder.parent)
        meta, body = read_md(index)
        pages, analyses = body.split("## ページ別分析", 1)
        for section in (pages, analyses):
            with self.subTest(section=section.splitlines()[0:2]):
                self.assertLess(section.index("| [ホーム]"), section.index("| [キャラクター]"))
        self.assertNotIn("![", body)
        self.assertNotIn("<img", body.lower())
        self.assertEqual(validate_all(self.root)["runs"], 2)
        original = index.read_bytes()
        index.write_bytes(md_bytes(meta, body.replace("## 登録ページ一覧",
            "![不正な代表画像](ja-jp-main/assets/desktop.png)\n\n## 登録ページ一覧", 1)))
        with self.assertRaisesRegex(ValueError, "site index"):
            validate(self.root)
        index.write_bytes(original)
        rows = [line for line in pages.splitlines() if line.startswith("| [")]
        self.assertEqual(len(rows), 2)
        swapped = pages.replace(rows[0], "TEMP", 1).replace(rows[1], rows[0], 1).replace("TEMP", rows[1], 1)
        index.write_bytes(md_bytes(meta, swapped + "## ページ別分析" + analyses))
        with self.assertRaisesRegex(ValueError, "site index"):
            validate(self.root)
        index.write_bytes(original)

    def test_genre_projection_and_source_index_integrity(self):
        self.data["elements"][0]["genre"] = "effect"
        self.run_append()
        effect = self.folder/page_genre_name(self.folder, "effect")
        self.assertTrue(effect.is_file())
        self.assertFalse((self.folder/page_genre_name(self.folder, "ui")).exists())
        meta, body = read_md(self.analysis_path)
        self.assertEqual(meta["document_format"], "genre-v2")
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

    def test_c_format_direct_links_and_legacy_genre_v1(self):
        from analysis_projection import project_documents
        from markdown_format import md_bytes, render_source
        self.run_append()
        meta, body = read_md(self.analysis_path)
        original_runs = meta["runs"]
        _, page_body = read_md(self.resource_path)
        self.assertLess(page_body.index("![Desktop]"),page_body.index("## デザイン分析"))
        self.assertLess(page_body.index("## デザイン分析"),page_body.index("## 取得素材"))
        ui = self.folder/page_genre_name(self.folder,"ui")
        text = ui.read_text(encoding="utf-8")
        self.assertIn('<a name="run-1-item-1"></a>',text)
        self.assertIn('<a name="run-1"></a>',text)
        self.assertIn("[Panel](#run-1-item-1)",text)
        self.assertIn("flat blue",text)
        self.assertIn("要素番号 01",text)
        self.assertIn("[Element Map 01]",text)
        self.assertNotIn("## Run ",text)
        # Portal links are part of the canonical projection contract.
        original = self.resource_path.read_bytes()
        self.resource_path.write_bytes(original.replace(page_genre_name(self.folder,"ui").encode(),b"missing.md"))
        with self.assertRaisesRegex(ValueError,"page genre navigation mismatch"):
            validate(self.root)
        self.resource_path.write_bytes(original)
        # Recreate the old genre-v1 view from identical observations; both formats validate.
        meta["document_format"]="genre-v1"
        index_body, docs=project_documents(self.folder,meta,"")
        self.analysis_path.write_bytes(md_bytes(meta,index_body))
        for name,data in docs.items():
            (self.folder/name).write_bytes(data)
        source = self.folder.parent
        source_index = source/nav_name(source)
        sd, source_body = read_md(source_index)
        source_index.write_bytes(md_bytes(sd,render_source(sd,source,[(self.folder,self.resource)],source_body)))
        self.assertEqual(validate_all(self.root)["runs"],1)
        old=select(self.root,self.folder.parent.name,self.folder.name,"ui",run=1,detail=True,device="pc")
        self.assertIn("## Run 1",old["matches"][0]["markdown"])
        self.assertEqual(self.run_append()["status"],"UNCHANGED")
        self.data["model"]="new observation"
        self.run_append()
        new,_=read_md(self.analysis_path)
        self.assertEqual(new["document_format"],"genre-v2")
        self.assertEqual(new["runs"][0],original_runs[0])
        self.assertEqual(validate_all(self.root)["runs"],2)

    def test_c_format_selects_only_matching_element(self):
        import copy
        second = copy.deepcopy(self.data["elements"][0])
        second["id"]="other"
        second["name"]="Other"
        second["regions"][0]["box"]=[15,1,20,8]
        second["features"][0]["statement"]="different observation"
        self.data["elements"].append(second)
        self.run_append()
        result=select(self.root,self.folder.parent.name,self.folder.name,"ui",query="Other",run=1,detail=True,device="pc")
        detail=result["matches"][0]["markdown"]
        self.assertIn("## Other",detail)
        self.assertIn("different observation",detail)
        self.assertNotIn("flat blue",detail)
        self.assertNotIn("## Panel",detail)

    def test_legacy_recording_portal_does_not_emit_broken_index_anchor(self):
        from analysis_projection import project_documents
        from markdown_format import md_bytes, render_source
        clip, manifest = self.temporal_fixture(audio=False)
        self.append_temporal(clip,manifest)
        meta,_ = read_md(self.analysis_path)
        meta["document_format"] = "genre-v1"
        body,docs=project_documents(self.folder,meta,"")
        self.analysis_path.write_bytes(md_bytes(meta,body))
        for name,data in docs.items():
            (self.folder/name).write_bytes(data)
        source=self.folder.parent
        idx=source/nav_name(source)
        sd,sb=read_md(idx)
        idx.write_bytes(md_bytes(sd,render_source(sd,source,[(self.folder,self.resource)],sb)))
        validate_all(self.root)
        register(self.root,self.capture/"manifest.json",True)
        _,portal=read_md(self.resource_path)
        self.assertIn("### 操作動画・アニメーション",portal)
        self.assertIn("[分析の根拠]("+page_genre_name(self.folder,"ui")+"#run-1)",portal)
        self.assertNotIn(self.analysis_path.name+"#run-1",portal)
        self.assertEqual(validate_all(self.root)["runs"],1)

    def test_distill_links_are_scoped_to_each_technique(self):
        from markdown_format import md_bytes
        from design_knowledge import validate_source
        first=self.run_append()
        self.data["model"]="second model"
        second=self.run_append()
        source=self.folder.parent
        index=source/nav_name(source)
        sd,body=read_md(index)
        doc=source/(source.name+"_layout.md")
        meta={"schema_version":2,"kind":"design-knowledge","source_id":sd["id"],
              "genre":"layout","title":sd["title"]+" — Layout","items":[]}
        content=["# "+meta["title"],"[Title]("+index.name+")"]
        for n,result in enumerate((first,second),1):
            d=next(r for r in result["derived"] if r["kind"]=="wireframe")
            name="Technique "+str(n)
            img=self.folder.name+"/"+d["path"]
            analysis=self.folder.name+"/"+self.analysis_path.name+f"#run-{n}"
            direct=self.folder.name+"/"+page_genre_name(self.folder,"layout")+f"#run-{n}-item-1"
            meta["items"].append({"id":f"technique-{n}","name":name,"scope":"page",
                "evidence":[{"page":self.folder.name,"resource_id":self.resource["id"],
                             "run_id":result["run_id"],"path":d["path"],"sha256":d["sha256"]}]})
            content.extend(["## "+name,"![Image]("+img+")"])
            for label in ("観測した特徴","抽出した技法（解釈）","応用方法","適用上の注意"):
                content.extend(["### "+label,"Fixture."])
            content.extend(["### 根拠","[Analysis]("+analysis+") / [Image]("+img+") / [Direct]("+direct+")"])
        content.insert(2,"![Overview]("+self.folder.name+"/"+meta["items"][0]["evidence"][0]["path"]+")")
        valid="\n\n".join(content)+"\n"
        doc.write_bytes(md_bytes(meta,valid))
        index.write_bytes(md_bytes(sd,body+"\n## デザイン知識\n\n[Layout]("+doc.name+")\n"))
        self.assertEqual(validate_source(source,sd),2)
        # Both targets exist, but technique 2 may not borrow technique 1's Run.
        bad=valid.replace("#run-2-item-1","#run-1-item-1")
        doc.write_bytes(md_bytes(meta,bad))
        with self.assertRaisesRegex(ValueError,"unknown/broken design knowledge link"):
            validate_source(source,sd)
        doc.write_bytes(md_bytes(meta,valid))
        self.assertEqual(validate_all(self.root)["runs"],2)

    def test_invalid_primary_genre(self):
        self.data["elements"][0]["genre"] = "motion"
        with self.assertRaisesRegex(ValueError,"primary analysis genre"):
            self.run_append()

    def temporal_fixture(self, audio=True, extension=".mp4"):
        from dynamic_analysis import inspect, sha
        clip=self.capture/("recording"+extension)
        argv=["ffmpeg","-v","error","-nostdin","-y","-f","lavfi","-i",
              "testsrc2=size=64x48:rate=10:duration=1"]
        if audio:
            argv+=["-f","lavfi","-i","sine=frequency=440:duration=1"]
        argv+=["-c:v","libvpx-vp9","-pix_fmt","yuv420p"] if extension==".webm" else ["-c:v","mpeg4","-q:v","4"]
        if audio:
            argv+=["-c:a","libopus" if extension==".webm" else "aac","-shortest"]
        subprocess.run([*argv,str(clip)],check=True,capture_output=True,timeout=30)
        info=inspect(clip)
        self.assertEqual(info["frame_count"],10)
        self.assertEqual(info["times_ms"],list(range(0,1000,100)))
        self.assertEqual(info["audio"],audio)
        manifest={"analysis_version":4,"resource_id":self.resource["id"],"source_commit":"a"*64,
                  "analyst":"synthetic test","model":None,
                  "capture":{"sha256":sha(clip.read_bytes()),"url":self.resource["source_url"],"end_url":"https://example.com/next",
                             "captured_at":"2026-12-02T00:00:00Z","device":"desktop",
                             "method":"synthetic test recording","review":{"state":"normal","cookie":"absent",
                             "overlay":"absent","note":"synthetic fixture; no real website"},
                             "playback_reviewed":False,"audio_reviewed":audio},
                  "samples":[0,3,9],
                  "actions":[{"id":"start","ms":0,"action":"test event","target":"fixture","basis":"recorded-log"}],
                  "elements":[{"id":"transition","name":"Fixture transition","genre":"ui","trigger":"start",
                               "states":[{"frame":0,"observation":"first synthetic frame"},
                                         {"frame":3,"observation":"middle synthetic frame"},
                                         {"frame":9,"observation":"last synthetic frame"}],
                               "audio_observation":None,
                               "interpretation":"test hypothesis","application":"test application","constraints":"fixture only"},
                              {"id":"sound","name":"Fixture sound","genre":"effect","trigger":None,
                               "states":[{"frame":0,"observation":"first frame"},{"frame":9,"observation":"last frame"}],
                               "audio_observation":{"start_ms":0,"end_ms":900,"statement":"synthetic tone declared by fixture"} if audio else None,
                               "interpretation":"fixture hypothesis","application":"fixture use","constraints":"fixture only"}],
                  "limitations":["synthetic recording only; no real website observation"]}
        return clip,manifest

    def append_temporal(self,clip,m,apply=True):
        self.manifest.write_text(json.dumps(m),encoding="utf-8")
        return append(self.root,self.manifest,apply,clip)

    def test_dynamic_projection_retrieval_and_history(self):
        self.run_append()
        before=read_md(self.analysis_path)[0]["runs"][0]
        registration=self.resource_path.read_bytes()
        clip,m=self.temporal_fixture()
        self.assertEqual(self.append_temporal(clip,m,False)["status"],"PLAN")
        self.assertEqual(len(read_md(self.analysis_path)[0]["runs"]),1)
        result=self.append_temporal(clip,m)
        self.assertEqual(result["status"],"APPENDED")
        meta,body=read_md(self.analysis_path)
        self.assertEqual(meta["runs"][0],before)
        marker=b"\n---\n\n<details>\n<summary>Metadata / "+"登録情報</summary>".encode()
        self.assertEqual(self.resource_path.read_bytes().split(marker)[1],registration.split(marker)[1])
        self.assertIn(page_genre_name(self.folder,"effect"),read_md(self.resource_path)[1])
        run=meta["runs"][1]
        self.assertEqual(run["coverage"],"recorded-sequence")
        index = read_md(self.folder.parent/nav_name(self.folder.parent))[1]
        ui = self.folder.name+"/"+page_genre_name(self.folder,"ui")
        row = next(line for line in index.splitlines() if f"[UI]({ui})" in line)
        self.assertIn(f"[最新の静止画]({ui}#run-1)", row)
        self.assertIn(f"[操作動画]({ui}#run-2)", row)
        self.assertEqual((self.folder/run["media"]["path"]).read_bytes(),clip.read_bytes())
        self.assertEqual([d["ms"] for d in run["derived"]],[0,300,900])
        self.assertIn("元動画",body)
        match=select(self.root,self.folder.parent.name,self.folder.name,"ui",device="pc",query="Fixture transition",run=2,detail=True)
        self.assertEqual(match["matches"][0]["state"],"recorded")
        self.assertIn("300 ms / frame 3",match["matches"][0]["markdown"])
        self.assertIn("連続挙動は未観測",match["matches"][0]["markdown"])
        self.assertIn("https://example.com/next",match["matches"][0]["markdown"])
        self.assertIn("音声の観測", (self.folder/page_genre_name(self.folder,"effect")).read_text(encoding="utf-8"))
        self.assertEqual(self.append_temporal(clip,m)["status"],"UNCHANGED")
        m["model"]="second analyst"
        self.append_temporal(clip,m)
        current=read_md(self.analysis_path)[0]["runs"]
        self.assertEqual(current[1]["media"],current[2]["media"])
        _, portal=read_md(self.resource_path)
        self.assertIn("### 操作動画・アニメーション",portal)
        self.assertNotIn("[Run ",portal)
        self.assertIn("Fixture transition",portal)
        self.assertEqual(portal.count("]("+current[1]["media"]["path"]+")"),1)
        self.assertEqual(len(list((self.folder/"assets").glob("*.mp4"))),1)
        self.data["model"]="static after dynamic"
        self.run_append()
        self.assertEqual(validate_all(self.root)["runs"],4)

    def test_same_recording_name_does_not_hide_different_states(self):
        clip, manifest = self.temporal_fixture(audio=False)
        self.append_temporal(clip, manifest)
        _, body = read_md(self.folder/page_genre_name(self.folder,"ui"))
        self.assertEqual(body.count("last synthetic frame"), 1)
        manifest["elements"][0]["states"][-1]["observation"] = "revised state"
        self.append_temporal(clip, manifest)
        _, body = read_md(self.folder/page_genre_name(self.folder,"ui"))
        current = body.split("## 過去の分析")[0]
        self.assertIn("last synthetic frame", current)
        self.assertIn("revised state", current)

    def test_dynamic_rejects_invalid_timing_review_audio_and_hash(self):
        clip,m=self.temporal_fixture(audio=False)
        import copy
        cases=[]
        bad=copy.deepcopy(m)
        bad["capture"]["audio_reviewed"]=True
        cases.append(bad)
        bad=copy.deepcopy(m)
        bad["capture"]["review"]["state"]="pending"
        cases.append(bad)
        bad=copy.deepcopy(m)
        bad["actions"][0]["ms"]=1001
        cases.append(bad)
        bad=copy.deepcopy(m)
        bad["elements"][0]["states"][1]["frame"]=7
        cases.append(bad)
        bad=copy.deepcopy(m)
        bad["capture"]["sha256"]="0"*64
        cases.append(bad)
        bad=copy.deepcopy(m)
        bad["capture"]["end_url"]="https://other.example/next"
        cases.append(bad)
        bad=copy.deepcopy(m)
        bad["capture"]["device"]="mobile"
        cases.append(bad)
        for bad in cases:
            with self.assertRaises(ValueError):
                self.append_temporal(clip,bad)
        self.assertFalse(self.analysis_path.exists())

    def test_dynamic_cookie_accepted_requires_normal_review(self):
        clip,m=self.temporal_fixture(audio=False,extension=".webm")
        m["capture"]["review"]["cookie"]="accepted"
        m["capture"]["review"]["note"]="synthetic fixture: scoped cookie consent, normal screen"
        self.assertEqual(self.append_temporal(clip,m,False)["status"],"PLAN")
        for state,cookie,overlay in (("pending","accepted","absent"),
                                     ("normal","unknown","absent"),
                                     ("normal","accepted","unknown")):
            import copy
            bad=copy.deepcopy(m)
            bad["capture"]["review"].update(state=state,cookie=cookie,overlay=overlay)
            with self.assertRaises(ValueError):
                self.append_temporal(clip,bad,False)
        self.assertEqual(self.append_temporal(clip,m)["status"],"APPENDED")
        self.assertEqual(validate_all(self.root)["runs"],1)

    def test_dynamic_webm(self):
        clip,m=self.temporal_fixture(audio=False,extension=".webm")
        self.append_temporal(clip,m)
        run=read_md(self.analysis_path)[0]["runs"][0]
        self.assertTrue(run["media"]["path"].endswith(".webm"))
        self.assertEqual([d["ms"] for d in run["derived"]],[0,300,900])
        self.assertEqual(validate_all(self.root)["runs"],1)

    def test_dynamic_audio_interval(self):
        clip,m=self.temporal_fixture()
        m["elements"][1]["audio_observation"]["end_ms"]=30000
        with self.assertRaisesRegex(ValueError,"valid interval"):
            self.append_temporal(clip,m)
        self.assertFalse(self.analysis_path.exists())

    def test_dynamic_detects_frame_hash_and_pixel_tampering(self):
        from dynamic_analysis import verify
        clip,m=self.temporal_fixture(audio=False)
        self.append_temporal(clip,m)
        run=read_md(self.analysis_path)[0]["runs"][0]
        frame=run["derived"][0]
        path=self.folder/frame["path"]
        Image.new("RGB",(64,48),"black").save(path)
        with self.assertRaisesRegex(ValueError,"dynamic frame hash mismatch"):
            validate(self.root)
        frame["sha256"]=sha(path.read_bytes())
        with self.assertRaisesRegex(ValueError,"pixels differ"):
            verify(self.folder,self.resource,run,1,decode=True)

    def test_url_only_rejected(self):
        manifest = self.capture / "url-only.json"
        manifest.write_text(json.dumps({"device": "pc", "requested_url": "https://example.com/news",
                                        "url": "https://example.com/news",
                                        "assets": [], "errors": ["unavailable"]}), encoding="utf-8")
        r = register(self.root, manifest, True, True)
        self.data["resource_id"] = r["resource_id"]
        with self.assertRaisesRegex(ValueError, "URL_ONLY"):
            self.run_append()


if __name__ == "__main__":
    unittest.main()
