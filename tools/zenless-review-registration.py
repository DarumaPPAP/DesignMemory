import hashlib,json,os,subprocess,sys
from pathlib import Path
from PIL import Image
ROOT=Path.cwd()
CAP=Path(os.environ["CAPTURE_DIR"])
reviewed=json.loads("{\"mobile-character-102183\":[\"6875e1a8c2440af2217c76c3e94666e1200e68e5e1fb158c3dbfaf1382532575\",[\"ピンク髪のニコ全身・名前・プロフィール・斜めの選択サムネイルが表示\",\"選択サムネイル列とSNS・言語・フッターが表示\",\"黒地の言語切替とロゴ・権利表記が表示\",\"ニコの全身からプロフィール・サムネイル・フッターまで表示\"]],\"mobile-character-163293\":[\"160c7ae5264e9d5f605f45ab64f17b09afe2843411a3752f52665ac46d940cfc\",[\"赤黒のスターライト・ビリー全身・名前・プロフィールが表示\",\"斜めの選択サムネイル列とSNS・言語・フッターが表示\",\"黒地の言語切替とロゴ・権利表記が表示\",\"ビリー全身・プロフィール・選択列からフッターまで表示\"]],\"mobile-main\":[\"412beb0b2c68955067d7e0c77671886491a7424b3db92253fd0bf7b13c75eccf\",[\"車両キービジュアル・キャラクター02・固定ダウンロード導線が表示\",\"映像03・ニュース04・設定05とメニューが表示\",\"ゲーム特徴06・SNS・言語切替・ロゴが表示\",\"SNS・言語・縦並びのリンク・ロゴと権利表記が表示\",\"キービジュアルから02〜06、SNS・フッターまで表示。映像付近に本来の固定UIが残る\"]],\"mobile-news\":[\"044a57a6c5954a0c8c3379e88c85885df1ae22625a76190f26674181f9c7a39e\",[\"04見出し・カテゴリタブ・ニュースカードが表示\",\"黒い固定ヘッダー・ボンプの記事カードが表示\",\"キャラクター群とVer.3.4のニュースカードが表示\",\"Twitch Drops・バージョン更新カードが表示\",\"更新詳細とNew Eridanカードが表示\",\"紫色のキャラクター記事とさらに表示・SNSが表示\",\"言語切替・ロゴ・権利表記が表示\",\"04見出しから縦一列のカード群・さらに表示・フッターまで表示\"]],\"mobile-video\":[\"c7a0d951f470d36dbac89f3491b21b810e1b6a7f832d78ea4ed9ce7f2c8fb7e6\",[\"03見出し・タブ・2列の映像サムネイルが表示\",\"下部の映像カード・ページ番号・トップに戻る・SNSが表示\",\"言語切替・ロゴ・権利表記が表示\",\"03見出し・2列カード・ページ番号・フッターまで表示\"]],\"mobile-world\":[\"d286df7ef864acfb589e6334312e761ae630a9c543e67ddf833455cef31f98db\",[\"05見出し・中央BANGBOOカードと両側のカード断片が表示\",\"ぼかし背景の下部・SNS・言語切替とロゴが表示\",\"SNS・言語・ロゴ・権利表記が表示\",\"05見出しから中央カード・背景・フッターまで表示\"]],\"pc-character-102183\":[\"d9621e978964ebf34e16329ff01d80403052d2ac70a9c3f4f0636a6067e62fcd\",[\"ニコ全身・右の名前とプロフィール・右側の陣営カード・選択サムネイルが表示\",\"選択サムネイルとSNS・フッターが表示\",\"ニコ全身・プロフィール・選択サムネイル・フッターが表示\"]],\"pc-character-163293\":[\"f9cafdd1a3b62f3ede56caf54e29a31bbdc7c273bce786abb768efb68c938a59\",[\"スターライト・ビリー全身・右の名前とプロフィール・陣営カードと選択サムネイルが表示\",\"キャラクター下部・選択サムネイル・SNS・フッターが表示\",\"ビリー全身・プロフィール・選択サムネイル・フッターが表示\"]],\"pc-main\":[\"ca9a22f96616b70e7c7ff3ffe208a1d2d2a10921762d6e1119b332f606e43191\",[\"車両キービジュアル・ロゴ・ダウンロード導線・右の章ナビが表示\",\"キャラクター02の全身イラストと名前・サムネイル列が表示\",\"映像03・顔の大きなサムネイル・選択列が表示\",\"ニュース04・記事画像・ドットと詳細導線が表示\",\"設定05・街の画像・Drip Fest導線が表示\",\"ゲーム特徴06・青い弧状の光が入った掲載ゲーム画像・SNSが表示\",\"ゲーム特徴下部・SNS・ロゴ・権利表記が表示\",null]],\"pc-news\":[\"e6889126192ad57e3341ca549285527df4e58402b07fe278d5549f9e700ada5c\",[\"04見出し・横並びの注目記事・カテゴリタブ・3列カードが表示\",\"3列の記事カード群とページ番号が表示\",\"カード下部・ページ番号・SNS・フッターが表示\",\"見出し・注目記事・3列一覧・ページ番号からフッターまで表示\"]],\"pc-video\":[\"1d7d763e22be1f6877485830e8fb6fd562c59acfc4b1538176be686d3cc73633\",[\"03見出し・横並びの注目映像・タブ・3列カードが表示\",\"3列の映像一覧・ページ番号が表示\",\"映像一覧末尾とページ番号・SNS・フッターが表示\",\"03見出し・注目映像・3列一覧・ページ番号・フッターまで表示\"]],\"pc-world\":[\"ca6b38ac5966532c2535b6f5acc0860c2010dee52d42b6849dcf5768de68ce59\",[\"05見出し・BANGBOOの大きい中央カード・両側の暗いカード・矢印が表示\",\"カード下部とぼかし背景・SNS・フッターが表示\",\"05見出しから中央カード・左右カード・フッターまで表示\"]]}")
labels={"main":"Home","video":"映像資料","news":"ニュース情報","world":"設定ファイル","character-163293":"スターライト・ビリー","character-102183":"ニコ・デマラ"}
def cli(*args):
    return json.loads(subprocess.check_output([sys.executable,*args],text=True))
before=cli("tools/designmemory.py","validate")
assert before["entries"]==0
assert cli("tools/analyze.py","validate")["status"]=="PASS"
results=[]
for key,(manifest_hash,notes) in sorted(reviewed.items()):
    device,page=key.split("-",1)
    folder=CAP/("zenless-"+key)
    raw=(folder/"manifest.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest()==manifest_hash, key
    m=json.loads(raw)
    assert m["device"]==device and len(m["assets"])==len(notes) and not m["errors"],key
    approved=[]
    for a,note in zip(m["assets"],notes):
        f=folder/a["path"]
        assert a["visual_review"]["state"]=="pending" and a["visual_review"]["cookie"]=="accepted"
        assert hashlib.sha256(f.read_bytes()).hexdigest()==a["visual_review"]["sha256"]
        with Image.open(f) as im:
            im.load()
            assert im.size==(a["viewport"]["width"],a["scroll"]["document_height"] if a["role"].endswith("-full") else a["viewport"]["height"])
        if note is None:
            assert key=="pc-main" and a["role"]=="desktop-full"
            m["errors"].append("desktop-full: 目視でキャラクター本体・章見出しの欠落を確認。Detailの連続範囲を採用。")
            continue
        a["visual_review"].update(state="normal",overlay="absent",note=note+"。Cookie同意後、案内・初回告知・ローディングによる遮蔽なし。")
        approved.append(a)
    m.update(assets=approved,site_title="ゼンレスゾーンゼロ",source_slug="zenless-zone-zero",page_slug="home" if page=="main" else page,page_label=labels[page],categories=["ゲーム公式サイト"])
    reviewed_path=folder/"reviewed.json"
    reviewed_path.write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding="utf-8")
    plan=cli("tools/designmemory.py","register-web","--manifest",str(reviewed_path))
    assert plan["status"]=="CAPTURED" and plan["new_assets"]==len(approved),plan
    result=cli("tools/designmemory.py","register-web","--manifest",str(reviewed_path),"--apply")
    assert result["status"]=="CAPTURED" and result["new_assets"]==len(approved)
    repeat=cli("tools/designmemory.py","register-web","--manifest",str(reviewed_path),"--apply")
    assert repeat["resource_id"]==result["resource_id"] and repeat["changed"]==[] and repeat["reused_assets"]==len(approved)
    results.append(dict(key=key,resource=result["resource_id"],path=result["path"],assets=len(approved),coverage=result["scroll_coverage"],errors=result["errors"],idempotent=True))
print(json.dumps(results,ensure_ascii=False,indent=2))
assert sum(x["assets"] for x in results)==53
assert cli("tools/designmemory.py","validate")["entries"]==14
print(cli("tools/analyze.py","validate"))
