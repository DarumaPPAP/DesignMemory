# 要素別分析の保存・検証

## Manifest v2

以下は形式例であり、登録サイトの実測値ではない。実画像の座標、実Hash、固定HEADを記録する。

```json
{
  "analysis_version": 2,
  "resource_id": "<登録済みUUID>",
  "source_commit": "<固定HEAD>",
  "analyst": "実際の実行主体",
  "model": null,
  "evidence": [
    {"id": "e1", "path": "assets/desktop.png", "sha256": "<実SHA-256>"}
  ],
  "overview": "特徴的な要素とそれらの組合せによる視覚的な統一感",
  "elements": [
    {
      "id": "card-frame",
      "name": "装飾付きカードフレーム",
      "scope": "web-ui",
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
aspect: layout / ui / shape / color / texture / surface / typography / decoration / depth / lighting / imagery / composition / identity。
elementsは1〜24、evidenceは1〜8。要素名と小文字slugは一意にする。各要素のregionsは画像ごとに1件。featuresは観測事実のみ。nuance/application/constraintsは必須。要素固有のlimitationsは任意。responsiveはDesktop/Mobileの両方を観測した場合のみ任意の比較文として指定する。

```sh
python tools/designmemory.py validate
python tools/analyze.py validate
python tools/analyze.py append --manifest .cache/analysis/run-001.json
python tools/analyze.py append --manifest .cache/analysis/run-001.json --apply
python tools/analyze.py append --manifest .cache/analysis/run-001.json --apply
python tools/analyze.py validate
python tools/designmemory.py validate
python -m unittest discover -s tools/tests -v
```

CLIは元画像から分析マップとCropを生成する。分析Runのderivedに由来、座標、SHA-256を保存する。登録MetadataのAssets表には追加しない。旧形式のRunは履歴として保持し、新規分析には使用しない。本文は最新の要素別分析を先頭に、旧記録は閉じたdetailsに格納する。

## 品質Gate

実画像と全派生画像を開く。マップ番号と見出し、Cropと観測、要素名と応用技法を照合する。分析の視覚的品質はValidatorだけでは判定できない。一般論だけでなく、該当画像に固有の形状・表面処理・質感・装飾等を再現可能な言葉で説明する。確認できないものは記述しない。Mapの番号やCropの範囲がずれていたら提出しない。

同一ManifestはUNCHANGED。旧Runと元画像・登録Metadata・本人評価を維持する。実画像・分析資料へのリンク・派生画像のSHA-256と座標・両Validator・Git差分を確認する。初回分析リンク以外の登録資料変更は禁止。Mergeしない。
