# デザイン分析Skill — Macro / Meso / Micro

## 責務

Visual Firstを維持し、実画像の全体構成（Macro）、領域同士の関係（Meso）、個別要素（Micro）を分析する。分類・観点は各分析の属性とし、Microでは具体的な要素を主構造にする。対象は登録済みWeb PNG。Motion・操作・ソース・Knowledge・本人嗜好の推定は対象外。

分析資料はMacro（各画像のLayout Map、Wireframe、領域凡例、構造・グリッド・余白・比率・階層・重なり、観測・解釈・応用・制約、Desktop/Mobile比較）、Visual Identity、要素分析マップ、Meso（領域間の関係）、Micro（番号・要素名・実Crop・観測・ニュアンス・応用・制約）、未観測事項、閉じたMetadataの順。長文の横断表を避ける。画面上のUIと掲載されたゲームUI・画像素材を分離する。

## 保存

```text
library/references/web/<source>/<page>/
├── <source>_<page>.md
├── <source>_<page>_analysis.md
└── assets/
    ├── desktop.png
    ├── mobile.png
    ├── analysis-r01-e1-layout-map.png
    ├── analysis-r01-e1-wireframe.png
    ├── analysis-r01-e1-map.png
    └── analysis-r01-01-card-frame-e1.png
```

案3・小文字・1ページ1分析資料を維持。元画像と登録Metadata・本人評価は不変。派生PNGは分析Runに帰属し、登録Assetsとは別に管理。CLIが元画像のピクセルと宣言された領域から生成し、source_path/source_sha256、box（Cropのみ）、evidence_id、element_id（Cropのみ）、path/sha256を記録。番号は各Run内の要素順。ファイル名はRun番号で過去画像との衝突を防ぐ。画像生成AIは使用しない。

Metadataのkindはanalysis、resource_idは既存UUID、runsは時系列の分析記録。新規Runはanalysis_version:3、recipe_version:2、element_manifest（layoutを含む）、derivedに再現可能な情報を持つ。v2/recipe_version:1の過去Runと描画方式は変更しない。Layout MapとWireframeはregion配列、原画像Hashを保持する。両画像の登録があれば両方を新規分析する。過去Runは削除しない。旧形式は読み取り互換のみ、最新の要素別分析を先頭に表示し、旧形式・過去の要素別分析は別の閉じたdetailsに保持。Run UUIDは新形式の見出しに出さない。

## 検証

登録Validatorは元画像と派生画像の所有・SHA-256・未登録ファイルを確認。分析ValidatorはManifest、要素・領域座標、領域参照・グループ参照、派生レシピ、実画像由来の描画結果とのピクセル一致、Markdown本文との対応を検証する。CLIは記述の意味・目視精度を保証しない。Agentは全Layout Map・Wireframe・要素マップ・Crop・元画像を開き、説明と番号・位置が対応することを確認する。視線や内部CSSは測定せずに断定しない。

[Skill](../.agents/skills/designmemory-analyze/SKILL.md) / [分析テンプレート](../templates/analysis-template.md) / [CLI](../tools/readme.md)

## 初期検証

bluearchive/home、gakuen-idolmaster/home、gakuen-idolmaster/systemの既存画像で再分析し、旧Run・登録Metadata・元画像を維持する。未観測事項を明示する。同一Manifestの再適用、範囲外座標、派生ファイル改変、URL_ONLYを検証する。

## タイトル横断の知識整理

ページ別分析は証拠として維持する。再利用可能な技法の統合は [designmemory-distill](../.agents/skills/designmemory-distill/SKILL.md) の責務。タイトル別・ジャンル別の知識資料とページRunを区別する。詳細は[知識統合規約](design-knowledge.md)。

## Full Page First + Detail Capture

最新承認済みFull PageをMacroの主根拠として全体Layout Map / Wireframeを作成する。MesoはFull PageとDetailを照合、Micro・固定UI・質感はDetailとCropを根拠にする。短いページは先頭を兼用。取得不能なら理由と範囲を明記。分析v3・1Run最大8画像・両先頭role必須条件・既存履歴を維持する。全体Macro Runと詳細Runの所在を報告する。
