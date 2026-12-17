# UI — ゼンレスゾーンゼロ — M Ja Jp Video：デザイン分析

[ページ概要](zenless_m-ja-jp-video.md) / [分析Index](zenless_m-ja-jp-video_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [右端へ続く斜めの分類片](#run-1-item-1) | [Run 1](zenless_m-ja-jp-video_analysis_index.md#run-1) |
| [本文に重なる三本線の小窓](#run-1-item-2) | [Run 1](zenless_m-ja-jp-video_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 右端へ続く斜めの分類片

[Run 1・根拠と観測範囲](zenless_m-ja-jp-video_analysis_index.md#run-1)

要素番号 02 · Web UI

![右端へ続く斜めの分類片](assets/analysis-r01-02-control-e2.png)

[元画像](assets/mobile.png) の切り抜き / [Element Map 02](assets/analysis-r01-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 黄緑の最新と灰色の隣接項目が小さな隙間を挟んで並び、右端で一部が切れる。

#### 表面処理

- 文字は水平で各面の両端だけが斜めに落ちる。

### 解釈（仮説）

小さな面を色で分け、先頭の選択位置を示せる。

### 応用方法

短い項目を先に配置し、列が続くときは次の端を残す。

### 適用上の注意

画面外の項目へ到達できるかは操作検証が必要。

<a name="run-1-item-2"></a>

## 本文に重なる三本線の小窓

[Run 1・根拠と観測範囲](zenless_m-ja-jp-video_analysis_index.md#run-1)

要素番号 04 · Web UI

![本文に重なる三本線の小窓](assets/analysis-r01-04-persistent-e3.png)

[元画像](assets/mobile-scroll-001.png) の切り抜き / [Element Map 04](assets/analysis-r01-e3-map.png)

![本文に重なる三本線の小窓](assets/analysis-r01-04-persistent-e4.png)

[元画像](assets/mobile-scroll-002.png) の切り抜き / [Element Map 04](assets/analysis-r01-e4-map.png)

![本文に重なる三本線の小窓](assets/analysis-r01-04-persistent-e5.png)

[元画像](assets/mobile-scroll-003.png) の切り抜き / [Element Map 04](assets/analysis-r01-e5-map.png)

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
| resource_id | `"15615526-28de-45b7-9eb3-534b1fd7bb6d"` |
| genre | `"ui"` |
| title | `"UI — ゼンレスゾーンゼロ — M Ja Jp Video：デザイン分析"` |
| run_ids | `["b6aa273b-2c58-49b5-aa42-f010f426fe8d"]` |

</details>
