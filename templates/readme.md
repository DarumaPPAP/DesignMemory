# 資料テンプレート

> C案（Visual Analysis型）の共通書式。以下は登録・分析・知識整理の完成イメージです。

## 完成イメージ

![書式見本のヒーロー](home/assets/hero.svg)

同じ共通の合成図を題材に、ページ概要から各分析へ移動できます。図は書式検討用に作成したSVGであり、実サイトの取得画像・実測したMotionではありません。

| 資料 | 役割 |
|---|---|
| [サイトIndex](template_index.md) | ページとタイトル単位の知識を探す |
| [Home](home/template_home.md) | ページの入口、代表画像、4ジャンル、取得素材 |
| [分析Index](home/template_home_analysis_index.md) | 分析対象・根拠・履歴を選ぶ |
| [Layout](home/template_home_layout.md) | 全体像、図解、領域間の関係 |
| [UI](home/template_home_ui.md) | 要素別のAnatomy・状態・応用 |
| [Effect](home/template_home_effect.md) | 操作・時間変化・演出の読み方 |
| [Visual Design](home/template_home_visual-design.md) | 配色、文字、造形、質感 |
| [タイトル別の知識](template_ui.md) | 再利用技法と元分析への導線 |

## 利用方法

[書式の設計・採用条件](review-guide.md)を参照してください。見本の画像・値・説明は書式確認用であり、登録時は実素材・観測・実Metadataに置き換えます。空項目は生成しません。

## その他のひな形

| 資料 | 用途 |
|---|---|
| [成果物](creation-template.md) | 自分の制作物・経験 |
| [外部知識](knowledge-template.md) | 原典に基づく知識・ノウハウ |
| [動的分析Manifest](dynamic-analysis-template.json) | 録画Runの入力JSON（実測値へ置換） |
| [Design Discovery Log](design-discovery-log.md) | 探索時の事象・Variant・技術課題・アイデア候補（Agent運用） |
| [Capture Plan](capture-plan-template.md) | Discovery候補と必須資料・承認・Material Gateの対応付け（人間向けMarkdown例） |
| [Capture Plan JSON](capture-plan-template.json) | v1 Schemaの合成例（未承認） |
| [Metadata規約](../docs/library-structure.md#metadata-v2唯一の正本) | ID・Hash・Run・Assets等のデータ契約 |

**生成規約：** 新規登録・新規分析はC案（分析Indexの`document_format: "genre-v2"`）。見本は人間向けの完成イメージであり、`tools/markdown_format.py`と`tools/visual_analysis_format.py`が観測済みデータから決定的に生成します。見本の文章やSVGをコピーして登録しません。観測していないPalette・Anatomy番号・状態・時刻は生成しません。旧genre-v1は検証互換として保持します。

参考：[Carbon Grid](https://carbondesignsystem.com/guidelines/2x-grid/overview/) / [Carbon Tile](https://www.carbondesignsystem.com/building-blocks/core/components/tile/guidelines) / [Atlassian Motion](https://atlassian.design/foundations/motion/applying-motion) / [GOV.UK Accordion](https://design-system.service.gov.uk/components/accordion/)

[資料結果の合成例](material-result-template.json) / [全対象scopeの合成例](material-scope-template.json)：実Hash・確認結果を持つ [収集・Material Gate契約](../docs/material-collection.md) の一時作業用。例は未承認・未確認。
