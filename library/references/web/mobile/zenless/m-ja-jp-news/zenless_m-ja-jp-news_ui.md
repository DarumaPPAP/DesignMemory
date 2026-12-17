# UI — ゼンレスゾーンゼロ — M Ja Jp News：デザイン分析

[ページ概要](zenless_m-ja-jp-news.md) / [分析Index](zenless_m-ja-jp-news_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [本文に重なる三本線の小窓](#run-2-item-1) | [Run 2](zenless_m-ja-jp-news_analysis_index.md#run-2) |
| [四分類をまとめる細い黒帯](#run-1-item-1) | [Run 1](zenless_m-ja-jp-news_analysis_index.md#run-1) |
| [本文に重なる三本線の小窓](#run-1-item-2) | [Run 1](zenless_m-ja-jp-news_analysis_index.md#run-1) |

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## 本文に重なる三本線の小窓

[Run 2・根拠と観測範囲](zenless_m-ja-jp-news_analysis_index.md#run-2)

要素番号 01 · Web UI

![本文に重なる三本線の小窓](assets/analysis-r02-01-persistent-e1.png)

[元画像](assets/mobile-scroll-006.png) の切り抜き / [Element Map 01](assets/analysis-r02-e1-map.png)

![本文に重なる三本線の小窓](assets/analysis-r02-01-persistent-e2.png)

[元画像](assets/mobile-scroll-007.png) の切り抜き / [Element Map 01](assets/analysis-r02-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 黒い角丸の四角に白い縁と横棒が三本。

#### 配色

- 文字や絵が背面に来ても白い外周と黒い内側が残る。

### 解釈（仮説）

異なる背景の上でも操作部の輪郭が位置の目印になる。

### 応用方法

本文の背景色を変えた複数のスクロール位置で輪郭を点検する。

### 適用上の注意

本文の行末やボタンとの重なりは複数の位置で確かめる。

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 四分類をまとめる細い黒帯

[Run 1・根拠と観測範囲](zenless_m-ja-jp-news_analysis_index.md#run-1)

要素番号 02 · Web UI

![四分類をまとめる細い黒帯](assets/analysis-r01-02-control-e2.png)

[元画像](assets/mobile.png) の切り抜き / [Element Map 02](assets/analysis-r01-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 左右に丸みのある帯の中に最新、ニュース、お知らせ、イベントが並ぶ。

#### 表面処理

- 選択中だけ白い斜め札に黒い文字を重ねる。

### 解釈（仮説）

本文より少ない高さで分類全体を見渡せる。

### 応用方法

一画面に収まる項目数に絞り、選択面の傾斜を文字の外へ逃がす。

### 適用上の注意

小さな文字とタップ範囲の一致は画面だけでは不明。

<a name="run-1-item-2"></a>

## 本文に重なる三本線の小窓

[Run 1・根拠と観測範囲](zenless_m-ja-jp-news_analysis_index.md#run-1)

要素番号 04 · Web UI

![本文に重なる三本線の小窓](assets/analysis-r01-04-persistent-e3.png)

[元画像](assets/mobile-scroll-001.png) の切り抜き / [Element Map 04](assets/analysis-r01-e3-map.png)

![本文に重なる三本線の小窓](assets/analysis-r01-04-persistent-e4.png)

[元画像](assets/mobile-scroll-002.png) の切り抜き / [Element Map 04](assets/analysis-r01-e4-map.png)

![本文に重なる三本線の小窓](assets/analysis-r01-04-persistent-e5.png)

[元画像](assets/mobile-scroll-003.png) の切り抜き / [Element Map 04](assets/analysis-r01-e5-map.png)

![本文に重なる三本線の小窓](assets/analysis-r01-04-persistent-e6.png)

[元画像](assets/mobile-scroll-004.png) の切り抜き / [Element Map 04](assets/analysis-r01-e6-map.png)

![本文に重なる三本線の小窓](assets/analysis-r01-04-persistent-e7.png)

[元画像](assets/mobile-scroll-005.png) の切り抜き / [Element Map 04](assets/analysis-r01-e7-map.png)

### Anatomy / 観測した表現

#### 形状

- 黒い角丸の四角に白い縁と横棒が三本。

#### 配色

- 文字や絵が背面に来ても白い外周と黒い内側が残る。

### 解釈（仮説）

異なる背景の上でも操作部の輪郭が位置の目印になる。

### 応用方法

本文の背景色を変えた複数のスクロール位置で輪郭を点検する。

### 適用上の注意

本文の行末やボタンとの重なりは複数の位置で確かめる。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"0d85e130-a581-417e-87a1-0b49aeb41b7d"` |
| genre | `"ui"` |
| title | `"UI — ゼンレスゾーンゼロ — M Ja Jp News：デザイン分析"` |
| run_ids | `["869ab923-a127-4220-9b30-d990ea540aae","a87fdc67-0521-44c8-b555-b2ca7768669a"]` |

</details>
