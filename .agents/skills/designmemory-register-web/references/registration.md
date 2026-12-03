# 登録

## 配置

正式な規約は docs/library-structure.md。Webは library/references/web/<device>/<source>/<page>/<source>_<page>.md と同じページ直下の assets/ のみ。カテゴリはMetadata。画像を別フォルダに分散させない。

サイトは(device, origin)、ページは(device, 正規化した最終URL)で識別する。既存ID・評価・分析・画像を保持する。リダイレクト、query、fragmentを勝手に同一ページと仮定しない。CLIはHTTP(S)のscheme/hostの表記を正規化し、query・fragmentを保持する。

## Manifest

capture_web.py が生成するJSONを使用するか、実際のブラウザ取得結果から同等のJSONを作る。

```json
{
  "device": "pc",
  "requested_url": "https://example.com/",
  "url": "https://example.com/",
  "site_title": "Example",
  "page_title": "Example Home",
  "source_slug": "example",
  "page_slug": "home",
  "page_label": "Home",
  "categories": ["web"],
  "tags": [],
  "assets": [
    {
      "path": "desktop.png",
      "role": "desktop",
      "captured_at": "2026-12-01T00:00:00Z",
      "viewport": {"width": 1440, "height": 900},
      "scroll": {"y": 0, "document_height": 2700},
      "visual_review": {
        "state": "normal",
        "sha256": "<実際のPNGのSHA-256>",
        "url": "https://example.com/",
        "cookie": "absent",
        "overlay": "absent",
        "note": "<実際に確認した主コンテンツ・遮蔽のない状態>"
      }
    }
  ],
  "errors": []
}
```

これは形式例であり実登録データではない。visual_reviewは各画像に必須。stateは実際に通常画面を確認した場合だけnormal。cookieは absent / rejected / necessary-only / closed / accepted（Cookie同意のみ）、overlayは absent / dismissed。noteは具体的な目視内容と実施した操作。CLIが記録したaccepted等は操作事実であり、画像の目視確認でnormalにする前に案内が消失したことを確認する。Cookie値や同意画面HTMLは保存しない。sha256は最終PNGの実バイト列Hash、urlは正規化済み最終URL。pending、blocked、unknown、未記入、Hash/URL不一致はCLIが拒否する。目視できなかった画像はassetsから除外しerrorsへ理由を記載する。登録後はcapture_reviewsに保存する。PNGはmanifest.jsonのディレクトリ直下に置く。roleは desktop / mobile / desktop-scroll-001等 / mobile-scroll-001等 / desktop-full / mobile-full。captured_atは不明ならnull、viewportとscroll（y/document_height）は実測必須。PNGはCSSスケールで寸法一致。先頭/Full Pageはy=0、途中はy>0。例は先頭だけなのでPARTIAL。categories/tagsは確認できた情報だけを任意で設定。favoriteは本人が明示した場合にのみ指定する。

```sh
python tools/designmemory.py register-web --manifest .cache/web-capture/run-001/manifest.json
python tools/designmemory.py register-web --manifest .cache/web-capture/run-001/manifest.json --apply
python tools/designmemory.py validate
```

最初は計画のみ。--applyで実ファイルを作成・更新する。URLのみを保存する場合は、取得不能の理由をManifestのerrorsに記録し、--allow-url-only を明示する。画像なしを正常な画像取得として扱わない。

## 更新・重複

- 同じdevice内でのURL一致は既存Resource IDを再利用する。名前変更や画像の追加によってIDを変更しない。
- 同じリソースの同一バイト列は再保存しない。初回はrole.png、異なる画像はハッシュ付きファイル名で追加し、過去の素材と評価を保持する。
- 別ページの同一バイト列は重複候補として報告するが、出典を失う自動統合は行わない。
- 同一origin内でページ名が衝突しても別URLを上書きしない。
- 原本の取得に失敗した理由を報告する。元の成果物や人間の評価を上書きしない。
- 一つの作業ブランチで排他的に実行する。同時書き込みはサポートしない。

## 資料品質

source_slug/page_slugは意味のある小文字名、page_labelは短い表示名。既存URLの保存先は維持する。original_titleは取得タイトル。カテゴリ・タグは確認した分類のみ。取得失敗の理由をerrorsに記録し、個別資料にも保持する。末尾の閉じたMetadata v2を使用し、空見出しや作業コメントを生成しない。

最新の一式のpathをlatest_capture、実測座標をcapture_geometry、Viewport別連続範囲をscroll_coverageへ保存する。過去画像で欠落を補わない。

Native Full Pageは実スクロール後に先頭に戻り取得する。正常なNativeがない場合はscroll-stitch-v1で合成を試す。合成候補のvisual_review.composition（method、順序付きDetail SHA-256のsources、絶対CSS yのcuts）を保持し、登録CLIで元画素との一致を検証する。最新一式の desktop-full / mobile-full は y=0、viewportは実Viewport寸法、PNG高はdocument_height。短いページは先頭画像が全体を兼ねる。取得不能時はerrorsにViewport・理由を記載し、Detailの連続範囲は従来どおり検証する。

`device` は必須（pc / mobile）。混在Manifestは禁止し、URL_ONLYでも端末を指定する。取得状態は対象端末のみで判定する。
