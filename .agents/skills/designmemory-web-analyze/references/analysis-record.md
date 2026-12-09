# 全体・要素別分析の保存・検証

## Manifest v3

以下は形式例であり、登録サイトの実測値ではない。実画像の座標、実Hash、固定HEADを記録する。

```json
{
  "analysis_version": 3,
  "resource_id": "<登録済みUUID>",
  "source_commit": "<固定HEAD>",
  "analyst": "実際の実行主体",
  "model": null,
  "evidence": [
    {"id": "e1", "path": "assets/desktop.png", "sha256": "<実SHA-256>"}
  ],
  "overview": "特徴的な要素とそれらの組合せによる視覚的な統一感",
  "layout": {
    "views": [{
      "evidence_id": "e1",
      "regions": [
        {"id":"heading","name":"章見出し","kind":"heading","box":[100,100,800,220]},
        {"id":"cards","name":"カード列","kind":"content","box":[100,400,1300,900]}
      ],
      "observations": [{"aspect":"structure","statement":"見出しからカード列へ続く","regions":["heading","cards"]}],
      "interpretation":"観測に基づく視覚的な階層・想定視線",
      "application":"別画面で再利用できる構成",
      "constraints":"幅と情報量による制約",
      "limitations":["保存範囲外は未観測"]
    }],
    "groups": [{
      "id":"intro-and-cards","name":"導入とカード群",
      "members":[{"evidence_id":"e1","region_id":"heading"},{"evidence_id":"e1","region_id":"cards"}],
      "element_ids":["card-frame"],
      "observation":"観測した領域間の関係","interpretation":"関係の効果の仮説",
      "application":"別の画面への応用","constraints":"適用条件"
    }]
  },
  "elements": [
    {
      "id": "card-frame",
      "name": "装飾付きカードフレーム",
      "scope": "web-ui",
      "genre": "ui",
      "regions": [{"evidence_id": "e1", "box": [100, 400, 400, 600]}],
      "features": [
        {"aspect": "shape", "statement": "確認した外形"},
        {"aspect": "surface", "statement": "確認した線と面の関係"}
      ],
      "nuance": "観測から考えられる印象",
      "application": "別のUIに応用する具体的な構成",
      "constraints": "技法の適用上の制約"
    }
  ],
  "keywords": ["実際に観測した検索語"],
  "limitations": ["静止画像のみ。操作・時間変化・内部実装は未観測。"]
}
```

scope: web-ui / embedded-game-ui / illustration / background / layout / overlay。
genre: layout / ui / effect / visual-design。新規v3では主ジャンルを指定する（旧Manifestの互換性のため省略時はscopeによる既定値）。
aspect: layout / ui / shape / color / texture / surface / typography / decoration / depth / lighting / imagery / composition / identity。
elementsは1〜24、evidenceは1〜8。要素名と小文字slugは一意にする。各要素のregionsは画像ごとに1件。featuresは観測事実のみ。nuance/application/constraintsは必須。要素固有のlimitationsは任意。新規Runは対象端末のみ。responsiveによる別端末比較は行わない。

layout.viewsはevidenceごとに1件必須。regionsは1〜24件、idは一意な小文字slug、kindは background / heading / navigation / content / action / overlay / decoration / space。座標は元PNGの半開区間、配列順は背面から前面。observationsは structure / grid / spacing / proportion / layers / hierarchy / balance / rhythm のうち見える観点を記載し、region idを参照する。structure必須、全regionに観測参照が必要。interpretation/application/constraints/limitationsを記載する。groupsは同一画像内の2つ以上の異なる領域を参照し、関連するMicro要素IDを任意で含める（配列は必須、空可）。詳細は[全体Layout観測](layout-observation.md)。

```sh
python tools/designmemory.py validate
python tools/analyze.py validate
python tools/analyze.py append --material-scope .cache/web-workflow/scope.json --manifest .cache/analysis/run-001.json
python tools/analyze.py append --material-scope .cache/web-workflow/scope.json --manifest .cache/analysis/run-001.json --apply
python tools/analyze.py append --material-scope .cache/web-workflow/scope.json --manifest .cache/analysis/run-001.json --apply
python tools/analyze.py validate
python tools/designmemory.py validate
python -m unittest discover -s tools/tests -v
```

CLIは元画像からLayout Map・Wireframe・要素マップとCropを生成する。Layoutの座標と描画レシピを記録する。分析Runのderivedに由来、座標、SHA-256を保存する。登録MetadataのAssets表には追加しない。旧形式（v1/v2）のRunは履歴として保持し、新規分析にはv3を使用する。同一の旧v2 Manifestの再適用のみUNCHANGED。CLIは分析Indexへ全Run Metadata・Element Mapリンク・制約を集約し、4ジャンルのうち実分析がある資料へ本文を最新順で生成する。旧v1本文はIndexの閉じたdetailsに格納する。

## 品質Gate

実画像と全派生画像を開く。Layout Map / Wireframeの領域・番号・凡例と元画像を照合し、未観測箇所の補完がないこと、Mesoの関係性、対象端末のLayout、Microの詳細がそろっていることを確認する。マップ番号と見出し、Cropと観測、要素名と応用技法を照合する。分析の視覚的品質はValidatorだけでは判定できない。一般論だけでなく、該当画像に固有の形状・表面処理・質感・装飾等を再現可能な言葉で説明する。確認できないものは記述しない。Mapの番号やCropの範囲がずれていたら提出しない。

同一ManifestはUNCHANGED。旧Runと元画像・登録Metadata・本人評価を維持する。実画像・分析資料へのリンク・派生画像のSHA-256と座標・両Validator・Git差分を確認する。初回または旧形式移行時の分析リンク以外の登録資料変更は禁止。タイトルIndexのページ別分析欄はCLIが更新する。Mergeしない。

Full Page First: v3契約のまま最新Full Pageを全体Macro Runのevidenceに含め、元PNG全高でlayout.views/regionsを指定する。1Run最大8画像、対象端末の素材だけを使用し、全evidenceに実際に観測した要素とlayout.viewsを対応させる。詳細Runは全体Macroの代替ではない。全体Macro Runと詳細Runの範囲を報告し、既存レシピと履歴は維持する。

新規v3 Runの描画recipe 4は等比縮小したMap・Wireframe上に番号を描く。Cropは元解像度、PNGは可逆圧縮。本文は主根拠の図を展開し、Detail図はリンクで参照できる。完全に同一のMacro/Meso記述は重複表示しない。旧Runの画像・座標・recipeは不変。取得世代はタイトルIndexから確認する。
