import copy, hashlib, json, os, subprocess, sys, shutil, io
from pathlib import Path
from PIL import Image, ImageChops
from designmemory import read_md
from dynamic_analysis import inspect, sample_frames
root=Path.cwd()
src=Path(os.environ["RUNNER_TEMP"])/"capture-source"/"trial-1"
out=Path(os.environ["RUNNER_TEMP"])/"dynamic-skill-analysis";out.mkdir()
clip=src/"recording.mp4"
page=root/"library/references/web/pc/zenless-zone-zero/home"
doc=page/"zenless-zone-zero_home.md";idx=page/"zenless-zone-zero_home_analysis_index.md"
m=json.loads("{\"analysis_version\":4,\"resource_id\":\"642d65f7-5d84-4dde-8eea-b9ef7a73c6c8\",\"source_commit\":\"fa223a25ed2f3a7864241218e8e73aca2ab0a54abf8470c72f6b995e769bdd61\",\"analyst\":\"ChatGPT\",\"model\":\"GPT-6.2\",\"capture\":{\"sha256\":\"83ba4d1efb270d78f00e7e6da4777b7b82bf43234dd7f9d09f5bc1ba08dbb957\",\"url\":\"https://zenless.hoyoverse.com/ja-jp/main\",\"end_url\":\"https://zenless.hoyoverse.com/ja-jp/main\",\"captured_at\":\"2026-12-04T01:22:34.303891+00:00\",\"device\":\"desktop\",\"method\":\"Chromium 159.0.8154.6 / Xvfb / FFmpeg x11grab libx264 ultrafast zerolatency 30fps、1440×900、実Viewport、無音、7秒。CDP mouse gesture 4320px/s・720px往復。\",\"review\":{\"state\":\"normal\",\"cookie\":\"accepted\",\"overlay\":\"absent\",\"note\":\"通常画面Gateのログ、初期画面との照合（full MAE 1.366/255）、12枚の01→02観測フレームを確認。Cookie案内、初回告知、ブラウザ枠なし。連続再生確認ではない。検証のみ。\"},\"playback_reviewed\":false,\"audio_reviewed\":false},\"samples\":[16,22,26,28,31,34,37,41,46,52,58,70],\"actions\":[],\"elements\":[{\"id\":\"chapter-layout\",\"name\":\"01の車両から02の斜め構図への移動\",\"genre\":\"layout\",\"trigger\":null,\"states\":[{\"frame\":16,\"observation\":\"車両と複数人物のKV、上部黒いナビ、右端章ナビ。右下に黒い斜めフィルム。\"},{\"frame\":22,\"observation\":\"車両の構図が維持されている。\"},{\"frame\":26,\"observation\":\"車両が上に移動し、下に黒い横長の角丸帯が現れる。\"},{\"frame\":28,\"observation\":\"車の一部が上に残り、画面下部に黄緑面と黒い斜めの分割が現れる。\"},{\"frame\":31,\"observation\":\"黄緑面とサムネイル帯、右下ボタンがより広く見える。\"},{\"frame\":37,\"observation\":\"画面構図は02側に移動している。黄緑面・斜線・選択帯が見える。\"},{\"frame\":70,\"observation\":\"左の見出し面、中央人物、右白面、下部選択帯が揃う。車両の一部は画面上端に残る。\"}],\"audio_observation\":null,\"interpretation\":\"前章の斜線と次章の斜線を連続させる構成と解釈。\",\"application\":\"章間の斜めモチーフを共通化し、次章の基礎面と前章の残存部分の重なりを画面移動で見せる。\",\"constraints\":\"実位置の中間観測は少なく、連続軌跡、内部スクロール実装、完全な章位置一致は未検証。\"},{\"id\":\"chapter-nav-logo\",\"name\":\"右端章番号とヘッダーロゴの変化\",\"genre\":\"ui\",\"trigger\":null,\"states\":[{\"frame\":16,\"observation\":\"大きい白いZ形ロゴが黒いヘッダー下へ張り出す。右端の01は黄緑。\"},{\"frame\":28,\"observation\":\"01の大ロゴが残り、右端の章番号表示が02へ変化する途中。\"},{\"frame\":37,\"observation\":\"右端の02が黄緑で目立つ。大ロゴはなお張り出している。\"},{\"frame\":46,\"observation\":\"左上の大ロゴは薄くなり小さな表示に移る段階。右端は02を示す。\"},{\"frame\":52,\"observation\":\"小さいロゴがヘッダー内に収まり、右端02、下端03が見える。\"},{\"frame\":70,\"observation\":\"ヘッダーはコンパクト、02のナビと選択帯が見える。\"}],\"audio_observation\":null,\"interpretation\":\"現在章を色と位置で示し、冒頭の大きいロゴと常設ヘッダーの役割を分離していると解釈。\",\"application\":\"章状態に対応する選択表示と、Hero用ブランド表現からコンパクトな常設UIへの切替を別状態で設計する。\",\"constraints\":\"クリック、正確なScale・Opacity・Easing、実際のイベント閾値・因果関係は未確認。\"},{\"id\":\"character-reveal\",\"name\":\"黄緑面・白面・キャラクター・名前の段階表示\",\"genre\":\"effect\",\"trigger\":null,\"states\":[{\"frame\":28,\"observation\":\"黄緑面に黒い斜線、左端に見出しの一部。白面・人物・名前は確認できない。\"},{\"frame\":31,\"observation\":\"黄緑面と下部選択帯・もっと見るボタンが見える。\"},{\"frame\":34,\"observation\":\"黄緑面主体で見出しは左端で切れた状態。人物なし。\"},{\"frame\":37,\"observation\":\"黄緑面主体で白面と人物は確認できない。\"},{\"frame\":41,\"observation\":\"右側から白い斜めの面が現れ、左見出しと02の一部が見える。人物なし。\"},{\"frame\":46,\"observation\":\"白面が広がり、人物の左側部分が画面右端から見える。\"},{\"frame\":52,\"observation\":\"人物が中央寄りに大きく表示され、黒い斜め帯と白面に重なる。\"},{\"frame\":58,\"observation\":\"人物は中央付近にあり、右側に名前の一部が現れる。\"},{\"frame\":70,\"observation\":\"左に02、中央人物、右に名称、下にサムネイル帯とボタンが揃う。\"}],\"audio_observation\":null,\"interpretation\":\"基礎面→文字と白面→人物→名前の段階表示によって主役を順に認識させると解釈。\",\"application\":\"独立した表示グループを分け、斜面・人物・名前を別々の状態として段階的に進行させる。実際の開始終了はフレーム観測幅で扱う。\",\"constraints\":\"連続視聴未実施。内部のMask・CSS/JS・Duration/Easing、音声、意図された停滞は断定できない。\"}],\"limitations\":[\"録画先頭PTS基準、選択12フレームのみ。01→02の720px移動を対象とし、復帰・他章・音声は分析範囲外。\",\"操作ログは動画PTSと未同期のためactions=[]、trigger=null。\",\"録画時間間隔は安定する一方、実rAF最大200msで描画の途切れが残り得る。手動基準との構図・速度・独立AI精度は未合格。\",\"研究用の隔離作業のみ。実サイト3試行の第1試行を使用し、正式libraryには保存しない。\"]}")
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(*args):
    p=subprocess.run(args,cwd=root,text=True,stdout=subprocess.PIPE,check=True)
    print(p.stdout,flush=True);return p.stdout
def cli(name,*args):return json.loads(run(sys.executable,"tools/"+name+".py",*args))
def save(name,data):
    p=out/name;p.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8");return p
capture=json.loads((src/"capture.json").read_text())
assert sha(clip)==capture["sha256"]==m["capture"]["sha256"]
assert capture["cookie_operation"]=="accepted" and not capture["errors"] and capture["validator"]=="PASS"
assert capture["capture_started"]==m["capture"]["captured_at"]
assert capture["end_url"]==m["capture"]["end_url"]
assert capture["initial_geometry"]["y"]==0 and capture["actions"][0]["settled"]["y"]==720
info=inspect(clip)
assert {k:v for k,v in info.items() if k!="times_ms"}==capture["media"]
before,_=read_md(doc);old,_=read_md(idx)
old_files={p.relative_to(root).as_posix():sha(p) for p in (page/"assets").iterdir()}
cli("designmemory","validate");cli("analyze","validate")
mp=save("analysis-manifest.json",m)
plan=cli("analyze","append","--manifest",str(mp),"--clip",str(clip));assert plan["status"]=="PLAN" and read_md(idx)[0]==old
apply=cli("analyze","append","--manifest",str(mp),"--clip",str(clip),"--apply");assert apply["status"]=="APPENDED"
again=cli("analyze","append","--manifest",str(mp),"--clip",str(clip),"--apply");assert again["status"]=="UNCHANGED"
new,_=read_md(idx);assert new["runs"][:-1]==old["runs"] and len(new["runs"])==len(old["runs"])+1
assert read_md(doc)[0]==before and all(sha(root/p)==d for p,d in old_files.items())
record=new["runs"][-1];assert record["analysis_version"]==4 and record["recipe_version"]==1
assert (page/record["media"]["path"]).read_bytes()==clip.read_bytes()
assert [d["ms"] for d in record["derived"]]==[info["times_ms"][n] for n in m["samples"]]
decoded=sample_frames(clip,m["samples"],info)
for d in record["derived"]:
    n=d["frame"];fp=page/d["path"]
    with Image.open(io.BytesIO(decoded[n])) as a,Image.open(fp) as b:
        assert ImageChops.difference(a.convert("RGB"),b.convert("RGB")).getbbox() is None
negative=[]
for label,mutate in (("pending",lambda v:v["capture"]["review"].update(state="pending")),("unknown-cookie",lambda v:v["capture"]["review"].update(cookie="unknown")),("unknown-overlay",lambda v:v["capture"]["review"].update(overlay="unknown")),("audio-without-stream",lambda v:v["capture"].update(audio_reviewed=True))):
    bad=copy.deepcopy(m);mutate(bad);bp=save("negative-"+label+".json",bad)
    p=subprocess.run([sys.executable,"tools/analyze.py","append","--manifest",str(bp),"--clip",str(clip)],cwd=root,text=True,capture_output=True)
    assert p.returncode!=0,(label,p.stdout)
    negative.append({"case":label,"returncode":p.returncode,"stderr":p.stderr[-1000:]})
assert read_md(idx)[0]==new
cli("designmemory","validate");cli("analyze","validate")
# Scratch workspace only: export evidence, never git add/commit/push.
for d in record["derived"]:shutil.copyfile(page/d["path"],out/Path(d["path"]).name)
for suffix in ("_analysis_index.md","_layout.md","_ui.md","_effect.md"): 
    p=page/("zenless-zone-zero_home"+suffix)
    shutil.copyfile(p,out/p.name)
save("result.json",{"plan":plan,"apply":apply,"repeat":again,"negative":negative,"old_files_preserved":len(old_files),"record":record,"rgb_redecode":"PASS","normal_cookie_accepted":"PASS","ffmpeg":run("ffmpeg","-version").splitlines()[0],"new_asset_bytes":sum((page/d["path"]).stat().st_size for d in record["derived"])+clip.stat().st_size})
