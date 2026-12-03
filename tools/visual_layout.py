"""Macro/Meso layout analysis. Geometry is declared from visible pixels, not inferred CSS."""
import re
from PIL import Image, ImageDraw
from markdown_format import visible

KINDS = {"background", "heading", "navigation", "content", "action", "overlay", "decoration", "space"}
COLORS = {"background":"#e2e8f0","heading":"#cbd5e1","navigation":"#a5b4cf",
          "content":"#dbeafe","action":"#f4d4a0","overlay":"#f3c6c6",
          "decoration":"#e5e7eb","space":"#ffffff"}
LABELS = {"background":"背景","heading":"見出し","navigation":"ナビゲーション",
          "content":"コンテンツ","action":"操作・案内","overlay":"オーバーレイ",
          "decoration":"装飾","space":"余白"}
ASPECTS = {"structure":"領域分割・構成","grid":"グリッド・整列","spacing":"余白・密度",
           "proportion":"占有率・比率","layers":"レイヤー・重なり","hierarchy":"視覚的階層",
           "balance":"重心・バランス","rhythm":"反復・リズム"}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
DIGITS = ("111101101101111","010110010010111","111001111100111","111001111001111",
          "101101111001001","111100111001111","111100111101111","111001001001001",
          "111101111101111","111101111001111")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def text(v):
    return isinstance(v,str) and bool(v.strip())


def texts(v):
    return isinstance(v,list) and all(text(x) for x in v)


def validate_layout(layout, images, elements):
    require(isinstance(layout,dict) and set(layout)=={"views","groups"}, "layout views/groups required")
    views=layout["views"]
    require(isinstance(views,list) and len(views)==len(images), "layout required for every evidence image")
    by_view={}
    for view in views:
        require(isinstance(view,dict) and set(view)=={"evidence_id","regions","observations",
                "interpretation","application","constraints","limitations"}, "invalid layout view fields")
        eid=view["evidence_id"]
        require(isinstance(eid,str) and eid in images and eid not in by_view, "invalid/duplicate layout evidence")
        require(all(text(view[k]) for k in ("interpretation","application","constraints"))
                and texts(view["limitations"]), "incomplete layout interpretation/application/limits")
        regions=view["regions"]
        require(isinstance(regions,list) and 1<=len(regions)<=24, "1–24 visible layout regions required")
        ids=set()
        w,h=images[eid][1].size
        for region in regions:
            require(isinstance(region,dict) and set(region)=={"id","name","kind","box"},
                    "invalid layout region")
            rid=region["id"]
            require(isinstance(rid,str) and SLUG.fullmatch(rid) and len(rid)<=48 and rid not in ids
                    and text(region["name"]) and region["kind"] in KINDS, "invalid/duplicate layout region ID")
            box=region["box"]
            require(isinstance(box,list) and len(box)==4 and all(type(x) is int for x in box),
                    "layout box must be four integer pixels")
            x0,y0,x1,y1=box
            require(0<=x0<x1<=w and 0<=y0<y1<=h and x1-x0>=2 and y1-y0>=2,
                    "layout box outside evidence")
            ids.add(rid)
        obs=view["observations"]
        require(isinstance(obs,list) and obs, "layout observations required")
        used,aspects=set(),set()
        for o in obs:
            require(isinstance(o,dict) and set(o)=={"aspect","statement","regions"}
                    and o["aspect"] in ASPECTS and text(o["statement"])
                    and texts(o["regions"]) and o["regions"]
                    and set(o["regions"])<=ids, "invalid layout observation/reference")
            used.update(o["regions"])
            aspects.add(o["aspect"])
        require(used==ids, "unexplained layout region")
        require("structure" in aspects, "layout structure observation required")
        by_view[eid]=ids
    require(set(by_view)==set(images), "layout evidence coverage mismatch")
    groups=layout["groups"]
    require(isinstance(groups,list) and len(groups)<=24, "invalid layout groups")
    seen=set()
    element_ids={e["id"] for e in elements}
    for group in groups:
        require(isinstance(group,dict) and set(group)=={"id","name","members","element_ids",
                "observation","interpretation","application","constraints"}, "invalid group fields")
        gid=group["id"]
        require(isinstance(gid,str) and SLUG.fullmatch(gid) and len(gid)<=48 and gid not in seen
                and all(text(group[k]) for k in ("name","observation","interpretation","application","constraints")),
                "invalid/duplicate group")
        seen.add(gid)
        members=group["members"]
        require(isinstance(members,list) and len(members)>=2, "group needs at least two region references")
        refs=set()
        for member in members:
            require(isinstance(member,dict) and set(member)=={"evidence_id","region_id"},
                    "invalid group member")
            eid,rid=member["evidence_id"],member["region_id"]
            require(isinstance(eid,str) and isinstance(rid,str) and eid in by_view
                    and rid in by_view[eid] and (eid,rid) not in refs, "invalid/duplicate group member")
            refs.add((eid,rid))
        require(len({e for e,_ in refs})==1, "group must describe relationships within one captured view")
        require(texts(group["element_ids"]) and len(set(group["element_ids"]))==len(group["element_ids"])
                and set(group["element_ids"])<=element_ids, "invalid group element reference")


def number(draw,x,y,n,scale):
    for i,d in enumerate(f"{n:02d}"):
        for j,bit in enumerate(DIGITS[int(d)]):
            if bit=="1":
                xx=x+(i*4+j%3)*scale
                yy=y+(j//3)*scale
                draw.rectangle((xx,yy,xx+scale-1,yy+scale-1),fill="white")


def rail_slots(regions,height,badge_h,pitch,scale):
    ordered=sorted(enumerate(regions,1),key=lambda p:(p[1]["box"][1]+p[1]["box"][3],p[0]))
    positions=[]
    for _,r in ordered:
        desired=(r["box"][1]+r["box"][3])//2-badge_h//2
        positions.append(max(scale,desired,positions[-1]+pitch if positions else scale))
    for i in range(len(positions)-1,-1,-1):
        ceiling=height-badge_h-scale if i==len(positions)-1 else positions[i+1]-pitch
        positions[i]=min(positions[i],ceiling)
    return positions


PREVIEW_MAX_WIDTH = 960
PREVIEW_MAX_HEIGHT = 1600


def map_preview(source):
    """Aspect-preserving overview; original PNG and pixel boxes remain canonical."""
    w,h=source.size
    # Integer arithmetic avoids rounding differences across platforms.
    if w<=PREVIEW_MAX_WIDTH and h<=PREVIEW_MAX_HEIGHT:
        return source.copy()
    if w*PREVIEW_MAX_HEIGHT>=h*PREVIEW_MAX_WIDTH:
        nw,nh=PREVIEW_MAX_WIDTH,max(1,h*PREVIEW_MAX_WIDTH//w)
    else:
        nw,nh=max(1,w*PREVIEW_MAX_HEIGHT//h),PREVIEW_MAX_HEIGHT
    return source.resize((nw,nh),Image.Resampling.LANCZOS)


def preview_box(box, source_size, preview_size):
    w,h=source_size
    nw,nh=preview_size
    x0,y0,x1,y1=box
    return [x0*nw//w,y0*nh//h,(x1*nw+w-1)//w,(y1*nh+h-1)//h]


def diagrams(source, regions, recipe_version=2):
    """Use a right-side callout rail. Source image retains its pixel scale.
    Labels are drawn last; no badge can be hidden by another region's border.
    """
    if recipe_version==4:
        original_size=source.size
        source=map_preview(source)
        regions=[{**r,"box":preview_box(r["box"],original_size,source.size)} for r in regions]
    w,h=source.size
    scale=(max(4,min(6,w//90)) if w>=100 else max(2,min(5,w//160))) if recipe_version==4 else max(2,min(5,w//160))
    badge_w,badge_h=9*scale,7*scale
    pitch=badge_h+max(4,scale*2)
    height=max(h,len(regions)*pitch+scale*2)
    rail=max(32,badge_w+scale*5)
    layout=Image.new("RGB",(w+rail,height),"#f5f7fa")
    layout.paste(source,(0,0))
    wire=Image.new("RGB",(w+rail,height),"#f5f7fa")
    ld,wd=ImageDraw.Draw(layout),ImageDraw.Draw(wire)
    wd.rectangle((0,0,w-1,h-1),fill="white",outline="#64748b")
    # Draw in declared visible back-to-front order. A region is a bounding box,
    # not a claim about the exact shape or hidden content.
    for region in regions:
        x0,y0,x1,y1=region["box"]
        box=(x0,y0,x1-1,y1-1)
        wd.rectangle(box,fill=COLORS[region["kind"]],outline="#526579",width=max(1,scale//2))
        ld.rectangle(box,outline="white",width=scale+1)
        ld.rectangle(box,outline="#163b55",width=max(1,scale//2))
    # Order the rail by vertical position to reduce crossed leader lines.
    ordered=sorted(enumerate(regions,1),key=lambda p:(p[1]["box"][1]+p[1]["box"][3],p[0]))
    positions = rail_slots(regions,height,badge_h,pitch,scale) if recipe_version in (3,4) else [scale+slot*pitch for slot in range(len(ordered))]
    for slot,(n,region) in enumerate(ordered):
        x0,y0,x1,y1=region["box"]
        y=min(h-1,max(0,(y0+y1)//2))
        by=positions[slot]
        bx=w+scale*3
        anchor=(x1-1,y)
        for draw in (ld,wd):
            draw.line([anchor,(w+scale,y),(bx,by+badge_h//2)],fill="#163b55",width=max(1,scale//2))
            draw.ellipse((anchor[0]-scale,anchor[1]-scale,anchor[0]+scale,anchor[1]+scale),
                         fill="#163b55",outline="white")
    for slot,(n,region) in enumerate(ordered):
        by=positions[slot]
        bx=w+scale*3
        for draw in (ld,wd):
            draw.rectangle((bx,by,bx+badge_w-1,by+badge_h-1),fill="#163b55",outline="white")
            number(draw,bx+scale,by+scale,n,scale)
    return layout,wire


def layout_recipes(manifest,images,run_number,recipe_version=2):
    prefix=f"assets/analysis-r{run_number:02d}-"
    for view in manifest["layout"]["views"]:
        eid=view["evidence_id"]
        evidence,source,_=images[eid]
        maps=diagrams(source,view["regions"],recipe_version)
        for kind,pixels in zip(("layout-map","wireframe"),maps):
            yield {"kind":kind,"path":prefix+eid+"-"+kind+".png","evidence_id":eid,
                   "source_path":evidence["path"],"source_sha256":evidence["sha256"],
                   "regions":view["regions"]},pixels


def render_layout(manifest, records):
    lines=["### 全体Layout分析（Macro）","",
           "図は保存時に見える範囲の抽象化です。右側の番号は領域凡例と対応し、隠れた画面は補完していません。",""]
    evidence={e["id"]:e for e in manifest["evidence"]}
    refs={}
    for view in manifest["layout"]["views"]:
        eid=view["evidence_id"]
        e=evidence[eid]
        lines += [f"#### {visible(e['path'].split('/')[-1])} — 全体構成","",
                  f"[元画像]({e['path']})",""]
        for kind,title in (("layout-map","Layout Map（実画像の領域）"),("wireframe","Wireframe（抽象化）")):
            rec=next(r for r in records if r["kind"]==kind and r["evidence_id"]==eid)
            lines += [f"**{title}**","",f"![{title}]({rec['path']})",""]
        lines += ["| 番号 | 領域 | 役割 |","|---|---|---|"]
        for n,r in enumerate(view["regions"],1):
            refs[(eid,r["id"])]=f"{n:02d}. {visible(r['name'])}"
            lines.append(f"| {n:02d} | {visible(r['name'])} | {LABELS[r['kind']]} |")
        lines += ["","**観測したLayout**",""]
        for o in view["observations"]:
            labels=" / ".join(refs[(eid,r)] for r in o["regions"])
            lines.append(f"- **{ASPECTS[o['aspect']]}：** {visible(o['statement'])}（{labels}）")
        lines += ["","**視覚的階層・視線・バランスの解釈（仮説）**","",
                  visible(view["interpretation"]),"","**応用方法**","",visible(view["application"]),
                  "","**適用上の注意**","",visible(view["constraints"]),""]
        if view["limitations"]:
            lines += ["**未観測事項**",""]+["- "+visible(x) for x in view["limitations"]]+[""]
    if manifest.get("responsive"):
        lines += ["#### Desktop・Mobileの配置比較","",visible(manifest["responsive"]),""]
    return lines,refs


def render_groups(manifest,refs):
    groups=manifest["layout"]["groups"]
    if not groups:
        return []
    elements={e["id"]:e["name"] for e in manifest["elements"]}
    lines=["### グループ・セクション分析（Meso）",""]
    for group in groups:
        names=" / ".join(refs[(m["evidence_id"],m["region_id"])] for m in group["members"])
        eid=group["members"][0]["evidence_id"]
        path=next(e["path"] for e in manifest["evidence"] if e["id"]==eid)
        lines += ["#### "+visible(group["name"]),"",f"[元画像]({path}) — {names}","",
                  "**観測した関係**","",visible(group["observation"]),"",
                  "**解釈（仮説）**","",visible(group["interpretation"]),"",
                  "**応用方法**","",visible(group["application"]),"",
                  "**適用上の注意**","",visible(group["constraints"]),""]
        if group["element_ids"]:
            lines += ["関連する個別要素： "+ " / ".join(visible(elements[e]) for e in group["element_ids"]),""]
    return lines
