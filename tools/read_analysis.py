"""Selective retrieval: return observed names or one Run, never the full metadata."""
import argparse
import json
import re
from pathlib import Path
from markdown_format import GENRES, analysis_file, page_genre_name, read_md, resource_name, genre_run_catalog
from designmemory import ROOT


def select(root,source,page,genre,query=None,run=None,limit=5,detail=False,*,device):
    if device not in ("pc", "mobile"):
        raise ValueError("invalid device")
    if not all(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",x) for x in (source,page)):
        raise ValueError("invalid source/page slug")
    folder=root/"library/references/web"/device/source/page
    resource,_=read_md(folder/resource_name(folder))
    meta,_=read_md(analysis_file(folder))
    records=genre_run_catalog(meta,resource)[genre]
    if query:
        terms=query.casefold().split()
        records=[r for r in records if all(t in " ".join(r["names"]).casefold() for t in terms)]
    if run is not None:
        records=[r for r in records if r["number"]==run]
    path=folder/page_genre_name(folder,genre)
    if not records:
        return {"status":"NO_MATCH","matches":[]}
    if not path.is_file() or path.is_symlink():
        raise ValueError("missing genre document")
    result={"status":"OK","path":path.relative_to(root).as_posix(),"matched_runs":len(records),
            "matches":[{**r,"anchor":"#run-"+str(r["number"])} for r in records[:limit]]}
    if detail:
        _,body=read_md(path)
        sections={int(s.splitlines()[0].split()[-1]):s.rstrip() for s in
                  re.split(r"(?m)(?=^## Run [0-9]+$)",body)[1:]}
        for r in result["matches"]:
            r["markdown"]=sections[r["number"]]
    return result


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=ROOT)
    p.add_argument("--device",choices=("pc","mobile"),required=True)
    p.add_argument("--source",required=True)
    p.add_argument("--page",required=True)
    p.add_argument("--genre",choices=GENRES,required=True)
    p.add_argument("--query")
    p.add_argument("--run",type=int)
    p.add_argument("--limit",type=int,choices=range(1,21),default=5)
    p.add_argument("--detail",action="store_true")
    a=p.parse_args()
    if a.detail and a.run is None:
        p.error("--detail requires explicit --run")
    print(json.dumps(select(a.root.resolve(),a.source,a.page,a.genre,a.query,a.run,a.limit,a.detail,device=a.device),
                     ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
