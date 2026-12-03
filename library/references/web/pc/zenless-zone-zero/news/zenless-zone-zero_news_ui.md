# UI — ゼンレスゾーンゼロ — ニュース情報：デザイン分析

[ページ概要](zenless-zone-zero_news.md) / [分析Index](zenless-zone-zero_news_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [黒帯に白い斜面が入る分類タブ](#run-1-item-1) | [Run 1](zenless-zone-zero_news_analysis_index.md#run-1) |
| [ニュースの丸角サムネイルカード](#run-1-item-2) | [Run 1](zenless-zone-zero_news_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 黒帯に白い斜面が入る分類タブ

[Run 1・根拠と観測範囲](zenless-zone-zero_news_analysis_index.md#run-1)

要素番号 02 · Web UI

![黒帯に白い斜面が入る分類タブ](assets/analysis-r01-02-filter-tab-e2.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 02](assets/analysis-r01-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 端が丸い横長の黒帯の内部に、白い斜め端の選択面がある。

#### 配色

- 選択面の明暗が黒帯と反転し、他のラベルは黒地のまま。

### 解釈（仮説）

一体のナビの中で選択状態を目で区別しやすい。

### 応用方法

タブ外枠は統一し、選択面だけ形と明暗を変える。

### 適用上の注意

色・形だけに依存せず、キーボード・読み上げの状態表現も別途設計する。

<a name="run-1-item-2"></a>

## ニュースの丸角サムネイルカード

[Run 1・根拠と観測範囲](zenless-zone-zero_news_analysis_index.md#run-1)

要素番号 03 · Web UI

![ニュースの丸角サムネイルカード](assets/analysis-r01-03-thumbnail-card-e2.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 03](assets/analysis-r01-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 横長の丸角画像の直下に日付・小さな分類ラベル・黒い見出しが並ぶ。

#### 構図

- 画像と文字の左端を合わせ、隣接カードとの間を明灰の地で分ける。

### 解釈（仮説）

画像の彩度が高くても、テキストの位置が揃うことで一覧性を保つ。

### 応用方法

画像枠とメタ情報の整列軸を固定し、サムネイルごとの色を許容する。

### 適用上の注意

表示しきれないタイトルの扱いとタッチ・クリック領域は未確認。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"d8a7300c-89ee-4305-b08f-b4ce2186581a"` |
| genre | `"ui"` |
| title | `"UI — ゼンレスゾーンゼロ — ニュース情報：デザイン分析"` |
| run_ids | `["fc80246d-e96c-426d-a8fa-6e97b71362b9"]` |

</details>
