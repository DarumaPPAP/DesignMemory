"""One-off reviewed dynamic append; source recording unchanged."""
import copy
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

root=Path(os.environ["REPLAY_ROOT"])
scratch=Path(os.environ["RUNNER_TEMP"])
src=scratch/"motion-source"
out=scratch/"motion-analysis-review"
out.mkdir()
clip=src/"recording.webm"
sys.path.insert(0,str(root/"tools"))
from designmemory import read_md
from dynamic_analysis import inspect, sample_frames
from read_analysis import select
from PIL import Image, ImageChops
import io
page=root/"library/references/web/pc/zenless-zone-zero/home"
doc=page/"zenless-zone-zero_home.md"
idx=page/"zenless-zone-zero_home_analysis_index.md"
def run(*args):
    p=subprocess.run(args,cwd=root,text=True,stdout=subprocess.PIPE,check=True)
    print(p.stdout,flush=True)
    return p.stdout
def cli(name,*args):
    return json.loads(run(sys.executable,"tools/"+name+".py",*args))
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def save(name,value):
    path=out/name
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding="utf-8")
    return path

m=json.loads("{\"analysis_version\":4,\"resource_id\":\"642d65f7-5d84-4dde-8eea-b9ef7a73c6c8\",\"source_commit\":\"5b4900f81b57ec4c716699e236a5abdebcc732fd7b2b2d6b6688703e57d817d4\",\"analyst\":\"ChatGPT\",\"model\":\"GPT-6.2\",\"capture\":{\"sha256\":\"d3b016272b87d32b121eb9cb0b038e68ce6c66c7a9d5916c707287584b4cfaeb\",\"url\":\"https://zenless.hoyoverse.com/ja-jp/main\",\"end_url\":\"https://zenless.hoyoverse.com/ja-jp/main\",\"captured_at\":\"2026-12-03T12:58:12.254612+00:00\",\"device\":\"desktop\",\"method\":\"Chromium 159.0.8154.6 / Xvfb / FFmpeg x11grab。実Viewportの原点(0,87)、1440×900、25 fps、10秒、音声なし。元録画無加工。\",\"review\":{\"state\":\"normal\",\"cookie\":\"accepted\",\"overlay\":\"absent\",\"note\":\"初回録画のブラウザUI混入は除外し再録画。16サンプルを確認し、対象ページのヘッダー、車両KV、キャラクター紹介、章ナビ、戻り状態を照合。Cookie同意後の遮蔽・ブラウザタブ・アドレスバーなし。録画冒頭と実Viewportの縮小RGB平均絶対差1.313/255。全フレーム連続視聴は未実施。\"},\"playback_reviewed\":false,\"audio_reviewed\":false},\"samples\":[0,40,45,51,60,75,140],\"actions\":[],\"elements\":[{\"id\":\"character-reveal\",\"name\":\"キャラクター紹介の段階的な画面展開\",\"genre\":\"effect\",\"trigger\":null,\"states\":[{\"frame\":40,\"observation\":\"蛍光黄緑の大面が画面下部にあり、黒い斜線で左右を分割。見出しは左端で一部しか見えず、人物・白い表示面・右側の名前は未表示。下部の選択帯ともっと見るボタンは見えている。\"},{\"frame\":45,\"observation\":\"左の日本語見出し・英字・02がより広く表示され、右側に白い斜めの面が現れている。人物はまだ見えない。\"},{\"frame\":51,\"observation\":\"白い面が中央側まで広がり、人物が右側に現れている。左側の02は読める状態。\"},{\"frame\":60,\"observation\":\"人物が中央寄りに大きく表示され、右側に名前文字の一部が現れている。黒い背景文字も見える。\"},{\"frame\":75,\"observation\":\"中央の人物、左の02・見出し、右の名前、下のサムネイル帯が揃う。人物は背景・見出し面の境界をまたいで重なる。\"}],\"audio_observation\":null,\"interpretation\":\"背景面・章見出し・人物・名前を同時に完成させず、視認可能な段階を分けることで主役の登場を強調する演出と解釈できる。\",\"application\":\"章の基礎面、主役のグラフィック、名称などの補足情報を別の表示グループに分け、重要な要素が読める順番で状態遷移させる。斜め面の角度を見出しや背景の形状と共通化する。\",\"constraints\":\"開始・終了は選択フレーム間でしか特定できない。右からの出現位置は観測できるが、連続軌跡、Mask方式、正確なDuration/Easing、CSS/JS実装、操作可能時刻は未観測。\"},{\"id\":\"chapter-indicator\",\"name\":\"右端の章番号ナビの状態変化\",\"genre\":\"ui\",\"trigger\":null,\"states\":[{\"frame\":0,\"observation\":\"右端の黒い縦長ナビで01の数字が蛍光黄緑、次の番号が下側に見える。\"},{\"frame\":40,\"observation\":\"下方向に画面構成が変わった状態。01が白で表示され、下側に02の蛍光黄緑表示が見える。\"},{\"frame\":45,\"observation\":\"右端の同じ黒いナビ枠内で01と02の位置関係が変化している。02は蛍光黄緑。\"},{\"frame\":75,\"observation\":\"02が枠の中央寄りで蛍光黄緑、03が下端で白。キャラクター紹介の表示状態と対応する。\"},{\"frame\":140,\"observation\":\"車両の冒頭画面に戻り、01が蛍光黄緑の表示へ戻っている。\"}],\"audio_observation\":null,\"interpretation\":\"長いページで現在の章を強調する表示と考えられる。画面遷移と同じ色・章番号を使うことで現在位置と本文を対応づける。\",\"application\":\"章の識別子と選択状態を別レイヤーで表示し、現在の章を色と位置の両方で示す。逆方向に戻った場合も状態を復元できるようにする。\",\"constraints\":\"右端UIへのクリックやキーボード操作は実施していない。スクロールとの対応は観測された状態の相関で、内部の閾値・イベント・因果関係・アクセシビリティは未検証。\"},{\"id\":\"header-logo-state\",\"name\":\"ヘッダーロゴの大・小表示の切替\",\"genre\":\"ui\",\"trigger\":null,\"states\":[{\"frame\":0,\"observation\":\"左上の大きな白いZ形ロゴが黒いヘッダー下へ張り出している。\"},{\"frame\":40,\"observation\":\"スクロール後も大きなロゴの張り出しが残っている。\"},{\"frame\":45,\"observation\":\"大きなロゴは縮小した見え方となり、周辺に暗い重なりが見える。\"},{\"frame\":75,\"observation\":\"ヘッダー内に小さいZ形ロゴと横長の文字ロゴが収まり、本文への張り出しはない。\"},{\"frame\":140,\"observation\":\"冒頭の大きなロゴ表示に戻っている。\"}],\"audio_observation\":null,\"interpretation\":\"冒頭のブランド演出とスクロール中の省スペースなナビゲーション表現を区別していると考えられる。\",\"application\":\"Hero用の大きいロゴと常設ナビ用の小さいロゴを状態別に設計し、コンテンツを読む段階ではヘッダー内に収める。戻り状態も確認する。\",\"constraints\":\"フレーム単位の外観差のみ。Scale・Opacityの正確な値、ロゴの入れ替え方式、クリック領域、遷移時間は未測定。\"}],\"limitations\":[\"動画先頭PTSを0 msとする25 fpsの選択フレーム観測。連続再生を直接視聴していないためplayback_reviewed=false。連続軌跡、Easing、実装Durationは断定しない。\",\"実操作ログは録画プロセス起動からのwall clockで下スクロール1506 ms（scrollY 0→720）、上スクロール4579 ms（720→0）。動画PTSと同期していないためactions=[]、trigger=null。正確な操作時刻は未観測。\",\"録画は無音。SFX/BGMの有無やタイミングを推定しない。\",\"PC Home冒頭〜キャラクター02と復帰のみ。キャラクター切替、クリック、Hover、他章、ページ遷移、Mobile、音声は未検証。\",\"録画証跡: GitHub Actions run 47110637889 / artifact 15722460619（期限付き）。元録画はRunのmediaに保持。FFmpeg/ffprobe 6.1.1-3ubuntu5。\"]}")
capture=json.loads((src/"capture.json").read_text())
assert sha(clip)==capture["sha256"]==m["capture"]["sha256"]
assert capture["cookie_operation"]=="accepted" and capture["errors"]==[]
assert capture["capture_rect"]["width"]==1440 and capture["capture_rect"]["height"]==900
assert capture["recorded_full_mae"]<20 and capture["recorded_header_mae"]<15
assert capture["end_url"]==m["capture"]["end_url"]
assert capture["capture_started"]==m["capture"]["captured_at"]
assert [a["delta_y"] for a in capture["actions"]]==[720,-720]
info=inspect(clip)
assert {k:v for k,v in info.items() if k!="times_ms"}==capture["media"]
# Verify the exact selected decoded frames against the agent-reviewed artifact.
decoded=sample_frames(clip,m["samples"],info)
for n,data in decoded.items():
    with Image.open(io.BytesIO(data)) as actual, Image.open(src/f"review-{n:04d}.png") as expected:
        assert ImageChops.difference(actual.convert("RGB"),expected.convert("RGB")).getbbox() is None
before,_=read_md(doc)
old,_=read_md(idx)
assert len(old["runs"])==2
old_files={p.relative_to(root).as_posix():sha(p) for p in (page/"assets").iterdir()}
cli("designmemory","validate")
cli("analyze","validate")
mp=save("analysis-manifest.json",m)
plan=cli("analyze","append","--manifest",str(mp),"--clip",str(clip))
assert plan["status"]=="PLAN"
assert read_md(idx)[0]==old
applied=cli("analyze","append","--manifest",str(mp),"--clip",str(clip),"--apply")
assert applied["status"]=="APPENDED"
again=cli("analyze","append","--manifest",str(mp),"--clip",str(clip),"--apply")
assert again["status"]=="UNCHANGED"
new,_=read_md(idx)
assert new["runs"][:-1]==old["runs"] and len(new["runs"])==3
assert read_md(doc)[0]==before
assert all(sha(root/p)==d for p,d in old_files.items())
record=new["runs"][-1]
assert record["analysis_version"]==4 and record["recipe_version"]==1
assert sha(page/record["media"]["path"])==sha(clip)
assert (page/record["media"]["path"]).read_bytes()==clip.read_bytes()
assert [d["ms"] for d in record["derived"]]==[info["times_ms"][n] for n in m["samples"]]
# Negative dry-run: invalid audio claims and non-normal recording reviews.
negative=[]
for label,mutate in (
    ("unreviewed",lambda v:v["capture"]["review"].update(state="pending")),
    ("unknown-cookie",lambda v:v["capture"]["review"].update(cookie="unknown")),
    ("audio-without-stream",lambda v:v["capture"].update(audio_reviewed=True)),
    ("out-of-range-frame",lambda v:v["samples"].append(999999)),
):
    bad=copy.deepcopy(m)
    mutate(bad)
    bp=save("negative-"+label+".json",bad)
    p=subprocess.run([sys.executable,"tools/analyze.py","append","--manifest",str(bp),"--clip",str(clip)],
                     cwd=root,text=True,capture_output=True)
    assert p.returncode!=0,(label,p.stdout)
    negative.append({"case":label,"returncode":p.returncode,"stderr":p.stderr[-1000:]})
assert read_md(idx)[0]==new
# Reuse same video on a different valid manifest in a throwaway copy, without
# adding a duplicate Run to the formal data branch.
from tempfile import TemporaryDirectory
from analyze import append, validate_all
from dynamic_analysis import verify
with TemporaryDirectory() as temp:
    temp_root=Path(temp)
    shutil.copytree(root/"library",temp_root/"library")
    other=copy.deepcopy(m)
    other["analyst"]="verification only - video reuse"
    op=save("reuse-test-manifest.json",other)
    reuse=append(temp_root,op,True,clip)
    tpage=temp_root/page.relative_to(root)
    truns=read_md(tpage/idx.name)[0]["runs"]
    assert truns[-1]["media"]==truns[-2]["media"]
    assert len(list((tpage/"assets").glob("*.webm")))==1
    validate_all(temp_root)
    # Rehash a modified frame to confirm decoder-based validation catches it.
    tampered=copy.deepcopy(truns[-1])
    fp=tpage/tampered["derived"][0]["path"]
    Image.new("RGB",(1440,900),"red").save(fp)
    tampered["derived"][0]["sha256"]=sha(fp)
    try:
        verify(tpage,before,tampered,len(truns),decode=True)
    except ValueError as exc:
        assert "pixels differ" in str(exc),str(exc)
    else:
        raise AssertionError("tampered frame accepted")
cli("designmemory","validate")
cli("analyze","validate")
# Use the official selective reader for real temporal content.
matches=select(root,"zenless-zone-zero","home","effect",device="pc",
               query="キャラクター紹介の段階的な画面展開",run=3,detail=True)
assert any(x.get("state")=="recorded" for x in matches["matches"]),matches
save("analysis-result.json",{"plan":plan,"apply":applied,"repeat":again,"negative":negative,
                            "reuse_video":True,"tampered_frame_rejected":True,
                            "selective_reader":matches,"old_files_preserved":len(old_files),
                            "record":record,"ffmpeg":run("ffmpeg","-version").splitlines()[0],
                            "ffprobe":run("ffprobe","-version").splitlines()[0]})
for d in record["derived"]:
    shutil.copyfile(page/d["path"],out/Path(d["path"]).name)
shutil.copyfile(page/record["media"]["path"],out/"recording.webm")
shutil.copyfile(src/"capture.json",out/"capture.json")
for suffix in ("_analysis_index.md","_ui.md","_effect.md"):
    p=page/("zenless-zone-zero_home"+suffix)
    shutil.copyfile(p,out/p.name)
run("git","add","library/")
names=run("git","diff","--cached","--name-only").splitlines()
assert names and all(n.startswith(page.relative_to(root).as_posix()+"/") or
    n==str(page.parent.relative_to(root)/"zenless-zone-zero_index.md") for n in names),names
run("git","commit","-m","Append reviewed PC Home scroll-state motion analysis")
commit=run("git","rev-parse","HEAD").strip()
run("git","push","origin","HEAD:refs/heads/data/zenless-home-motion-analysis")
save("summary.json",{"commit":commit,"changed":names,"run_id":record["run_id"],
                     "media":record["media"],"new_frames":len(record["derived"]),
                     "new_asset_bytes":sum((page/d["path"]).stat().st_size for d in record["derived"])+clip.stat().st_size})
