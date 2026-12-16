# 視覚デザイン分析 — Layout / UI / Effect / Visual Design

[説明書の目次](docs_index.md) / [前の章](web-registration.md) / [次の章](dynamic-analysis.md)

## 資料完了Gate（新規Web分析）

[資料完了Gate](../.agents/skills/designmemory-web-analyze/references/material-gate.md) を先に実行する。確定計画の全必須資料が取得・品質確認済みでない場合は分析開始禁止。新規の `tools/analyze.py append` はdry-run・適用時ともに `--material-scope <scope.json>` が必須で、[全対象のGateと対象素材のHashを再照合する](material-collection.md)。本人承認・目視・連続再生は別途必要。録画は独立したLocal Codex Skillの責務。既存Runの閲覧・検証互換は維持。

## 責務

Visual Firstを維持し、実画像の全体構成（Macro）、領域同士の関係（Meso）、個別要素（Micro）を分析する。Macro/Meso/Microは分析粒度、ジャンルは分析対象、Texture・Motion等は観点として区別する。Microでは具体的な要素を主構造にする。静的Runの対象は登録済みWeb PNG。動的Runは目視・必要時試聴済みの短尺録画を対象とする。ソース実装・本人嗜好の推定は対象外。

| ジャンル | 主な分析対象 | 保存名 |
|---|---|---|
| Layout | Macro/Meso、配置・領域・グリッド・余白・視覚的階層・Responsive | layout |
| UI | コンポーネント、情報・操作・状態・形状・表面処理。MotionやFeedbackもこの責務に含む | ui |
| Effect | VFX・SFX・画面効果・映像Transition・演出の反応 | effect |
| Visual Design | キービジュアル、背景・イラスト・グラフィック・配色・文字・質感・世界観 | visual-design |

静的Runは静止PNGに限定。UIの操作・動き、VFXの時間変化、SFX、Transitionの時系列は別録画Runで観測し、静止画から断定しない。UIとEffectの境界は操作対象と演出の責務で決める。実画像・Cropは共用してよいが同じ説明を別ジャンルへ複製しない。

## 保存

```text
library/references/web/<device>/<source>/<page>/
├── <source>_<page>.md
├── <source>_<page>_analysis_index.md
├── <source>_<page>_layout.md
├── <source>_<page>_ui.md
├── <source>_<page>_effect.md
├── <source>_<page>_visual-design.md
└── assets/
    ├── desktop.png
    ├── analysis-r01-e1-layout-map.png
    ├── analysis-r01-e1-wireframe.png
    ├── analysis-r01-e1-map.png
    └── analysis-r01-01-card-frame-e1.png
```

案3・小文字・1ページ1分析Indexを維持し、内容が存在するジャンル資料のみ生成する。元画像と登録Metadata・本人評価は不変。派生PNGは分析Runに帰属し、登録Assetsとは別に管理。CLIが元画像のピクセルと宣言された領域から生成し、source_path/source_sha256、box（Cropのみ）、evidence_id、element_id（Cropのみ）、path/sha256を記録。番号は各Run内の要素順。ファイル名はRun番号で過去画像との衝突を防ぐ。画像生成AIは使用しない。

Metadataのkindはanalysis、resource_idは既存UUID、runsは時系列の分析記録。新規静的Runはanalysis_version:3、recipe_version:4、element_manifest（layoutを含む）、derivedに再現可能な情報を持つ。v2/recipe_version:1の過去Runと描画方式は変更しない。Layout MapとWireframeはregion配列、原画像Hashを保持する。対象端末の画像だけを分析する。PC/Mobile比較は別々のRunを参照し、単一Runに混在させない。過去Runは削除しない。旧v1本文は分析Indexの閉じたdetailsに保持。v2/v3本文はジャンル別に全Runを最新順で生成し、Indexから直接該当Runへリンクする。旧単一Markdownは移行前の読み取り互換のみ。Run UUIDは新形式の見出しに出さない。

## 検証

登録Validatorは元画像と派生画像の所有・SHA-256・未登録ファイルを確認。分析ValidatorはManifest、要素・領域座標、領域参照・グループ参照、派生レシピ、実画像由来の描画結果とのピクセル一致、Markdown本文との対応を検証する。CLIは記述の意味・目視精度を保証しない。Agentは全Layout Map・Wireframe・要素マップ・Crop・元画像を開き、説明と番号・位置が対応することを確認する。視線や内部CSSは測定せずに断定しない。

[Skill](../.agents/skills/designmemory-web-analyze/SKILL.md) / [分析テンプレート](../templates/readme.md) / [CLI](../tools/readme.md)

## タイトル横断の知識整理

ページ別分析は証拠として維持する。再利用可能な技法の統合は [designmemory-web-distill](../.agents/skills/designmemory-web-distill/SKILL.md) の責務。タイトル別・ジャンル別の知識資料とページRunを区別する。詳細は[知識統合規約](design-knowledge.md)。

## Full Page First + Detail Capture

最新承認済みFull PageをMacroの主根拠として全体Layout Map / Wireframeを作成する。MesoはFull PageとDetailを照合、Micro・固定UI・質感はDetailとCropを根拠にする。短いページは先頭を兼用。取得不能なら理由と範囲を明記。分析v3・1Run最大8画像・既存履歴を維持する。全体Macro Runと詳細Runの所在を報告する。

## ジャンル別生成とIndex

分析Indexは `kind:analysis`、`document_format:"genre-v2"`、`runs`、`genre_overrides` を保持する。旧genre-v1も読み取り・検証できる。各ジャンルは `kind:page-analysis`、`resource_id`、`genre`、`title`、`run_ids` を持つCLI生成ビュー。Manifest v3のelements[].genreで主ジャンルを指定する（旧Runはscopeから割当、既存の静的演出等はIndexのgenre_overridesで個別割当可能）。旧Manifest・Hash・Run ID・派生レシピは改変しない。Macro/MesoはLayout、全体的な視覚特徴はVisual Design、個別要素は主ジャンルへ1回だけ出力する。番号付きElement Map・検索語・制約はIndexから参照する。genre-v2では具体的な要素・領域・演出名をH2とし、固定アンカー `#run-N` と `#run-N-item-M` を付ける。分析対象一覧から直接移動し、Runの制約・履歴は分析Indexへ集約する。Element Mapの番号を各要素に保持し、対応する画像へ直接リンクする。新規追加時は過去Runも同じ書式へ再生成するが、元Manifest・ID・素材は変えない。同一Manifestの再適用はUNCHANGEDを維持する。空ジャンルは生成しない。タイトルIndexから目的のページとジャンルを直接選ぶ。実ファイルやRunを別のEvidenceフォルダに複製しない。

Validatorは生成本文・ジャンルの所属とRun ID、Indexのリンクと対象、画像のHashとレシピを検証する。ジャンルへの意味的な割当の適切さはAgent/人間が確認する。旧v1本文は改変せずIndexに残す。

## 取得世代と選択的な参照

タイトルIndexはページ×ジャンルごとに、最新取得のみ／新旧混在／過去取得／取得世代不明のRunを直接リンクする。最新取得は登録済みセットであり、ライブサイトの現在状態を保証しない。代表要素は最新取得を優先し、同じ世代内では反復の少ない観測済み名称を優先する。検索CLIは全要素名を対象とし、指定Runだけを返せる。新規描画recipe 4はMap・Wireframeの元画像プレビューを最大960×1600px（番号用の右側railを除く）に等比縮小し、縮小後に番号を描画する。元座標・元PNG・原寸Cropを保持し、PNGは可逆圧縮。主根拠のMap/Wireframeのみ本文に展開し、その他は直接リンク。Macroと完全一致するMesoの4記述は参照に置き換え、要素検索で必要なら正本から展開する。旧recipe 1/2/3のピクセル検証と書式は維持。既存PNGの再描画は行わない。

## 動的Run

静的なanalysis_version:3に加え、analysis_version:4（recorded-sequence）を使用できる。録画の元バイト・実フレーム・サンプルの動画先頭フレーム基準時刻・操作記録・観測文・解釈・応用・限界を保持する。静的最新取得世代と混同せずタイトルIndexでは「別録画」と表示。既存v1/v2/v3と描画Recipeは変更しない。[動的分析規約](dynamic-analysis.md) と [動的観測手順](../.agents/skills/designmemory-web-analyze/references/dynamic-observation.md) を参照。
