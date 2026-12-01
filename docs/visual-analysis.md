# デザイン分析Skill — Element First

## 責務

Visual Firstを維持し、実画像のデザイン要素単位で分析する。分類・観点は要素の属性であり、資料の主構造にはしない。対象は登録済みWeb PNG。Motion・操作・ソース・Knowledge・本人嗜好の推定は対象外。

分析資料は全体マップ、全体的な特徴、番号・要素名・実Crop・観測・ニュアンス・応用・制約、任意のDesktop/Mobile比較、未観測事項、閉じたMetadataの順。長文の横断表を避ける。画面上のUIと掲載されたゲームUI・画像素材を分離する。

## 保存

```text
library/references/web/<source>/<page>/
├── <source>_<page>.md
├── <source>_<page>_analysis.md
└── assets/
    ├── desktop.png
    ├── mobile.png
    ├── analysis-r01-e1-map.png
    └── analysis-r01-01-card-frame-e1.png
```

案3・小文字・1ページ1分析資料を維持。元画像と登録Metadata・本人評価は不変。派生PNGは分析Runに帰属し、登録Assetsとは別に管理。CLIが元画像のピクセルから生成し、source_path/source_sha256、box（Cropのみ）、evidence_id、element_id（Cropのみ）、path/sha256を記録。番号は各Run内の要素順。ファイル名はRun番号で過去画像との衝突を防ぐ。画像生成AIは使用しない。

Metadataのkindはanalysis、resource_idは既存UUID、runsは時系列の分析記録。新規Runはanalysis_version:2、recipe_version:1、element_manifest、derivedに再現可能な情報を持つ。過去Runは削除しない。旧形式は読み取り互換のみ、最新の要素別分析を先頭に表示し、旧形式・過去の要素別分析は別の閉じたdetailsに保持。Run UUIDは新形式の見出しに出さない。

## 検証

登録Validatorは元画像と派生画像の所有・SHA-256・未登録ファイルを確認。分析ValidatorはManifest、要素座標、派生レシピ、実画像とのピクセル一致、Markdown本文との対応を検証する。CLIは記述の意味・目視精度を保証しない。Agentは全マップ・Crop・元画像を開き、説明と番号・位置が対応することを確認する。

[Skill](../.agents/skills/designmemory-analyze/SKILL.md) / [分析テンプレート](../templates/analysis-template.md) / [CLI](../tools/readme.md)

## 初期検証

bluearchive/home、gakuen-idolmaster/home、gakuen-idolmaster/systemの既存画像で再分析し、旧Run・登録Metadata・元画像を維持する。未観測事項を明示する。同一Manifestの再適用、範囲外座標、派生ファイル改変、URL_ONLYを検証する。
