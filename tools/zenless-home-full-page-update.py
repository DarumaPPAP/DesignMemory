"""One-off replay of approved captures. Never runs against main directly."""
import copy
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

root=Path(os.environ["REPLAY_ROOT"])
tmp=Path(os.environ["RUNNER_TEMP"])/"zenless-home-review"
tmp.mkdir()
capture=tmp/"capture"
capture.mkdir()
sys.path.insert(0,str(root/"tools"))
from designmemory import read_md
from capture_composition import add_composition, verify_composition
page=root/"library/references/web/pc/zenless-zone-zero/home"
doc=page/"zenless-zone-zero_home.md"
index=page/"zenless-zone-zero_home_analysis_index.md"
def run(*args):
    p=subprocess.run(args,cwd=root,check=True,text=True,stdout=subprocess.PIPE)
    print(p.stdout,flush=True)
    return p.stdout
def cli(name,*args):
    return json.loads(run(sys.executable,"tools/"+name+".py",*args))
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def save(name, value):
    p=tmp/name
    p.write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding="utf-8")
    return p
def check_diff(allowed):
    names=run("git","diff","--cached","--name-only").splitlines()
    assert names and all(any(x.startswith(p) for p in allowed) for x in names), names
    return names
def commit(message):
    run("git","commit","-m",message)
    return run("git","rev-parse","HEAD").strip()

before,_=read_md(doc)
old_analysis,_=read_md(index)
assert before["id"]=="642d65f7-5d84-4dde-8eea-b9ef7a73c6c8"
old_files={p.relative_to(root).as_posix():sha(p) for p in page.glob("assets/*")}
assert len(before["latest_capture"])==7
assert not any(a["role"].endswith("-full") for a in before["assets"])
assets=[]
for path in before["latest_capture"]:
    a=next(a for a in before["assets"] if a["path"]==path)
    review=before["capture_reviews"][path]
    assert review["state"]=="normal" and sha(page/path)==a["sha256"]==review["sha256"]
    shutil.copyfile(page/path,capture/Path(path).name)
    assets.append({"path":Path(path).name,"role":a["role"],"captured_at":a["captured_at"],
                   "viewport":a["viewport"],"scroll":before["capture_geometry"][path],
                   "visual_review":copy.deepcopy(review)})
manifest={"device":"pc","requested_url":before["source_url"],"url":before["source_url"],
          "assets":assets,"errors":["desktop-full: 元Nativeはキャラクター・章見出し欠落のため除外。2026-12-03取得済み同一Detailをscroll-stitch-v1で再構成。新規撮影ではない。"]}
full=add_composition(manifest,capture)
# Agent visually reviewed the same approved source images and the prior composition;
# require the identical source strips and seams before reusing that attestation.
assert full["visual_review"]["composition"]["cuts"]==[800,1584,2250,2970,3664,4327],full
full["visual_review"].update(state="normal",cookie="accepted",overlay="absent",
    note="元の正常な7 Detailと全体合成を目視照合。車両、キャラクター02、映像03、ニュース04、設定05、ゲーム特徴06、フッターが表示され、告知・Cookie遮蔽なし。6継ぎ目の整合を確認。右端の固定章ナビは複数時点を含むため全体Layout用。新規撮影ではない。")
mp=capture/"manifest.json"
mp.write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
plan=cli("designmemory","register-web","--manifest",str(mp))
assert plan["new_assets"]==1 and plan["reused_assets"]==7 and plan["full_page"]=="stitched",plan
registered=cli("designmemory","register-web","--manifest",str(mp),"--apply")
again=cli("designmemory","register-web","--manifest",str(mp),"--apply")
assert not again["changed"],again
after,_=read_md(doc)
assert after["id"]==before["id"] and after["favorite"]==before["favorite"]
assert all(a in after["assets"] for a in before["assets"])
assert read_md(index)[0]==old_analysis
assert all(sha(root/p)==d for p,d in old_files.items())
cli("designmemory","validate")
cli("analyze","validate")
save("registration-result.json",{"plan":plan,"apply":registered,"repeat":again})
run("git","add","library/")
reg_paths=check_diff(["library/references/web/pc/zenless-zone-zero/home/","library/references/web/pc/zenless-zone-zero/zenless-zone-zero_index.md","library/references/web/pc/pc_index.md"])
reg_commit=commit("Register reviewed stitched PC Home Full Page from existing Details")
run("git","push","origin","HEAD:refs/heads/data/zenless-home-full-page")
m=json.loads("{\"analysis_version\":3,\"resource_id\":\"642d65f7-5d84-4dde-8eea-b9ef7a73c6c8\",\"source_commit\":\"REGISTRATION_COMMIT\",\"analyst\":\"ChatGPT\",\"model\":\"GPT-6.2\",\"evidence\":[{\"id\":\"e1\",\"path\":\"assets/desktop-full.png\",\"sha256\":\"FULL_SHA\"}],\"overview\":\"1440×4835の実スクロール合成では、車両の導入からキャラクター02、映像03、ニュース04、設定05、ゲーム特徴06、黒いフッターへ続く縦方向の構成が一枚で確認できる。白灰の地、黒の斜線帯、蛍光黄緑の見出し面を反復し、見出しと画像の左右を入れ替えて章の変化を出している。\",\"layout\":{\"views\":[{\"evidence_id\":\"e1\",\"regions\":[{\"id\":\"hero\",\"name\":\"01 車両キービジュアルとダウンロード導線\",\"kind\":\"content\",\"box\":[0,55,1440,960]},{\"id\":\"characters\",\"name\":\"02 キャラクター紹介：左見出し・中央人物・右名称\",\"kind\":\"content\",\"box\":[0,940,1440,1573]},{\"id\":\"separator-a\",\"name\":\"黒い斜線と丸い端の間隔\",\"kind\":\"decoration\",\"box\":[88,1573,1440,1785]},{\"id\":\"video\",\"name\":\"03 映像資料：左サムネイル・右見出し\",\"kind\":\"content\",\"box\":[0,1785,1440,2228]},{\"id\":\"film\",\"name\":\"フィルム状の水平区切り\",\"kind\":\"decoration\",\"box\":[0,2228,1180,2265]},{\"id\":\"news\",\"name\":\"04 ニュース情報：左見出し・右記事\",\"kind\":\"content\",\"box\":[0,2510,1440,2953]},{\"id\":\"separator-b\",\"name\":\"ニュースから設定への黒い斜線帯\",\"kind\":\"decoration\",\"box\":[88,2953,1440,3168]},{\"id\":\"world\",\"name\":\"05 設定ファイル：左画像・右見出しとDrip Fest\",\"kind\":\"content\",\"box\":[0,3168,1440,3660]},{\"id\":\"features\",\"name\":\"06 ゲームの特徴：左見出し・右ゲーム画像\",\"kind\":\"content\",\"box\":[0,3880,1440,4410]},{\"id\":\"footer\",\"name\":\"SNS・TOP・企業ロゴ・権利表記\",\"kind\":\"navigation\",\"box\":[0,4410,1440,4835]},{\"id\":\"header\",\"name\":\"上端黒ヘッダー\",\"kind\":\"navigation\",\"box\":[0,0,1440,55]}],\"observations\":[{\"aspect\":\"structure\",\"statement\":\"上端ヘッダー、車両を大きく扱う導入、番号02〜06の章、SNS・企業情報フッターの順。矩形は合成画像上の概算外接範囲であり、CSSの境界ではない。\",\"regions\":[\"header\",\"hero\",\"characters\",\"video\",\"news\",\"world\",\"features\",\"footer\"]},{\"aspect\":\"rhythm\",\"statement\":\"02/04/06は左側に蛍光色の見出し、03は右側、05は白灰面の右側に黒文字の見出しが置かれる。画像の向きを交互に変えつつ番号表現を共通化している。\",\"regions\":[\"characters\",\"video\",\"news\",\"world\",\"features\"]},{\"aspect\":\"spacing\",\"statement\":\"キャラクターと映像、ニュースと設定の間に黒い斜線面が広がる。映像の下端には白い角丸矩形の反復帯があり、次章への区切りになる。\",\"regions\":[\"separator-a\",\"film\",\"separator-b\"]},{\"aspect\":\"balance\",\"statement\":\"導入は車両が中央から左に張り出し、人物紹介は中央に大きな人物を重ねる。ニュースとゲーム特徴は右側に主要画像を置き、左の見出し面と対を作る。\",\"regions\":[\"hero\",\"characters\",\"news\",\"features\"]},{\"aspect\":\"hierarchy\",\"statement\":\"冒頭のヘッダーに小さな操作項目が集中し、各章の大きい番号と主要画像が本文の階層を作り、末尾は黒面と小さなロゴ・リンク群へ密度が変化する。\",\"regions\":[\"header\",\"hero\",\"characters\",\"video\",\"news\",\"world\",\"features\",\"footer\"]}],\"interpretation\":\"章番号・斜め帯の連続性が長いページを一つの視覚体系として結び、左右の反転が単調な縦積みを避けると考えられる。実際の視線計測ではない。\",\"application\":\"全体幅を貫く共通の斜線帯と章番号の書式を先に定義し、各章のメイン画像と見出しを交互に配置する。導入とフッターでは情報密度を変え、主コンテンツの区切りを明示する。\",\"constraints\":\"幅の狭い画面では左右配置をそのまま縮めない。合成画像で反復した固定章ナビを本文の独立した章とは数えない。画像や見出しを斜線で隠しすぎない。\",\"limitations\":[\"同一取得一式の7 Detailを合成した画像。単一時刻のNative撮影ではない。右端の固定ナビは複数のスクロール時点が残る。\",\"章範囲は見える画素からの概算。CSS、動的遷移、操作状態、MobileはこのRunでは未観測。\"]}],\"groups\":[{\"id\":\"chapter-alternation\",\"name\":\"番号見出しと主画像の左右交替\",\"members\":[{\"evidence_id\":\"e1\",\"region_id\":\"characters\"},{\"evidence_id\":\"e1\",\"region_id\":\"video\"},{\"evidence_id\":\"e1\",\"region_id\":\"news\"},{\"evidence_id\":\"e1\",\"region_id\":\"world\"},{\"evidence_id\":\"e1\",\"region_id\":\"features\"}],\"element_ids\":[],\"observation\":\"02・04・06は左見出しと右寄りの内容、03・05は右見出しと左寄りの内容を持つ。02の人物は中央を横断する。\",\"interpretation\":\"左右反転により各章の個性を出しつつ番号の統一で連続したページとして読める可能性がある。\",\"application\":\"章番号の文字組み・基準余白・共通の配色を固定し、見出しと主画像を入れ替えるテンプレートを設ける。\",\"constraints\":\"各章の主役が見出しと干渉しない余白を確保し、モバイルでは順序を別途検証する。\"},{\"id\":\"chapter-transitions\",\"name\":\"斜線面とフィルム状の章間区切り\",\"members\":[{\"evidence_id\":\"e1\",\"region_id\":\"separator-a\"},{\"evidence_id\":\"e1\",\"region_id\":\"video\"},{\"evidence_id\":\"e1\",\"region_id\":\"film\"},{\"evidence_id\":\"e1\",\"region_id\":\"news\"},{\"evidence_id\":\"e1\",\"region_id\":\"separator-b\"}],\"element_ids\":[\"film-divider\"],\"observation\":\"映像資料の下に白い角丸矩形が黒帯上で等間隔に反復し、前後の黒い斜線面・白灰面と接続している。\",\"interpretation\":\"映像という章の意味を区切り装飾に持たせながら、次章へ連続する視覚的なリズムを作っていると解釈できる。\",\"application\":\"章固有のモチーフを共通のセパレータ寸法・帯色の中で変える。\",\"constraints\":\"反復装飾は文字や操作UIの視認性を損なわない範囲に限定する。\"}]},\"elements\":[{\"id\":\"film-divider\",\"name\":\"黒帯に並ぶ白いフィルム状の区切り\",\"scope\":\"layout\",\"genre\":\"layout\",\"regions\":[{\"evidence_id\":\"e1\",\"box\":[0,2210,1180,2275]}],\"features\":[{\"aspect\":\"shape\",\"statement\":\"黒い水平帯に角丸の白い矩形が等間隔に並ぶ。上端は蛍光黄緑の面、下端は白灰の面に接する。\"},{\"aspect\":\"composition\",\"statement\":\"映像資料の下端に沿って横方向に反復し、隣接する章との境界を作る。\"}],\"nuance\":\"映画フィルムを思わせる反復が、映像資料のテーマと区切りの役割を結びつける。\",\"application\":\"画面の機能・テーマに由来する反復形状をセクション境界の装飾に使用する。\",\"constraints\":\"装飾として扱い、実際の操作部品と誤認させない。合成画像では時間変化を推定しない。\"}],\"keywords\":[\"章番号\",\"左右交替\",\"斜線帯\",\"フィルム区切り\",\"縦長ページ\",\"Full Page\"],\"limitations\":[\"2026-12-03に取得済みの正常な7 Detailから復元した静的合成。新規撮影ではない。\",\"右端の章ナビゲーションは複数スクロール時点の合成であり固定UIの細部は旧Detail Runを参照。\",\"各要素の原寸・質感は既存Detail分析を保持し、このRunは全体Layoutを補完する。\"]}")
m["source_commit"]=reg_commit
full_registered=next(a for a in after["assets"] if a["role"]=="desktop-full")
assert full_registered["path"]=="assets/desktop-full.png"
m["evidence"][0]["sha256"]=full_registered["sha256"]
ap=save("analysis-manifest.json",m)
plan=cli("analyze","append","--manifest",str(ap))
applied=cli("analyze","append","--manifest",str(ap),"--apply")
again=cli("analyze","append","--manifest",str(ap),"--apply")
assert again["status"]=="UNCHANGED",again
new_analysis,_=read_md(index)
assert new_analysis["runs"][:-1]==old_analysis["runs"]
assert read_md(doc)[0]==after
assert all(sha(root/p)==d for p,d in old_files.items())
assert len(new_analysis["runs"])==len(old_analysis["runs"])+1
cli("designmemory","validate")
cli("analyze","validate")
save("analysis-result.json",{"plan":plan,"apply":applied,"repeat":again})
for a in applied["derived"]:
    shutil.copyfile(page/a["path"],tmp/Path(a["path"]).name)
shutil.copyfile(page/full_registered["path"],tmp/"desktop-full.png")
shutil.copyfile(page/"zenless-zone-zero_home_layout.md",tmp/"layout.md")
run("git","add","library/")
analysis_paths=check_diff(["library/references/web/pc/zenless-zone-zero/home/","library/references/web/pc/zenless-zone-zero/zenless-zone-zero_index.md"])
analysis_commit=commit("Append full-page Macro layout Run preserving previous Detail analysis")
run("git","push","origin","HEAD:refs/heads/data/zenless-home-macro-analysis")
save("summary.json",{"registration_commit":reg_commit,"analysis_commit":analysis_commit,"registration_paths":reg_paths,"analysis_paths":analysis_paths,"full_asset":full_registered,"new_run":new_analysis["runs"][-1]["run_id"],"old_original_and_derived_files_preserved":len(old_files)})
