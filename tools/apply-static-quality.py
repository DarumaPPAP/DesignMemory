import os,json,hashlib,sys
from pathlib import Path
from PIL import Image,ImageChops
sys.path.insert(0,str(Path.cwd()/"tools"))
from capture_quality import full_page_conflicts
from markdown_format import read_md,md_bytes,resource_name,analysis_file,page_genre_name
from visual_elements import validate_manifest,generate
from analysis_projection import project_documents
from analyze import validate_all, append
from designmemory import validate
from read_analysis import select

root=Path(os.environ["REPLAY_ROOT"])
registration_state=validate(root)
old_state=validate_all(root)
assert old_state["runs"]==12
reports=[]
for index in sorted(root.glob("library/references/web/*/zenless-zone-zero/*/*_analysis_index.md")):
    folder=index.parent
    resource_path=folder/resource_name(folder)
    original=resource_path.read_bytes()
    resource,_=read_md(resource_path)
    meta,body=read_md(index)
    assert len(meta["runs"])==1
    run=meta["runs"][0]
    assert run["recipe_version"]==3
    manifest=run["element_manifest"]
    original_ids=(run["run_id"],run["input_sha256"],run["source_commit"])
    original_run={k:v for k,v in run.items() if k not in ("recipe_version","derived")}
    original_manifest=json.dumps(manifest,sort_keys=True,ensure_ascii=False)
    files={d["path"]:(folder/d["path"]).read_bytes() for d in run["derived"]}
    originals={a["path"]:hashlib.sha256((folder/a["path"]).read_bytes()).hexdigest() for a in resource["assets"]}
    before_layout=(folder/page_genre_name(folder,"layout")).read_bytes()
    device,source,page=folder.parts[-3:]
    item=next(e["name"] for e in manifest["elements"] if e.get("genre")=="ui")
    old_result=select(root,source,page,"ui",query=item,run=1,detail=True,device=device)
    records,writes=generate(manifest,validate_manifest(folder,resource,manifest),1,recipe_version=4)
    assert set(writes)==set(files), "derived ownership/count changed"
    # Compare original Crop pixels exactly, not PNG compressed byte streams.
    import io
    for d in records:
        if d["kind"]=="crop":
            with Image.open(io.BytesIO(files[d["path"]])) as a, Image.open(io.BytesIO(writes[d["path"]])) as b:
                assert a.size==b.size and ImageChops.difference(a.convert("RGB"),b.convert("RGB")).getbbox() is None
    run.update(recipe_version=4,derived=records)
    new_body,docs=project_documents(folder,meta,"")
    index.write_bytes(md_bytes(meta,new_body))
    for name,data in writes.items():
        (folder/name).write_bytes(data)
    for name,data in docs.items():
        (folder/name).write_bytes(data)
    assert (run["run_id"],run["input_sha256"],run["source_commit"])==original_ids
    assert resource_path.read_bytes()==original
    assert {k:v for k,v in run.items() if k not in ("recipe_version","derived")}==original_run
    assert json.dumps(run["element_manifest"],sort_keys=True,ensure_ascii=False)==original_manifest
    assert originals=={a["path"]:hashlib.sha256((folder/a["path"]).read_bytes()).hexdigest() for a in resource["assets"]}
    new_result=select(root,source,page,"ui",query=item,run=1,detail=True,device=device)
    assert old_result==new_result, "UI retrieval changed"
    after_layout=(folder/page_genre_name(folder,"layout")).read_bytes()
    path=Path(os.environ["RUNNER_TEMP"])/"same-manifest.json"
    path.write_text(original_manifest,encoding="utf-8")
    duplicate=append(root,path,True)
    assert duplicate["status"]=="UNCHANGED" and duplicate["run_id"]==original_ids[0] and duplicate["changed"]==[]
    reports.append({"page":device+"/"+page,"derived":len(records),"before_png":sum(map(len,files.values())),
                    "after_png":sum(map(len,writes.values())),"before_layout":len(before_layout),
                    "after_layout":len(after_layout),"inline_before":before_layout.count(b"!["),
                    "inline_after":after_layout.count(b"!["),"ui_unchanged":True})
assert len(reports)==12
new_state=validate_all(root)
assert new_state==old_state
assert validate(root)==registration_state
total={k:sum(r[k] for r in reports) for k in ("derived","before_png","after_png","before_layout","after_layout","inline_before","inline_after")}
assert total["after_png"]<total["before_png"] and total["after_layout"]<total["before_layout"]
print("REPLAY_REPORT "+json.dumps({"pages":reports,"total":total,"validator":new_state},ensure_ascii=False))
