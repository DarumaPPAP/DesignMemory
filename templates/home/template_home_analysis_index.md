# Template — Home：分析Index

[ページ概要](template_home.md) / [サイト一覧](../template_index.md)

各分析の入口です。詳細な説明は各ジャンルにあり、このIndexに分析本文を重複保存しません。

## ジャンルと分析対象

| ジャンル | 主な対象 | 参照素材 |
|---|---|---|
| [Layout](template_home_layout.md) | [全体構成](template_home_layout.md#全体構成)、[領域間の関係](template_home_layout.md#領域間の関係) | [全体図](assets/full-page.svg) |
| [UI](template_home_ui.md) | [Character Card](template_home_ui.md#character-card)、[Profile Panel](template_home_ui.md#profile-panel) | [カード](assets/card-detail.svg)、[詳細](assets/profile-detail.svg) |
| [Effect](template_home_effect.md) | [Character Transition](template_home_effect.md#character-transition) | [模式図](assets/transition-storyboard.svg) |
| [Visual Design](template_home_visual-design.md) | [Color Palette](template_home_visual-design.md#color-palette)、[Typography](template_home_visual-design.md#typography)、[Shape and Texture](template_home_visual-design.md#shape-and-texture) | [表現の拡大図](assets/visual-detail.svg) |

## 分析マップ

| 図 | 目的 |
|---|---|
| [Layout Map](assets/layout-map.svg) | 元図と領域番号の対応 |
| [Wireframe](assets/wireframe.svg) | 配置とサイズの抽象化 |

## Run・取得履歴

正式な資料では、取得世代・観測画像・対象ジャンル・Runへの直接リンクをここにまとめます。合成例には実行履歴がないためRun一覧は作りません。

## 参照範囲

本資料は書式確認用の合成図を対象とするため、正式な取得世代・Run・元動画・試聴記録は存在しません。実データでは、分析Indexが既存のRun ID、取得世代、元素材、派生画像と対応関係を保持します。


---

<details>
<summary>Metadata / 登録情報</summary>

以下はMetadata v2の構造例です。未取得のID・Hash等は正式データとして使用できません。

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"analysis"` |
| resource_id | `null` |
| title | `"Template — Home：分析Index"` |
| runs | `[]` |
| document_format | `"genre-v2"` |
| genre_overrides | `{}` |

document_formatはC案の生成書式。旧genre-v1は読み取り・検証互換として保持します。

</details>
