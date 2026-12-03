# UI — ゼンレスゾーンゼロ — ニュース情報：デザイン分析

[ページ概要](zenless-zone-zero_news.md) / [分析Index](zenless-zone-zero_news_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [1列の記事カード](#run-1-item-1) | [Run 1](zenless-zone-zero_news_analysis_index.md#run-1) |
| [斜辺を使ったカテゴリタブ](#run-1-item-2) | [Run 1](zenless-zone-zero_news_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 1列の記事カード

[Run 1・根拠と観測範囲](zenless-zone-zero_news_analysis_index.md#run-1)

要素番号 02 · Web UI

![1列の記事カード](assets/analysis-r01-02-list-card-e2.png)

[元画像](assets/mobile.png) の切り抜き / [Element Map 02](assets/analysis-r01-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 角を部分的に丸めた横長画像と、その直下の黒いタイトル・小さな補足文字。

#### 構図

- 日付・分類と見出しが画像の左端に揃い、明灰地に独立した記事単位を作る。

### 解釈（仮説）

画像の印象を損ねずに情報の単位を明確にする。

### 応用方法

共通の画像比率、文字の左揃え、行間を採用して視覚的な反復を作る。

### 適用上の注意

長い文字の省略・読み上げやタッチ領域は別途確認する。

<a name="run-1-item-2"></a>

## 斜辺を使ったカテゴリタブ

[Run 1・根拠と観測範囲](zenless-zone-zero_news_analysis_index.md#run-1)

要素番号 03 · Web UI

![斜辺を使ったカテゴリタブ](assets/analysis-r01-03-category-tabs-e2.png)

[元画像](assets/mobile.png) の切り抜き / [Element Map 03](assets/analysis-r01-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 黒い連続帯の中に白い斜め端の選択面がある。

#### 配色

- 黒白の反転で選択面を区別する。

### 解釈（仮説）

狭い横幅でも同じ方向の斜面がサイトの統一感を保つ。

### 応用方法

タブの形とラベル位置を統一し、選択面の配色だけを切り替える。

### 適用上の注意

はみ出しやタブの操作は実測していない。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"7139c37f-bbdc-4035-b613-e1e70c40f460"` |
| genre | `"ui"` |
| title | `"UI — ゼンレスゾーンゼロ — ニュース情報：デザイン分析"` |
| run_ids | `["a54f54a8-9d7e-4ac5-8380-813bcc6b7f31"]` |

</details>
