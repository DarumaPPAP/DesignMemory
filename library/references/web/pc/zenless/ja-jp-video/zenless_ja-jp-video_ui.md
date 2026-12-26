# UI — ゼンレスゾーンゼロ — 映像資料：デザイン分析

[ページ概要](zenless_ja-jp-video.md) / [分析Index](zenless_ja-jp-video_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [長い分類名を受ける五分割の帯](#run-2-item-1) | [Run 2](zenless_ja-jp-video_analysis_index.md#run-2) |
| [黒い細帯の中の現在地と配信先](#run-2-item-2) | [Run 2](zenless_ja-jp-video_analysis_index.md#run-2) |
| [三列分の幅に収めた分類帯](#run-1-item-1) | [Run 1](zenless_ja-jp-video_analysis_index.md#run-1) |
| [黒い細帯の中の現在地と配信先](#run-1-item-2) | [Run 1](zenless_ja-jp-video_analysis_index.md#run-1) |

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## 長い分類名を受ける五分割の帯

[Run 2・根拠と観測範囲](zenless_ja-jp-video_analysis_index.md#run-2)

要素番号 02 · Web UI

![長い分類名を受ける五分割の帯](assets/analysis-r02-02-control-e2.png)

[元画像](assets/desktop-37d0b556bd89a562.png) の切り抜き / [Element Map 02](assets/analysis-r02-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 最新からスペシャルまで黒い一帯に五つ。短い最新の左右にも白い余地がある。

#### 表面処理

- 外周は丸く、白い区画は斜めの端を持つ。

### 解釈（仮説）

短いラベルにも幅を配ると長いラベルの位置を見失いにくい。

### 応用方法

最長表記が収まる幅で区画を設計し、短い語も同じ中心軸に揃える。

### 適用上の注意

翻訳で文字が隣の斜辺に触れる場合は列数を減らす。

<a name="run-2-item-2"></a>

## 黒い細帯の中の現在地と配信先

[Run 2・根拠と観測範囲](zenless_ja-jp-video_analysis_index.md#run-2)

要素番号 04 · Web UI

![黒い細帯の中の現在地と配信先](assets/analysis-r02-04-persistent-e3.png)

[元画像](assets/desktop-scroll-001-77fa1148e3e31cad.png) の切り抜き / [Element Map 04](assets/analysis-r02-e3-map.png)

![黒い細帯の中の現在地と配信先](assets/analysis-r02-04-persistent-e4.png)

[元画像](assets/desktop-scroll-002-a257e36aab2e760b.png) の切り抜き / [Element Map 04](assets/analysis-r02-e4-map.png)

### Anatomy / 観測した表現

#### 形状

- 黒帯の中で現在の分類は白い面、ダウンロードは黄緑の面に載る。

#### 配色

- 白と黄緑の間に細い文字項目が続く。

### 解釈（仮説）

異なる背景の上でも操作部の輪郭が位置の目印になる。

### 応用方法

本文の背景色を変えた複数のスクロール位置で輪郭を点検する。

### 適用上の注意

本文の行末やボタンとの重なりは複数の位置で確かめる。

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 三列分の幅に収めた分類帯

[Run 1・根拠と観測範囲](zenless_ja-jp-video_analysis_index.md#run-1)

要素番号 02 · Web UI

![三列分の幅に収めた分類帯](assets/analysis-r01-02-control-e2.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 02](assets/analysis-r01-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 中央の横長の黒帯に最新からエキシビションまで五項目が並ぶ。

#### 表面処理

- 白い選択面だけ斜めの端を持ち、背景の薄い灰色と黒い帯で挟まれる。

### 解釈（仮説）

分類の作用範囲を下の三列の幅に合わせられる。

### 応用方法

タブ列を一覧幅に合わせ、最長語の左右にも余白を持たせる。

### 適用上の注意

翻訳で項目が増えたら等分を強制しない。

<a name="run-1-item-2"></a>

## 黒い細帯の中の現在地と配信先

[Run 1・根拠と観測範囲](zenless_ja-jp-video_analysis_index.md#run-1)

要素番号 04 · Web UI

![黒い細帯の中の現在地と配信先](assets/analysis-r01-04-persistent-e3.png)

[元画像](assets/desktop-scroll-001.png) の切り抜き / [Element Map 04](assets/analysis-r01-e3-map.png)

![黒い細帯の中の現在地と配信先](assets/analysis-r01-04-persistent-e4.png)

[元画像](assets/desktop-scroll-002.png) の切り抜き / [Element Map 04](assets/analysis-r01-e4-map.png)

### Anatomy / 観測した表現

#### 形状

- 黒帯の中で現在の分類は白い面、ダウンロードは黄緑の面に載る。

#### 配色

- 白と黄緑の間に細い文字項目が続く。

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
| resource_id | `"485bef03-229e-40bf-8462-a0924ff97928"` |
| genre | `"ui"` |
| title | `"UI — ゼンレスゾーンゼロ — 映像資料：デザイン分析"` |
| run_ids | `["030d3bf7-307d-42d3-8a72-9799029ed296","c7d9bfba-a593-4495-bb05-7dcec6460c2f"]` |

</details>
