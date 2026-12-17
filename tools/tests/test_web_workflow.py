"""Small deterministic integration fixture, not a live-site or analyst-quality evaluation."""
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
from capture_execute import execute
from capture_plan import validate_files
from capture_quality import VIEWPORT
from material_gate import check_scope, sha_file
from markdown_format import analysis_name, md_bytes, nav_name, read_md, resource_name
from state_explorer import write_result
from web_state_graph import run_graph
from test_material_gate import ROOT, URL, STAMP, review_result, save_plan, write


def init_library(root):
    for rel in ("library", "library/references", "library/references/web",
                "library/references/web/pc", "library/references/web/mobile",
                "library/references/game", "library/references/graphics",
                "library/references/video", "library/creations", "library/knowledge"):
        folder = root / rel
        folder.mkdir(parents=True, exist_ok=True)
        (folder / (folder.name + "_index.md")).write_text("# fixture\n", encoding="utf-8")


class WorkflowCommands(unittest.TestCase):
    def cli(self, script, *args, ok=True):
        result = subprocess.run([sys.executable, str(ROOT / "tools" / script), *map(str,args)],
                                capture_output=True, text=True, encoding="utf-8", timeout=60)
        if ok:
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            return json.loads(result.stdout)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        return result


@unittest.skipUnless(os.environ.get("DESIGNMEMORY_BROWSER_TESTS") == "1", "browser fixture opt-in")
class WorkflowBrowserTests(WorkflowCommands):
    def test_two_device_scope_explore_collect_register_analyze_distill(self):
        from playwright.sync_api import sync_playwright
        from read_analysis import select
        html = """<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
        <title>Workflow fixture</title><style>html,body{margin:0;background:white}
        main{margin:16px;width:120px;height:80px;background:rgb(24,80,144)}</style><main id="panel"></main>"""
        def respond(route):
            if route.request.method == "GET" and route.request.url == URL:
                route.fulfill(status=200, content_type="text/html", body=html)
            else:
                route.abort()

        with tempfile.TemporaryDirectory() as temp:
            area = Path(temp)
            root = area / "repo"
            init_library(root)
            plans = {}
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch()
                try:
                    for device in ("pc","mobile"):
                        policy = {"fixture":False,"hosts":{"fixture.example"},"allowed_urls":{URL},
                                  "semantic_replay":True,"interaction_gate":True,"safe_ui":True,
                                  "viewport":VIEWPORT[device]}
                        graph = run_graph(browser, playwright, device, URL, policy,
                                          lambda context: context.route("**/*", respond),
                                          lambda page: None, max_seconds=15)
                        self.assertIsNone(graph["initial_error"], graph["initial_error"])
                        graph.update(schema_version=1, status="OBSERVED", entry_url=URL, allowed_urls=[URL],
                                     viewport=VIEWPORT[device], observed_at=STAMP)
                        job = area / device
                        self.assertEqual(write_result(graph,job)["status"],"VALID_DRAFT")
                        self.assertTrue((job/"design-discovery-log.md").is_file())
                        self.assertFalse((job/"approval.json").exists())
                        plan_path = job/"capture-plan.json"
                        self.assertEqual(validate_files(plan_path)["status"],"VALID_DRAFT")
                        plan = json.loads(plan_path.read_bytes())
                        self.assertEqual({t["kind"] for t in plan["tasks"]},{"full_page","detail"})
                        self.assertEqual(len({t["capture_set_id"] for t in plan["tasks"]}),1)
                        with patch("capture_execute.capture") as capture:
                            with self.assertRaises((ValueError,OSError)):
                                execute(job,[],None)
                            capture.assert_not_called()
                        # The test is the independent oracle for this synthetic static page.
                        # Never use the fixture approval/review in real operation.
                        digest = save_plan(job,plan)
                        receipt = job / "approval.json"
                        record = json.loads(receipt.read_bytes())
                        record.update(approval_basis="delegated_request", approved_by="synthetic agent",
                                      approval_reference="fixture request scope")
                        write(receipt,record)
                        plans[device] = (job,plan,digest)
                finally:
                    browser.close()
            scope = write(area/"scope.json",{"schema_version":1,"approval_basis":"delegated_request","approved_by":"synthetic agent",
                          "approved_at":STAMP,"approval_reference":"fixture only",
                          "plans":[{"plan":device+"/capture-plan.json","sha256":item[2]}
                                   for device,item in plans.items()]})
            self.assertEqual(check_scope(scope)["status"],"BLOCKED")
            reviewed = {}
            for device,(job,plan,digest) in plans.items():
                with patch("capture_web.public_network",side_effect=lambda url:url), \
                     patch("capture_execute.route_request",side_effect=lambda route,*a,**kw:respond(route)):
                    result = execute(job,[],None)
                self.assertEqual(result["status"],"PENDING_REVIEW",result)
                batch = job/"captures"/plan["tasks"][0]["capture_set_id"]
                manifest_path = batch/"manifest.json"
                manifest = json.loads(manifest_path.read_bytes())
                self.assertEqual(len(manifest["assets"]),1)
                asset = manifest["assets"][0]
                self.assertEqual(asset["visual_review"]["state"],"pending")
                image = batch/asset["path"]
                with Image.open(image) as im:
                    self.assertEqual(im.size,(VIEWPORT[device]["width"],VIEWPORT[device]["height"]))
                    self.assertEqual(im.convert("RGB").getpixel((20,20)),(24,80,144))
                    self.assertEqual(im.convert("RGB").getpixel((150,20)),(255,255,255))
                self.assertEqual(check_scope(scope)["status"],"BLOCKED")
                asset["visual_review"].update(state="normal",cookie="absent",overlay="absent",
                                              note="Independent synthetic panel and background pixel oracle.")
                write(manifest_path,manifest)
                for task in plan["tasks"]:
                    review_result(job,plan,digest,task,manifest_path,batch/"trace.json")
                reviewed[device] = manifest_path
                if device == "pc":
                    self.assertEqual(check_scope(scope)["status"],"BLOCKED")
                    self.assertFalse(any((root/"library/references/web/pc").glob("*/")))
            self.assertEqual(self.cli("material_gate.py",scope)["status"],"READY_TO_ANALYZE")

            # Register with the same material manifests and then exercise the real append CLI.
            for device,material in reviewed.items():
                self.cli("designmemory.py","--root",root,"register-web","--manifest",material)
                registered = self.cli("designmemory.py","--root",root,"register-web","--manifest",material,"--apply")
                folder = root/registered["path"]
                resource,_ = read_md(folder/resource_name(folder))
                self.assertEqual(resource["device"],device)
                self.assertEqual(resource["source_url"],URL)
                asset = resource["assets"][0]
                image = folder/asset["path"]
                self.assertEqual(sha_file(image),asset["sha256"])
                self.assertEqual(sha_file(image),json.loads(material.read_bytes())["assets"][0]["visual_review"]["sha256"])
                analysis_path = folder/analysis_name(folder)
                box = [16,16,136,96]
                data = {"analysis_version":3,"resource_id":resource["id"],"source_commit":"a"*64,
                        "analyst":"synthetic fixture","model":None,
                        "evidence":[{"id":"e1","path":asset["path"],"sha256":asset["sha256"]}],
                        "overview":"Blue panel on white background.",
                        "layout":{"views":[{"evidence_id":"e1",
                                  "regions":[{"id":"panel","name":"Panel","kind":"content","box":box}],
                                  "observations":[{"aspect":"structure","statement":"Inset panel","regions":["panel"]}],
                                  "interpretation":"Isolated visual group","application":"Separate small visual group",
                                  "constraints":"Synthetic page only","limitations":[]}],"groups":[]},
                        "elements":[{"id":"panel","name":"Panel","scope":"web-ui","genre":"ui",
                                    "regions":[{"evidence_id":"e1","box":box}],
                                    "features":[{"aspect":"surface","statement":"Flat blue surface"}],
                                    "nuance":"Strong contrast","application":"Separate visual group",
                                    "constraints":"Synthetic page only"}],"limitations":["Synthetic static fixture only"]}
                manifest = write(area/(device+"-analysis.json"),data)
                args = ["--root",root,"append","--manifest",manifest,"--material-scope",scope]
                # A previously READY scope is not a reusable permission token.
                other = "mobile" if device=="pc" else "pc"
                other_job,other_plan,_ = plans[other]
                missing = other_job/"results"/(other_plan["tasks"][0]["id"]+".json")
                original = missing.read_bytes()
                missing.unlink()
                self.cli("analyze.py",*args,"--apply",ok=False)
                self.assertFalse(analysis_path.exists())
                missing.write_bytes(original)
                self.assertEqual(self.cli("analyze.py",*args)["status"],"PLAN")
                self.assertFalse(analysis_path.exists())
                result = self.cli("analyze.py",*args,"--apply")
                self.assertEqual(result["status"],"APPENDED")
                self.assertEqual(self.cli("analyze.py",*args,"--apply")["status"],"UNCHANGED")
                self.assertEqual(read_md(folder/resource_name(folder))[0],resource)
                self.assertEqual(sha_file(image),asset["sha256"])
                for item in result["derived"]:
                    with Image.open(folder/item["path"]) as im:
                        im.load()
                lookup = select(root,folder.parent.name,folder.name,"ui",device=device,query="Panel",run=1,detail=True)
                self.assertEqual(lookup["status"],"OK")
                # Manual Distill contract: reference a verified wireframe, not copied imagery.
                source = folder.parent
                index = source/nav_name(source)
                sd,body = read_md(index)
                doc = source/(source.name+"_layout.md")
                derived = next(r for r in result["derived"] if r["kind"]=="wireframe")
                link = folder.name+"/"+derived["path"]
                meta = {"schema_version":2,"kind":"design-knowledge","source_id":sd["id"],
                        "genre":"layout","title":sd["title"]+" — Layout",
                        "items":[{"id":"inset-panel","name":"Inset panel","scope":"page",
                                  "evidence":[{"page":folder.name,"resource_id":resource["id"],
                                               "run_id":result["run_id"],"path":derived["path"],
                                               "sha256":derived["sha256"]}]}]}
                prose = "# "+meta["title"]+"\n\n[Title]("+index.name+")\n\n## Inset panel\n\n![Panel]("+link+")\n\n"
                for label,note in [("観測した特徴","Inset blue panel."),("抽出した技法（解釈）","Separate visual group."),
                                   ("応用方法","Use margin and contrast."),("適用上の注意","Synthetic example only.")]:
                    prose += "### "+label+"\n\n"+note+"\n\n"
                prose += "### 根拠\n\n[Analysis]("+folder.name+"/"+analysis_path.name+"#run-1) / [Image]("+link+")\n"
                doc.write_bytes(md_bytes(meta,prose))
                index.write_bytes(md_bytes(sd,body+"\n## デザイン知識\n\n[Layout]("+doc.name+")\n"))
                self.cli("designmemory.py","--root",root,"validate")
                self.cli("analyze.py","--root",root,"validate")
            self.assertEqual(self.cli("analyze.py","--root",root,"validate")["runs"],2)
            self.assertEqual(check_scope(scope)["status"],"READY_TO_ANALYZE")


if __name__ == "__main__":
    unittest.main()
