# Visual Analysis — C案の完成資料レビュー

> 目的：人間がデザインを理解・比較・再利用できるMarkdownを先に確定し、その後にCLI・Skill・Validatorへ反映する。ここは正式ライブラリではない。

## 完成イメージ

![架空サイトのヒーロー](astra/home/assets/hero.svg)

同じ架空のWebサイトを題材に、ページ概要から各分析へ移動できます。図は書式検討用に作成したSVGであり、実サイトの取得画像・実測したMotionではありません。

| 資料 | 役割 |
|---|---|
| [サイトIndex](astra/astra_index.md) | ページとタイトル単位の知識を探す |
| [Home](astra/home/astra_home.md) | ページの入口、代表画像、4ジャンル、取得素材 |
| [分析Index](astra/home/astra_home_analysis_index.md) | 分析対象・根拠・履歴を選ぶ |
| [Layout](astra/home/astra_home_layout.md) | 全体像、図解、領域間の関係 |
| [UI](astra/home/astra_home_ui.md) | 要素別のAnatomy・状態・応用 |
| [Effect](astra/home/astra_home_effect.md) | 操作・時間変化・演出の読み方 |
| [Visual Design](astra/home/astra_home_visual-design.md) | 配色、文字、造形、質感 |
| [タイトル別の知識](astra/astra_ui.md) | 再利用技法と元分析への導線 |

## レビューで決めること

[書式の設計・採用条件](review-guide.md) を基準とし、GitHubで各ページを開いて実際の余白・文字サイズ・図の見え方・目次から目的の要素に到達できるかを確認する。資料の完成イメージを確定するまで正式な生成実装を置き換えない。

参考：[Carbon Grid](https://carbondesignsystem.com/guidelines/2x-grid/overview/) / [Carbon Tile](https://www.carbondesignsystem.com/building-blocks/core/components/tile/guidelines) / [Atlassian Motion](https://atlassian.design/foundations/motion/applying-motion) / [GOV.UK Accordion](https://design-system.service.gov.uk/components/accordion/)
