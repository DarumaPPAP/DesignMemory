# UI — ゼンレスゾーンゼロ — ニュース情報：デザイン分析

[ページ概要](zenless_ja-jp-news.md) / [デザイン分析一覧](zenless_ja-jp-news_analysis_index.md)

<a name="overview"></a>

## 概要

![黒帯に浮く最新の白い札](assets/analysis-r02-e2-map.png)

**02 · 黒帯に浮く最新の白い札**　黒い丸端の帯に四項目があり、最新の下だけ白い斜端面がある。

| 分析対象 | 観測資料 |
|---|---|
| [黒帯に浮く最新の白い札](#run-2-item-1) | [静止画（2026-12-17）](zenless_ja-jp-news_analysis_index.md#run-2) |
| [黒い細帯の中の現在地と配信先](#run-2-item-2) | [静止画（2026-12-17）](zenless_ja-jp-news_analysis_index.md#run-2) |
| [現在の分類を残したまま隣のタブに白い面を出す](#run-1-item-1) | [操作動画（2026-12-17）](zenless_ja-jp-news_analysis_index.md#run-1) |

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## 黒帯に浮く最新の白い札

[分析の根拠と確認範囲](zenless_ja-jp-news_analysis_index.md#run-2)

要素番号 02 · Web UI

![黒帯に浮く最新の白い札](assets/analysis-r02-02-control-e2.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 02](assets/analysis-r02-e2-map.png)

### Anatomy / 観測した表現

[形状の観測と位置を確認](#overview)

#### 表面処理

- 中央の文字は水平で、外側の丸みと内側の斜線が異なる。

### 解釈（仮説）

帯のまとまりと項目の独立性を同時に示せる。

### 応用方法

一覧の先頭と帯の左端を揃え、選択面の左右に傾斜分の余白を足す。

### 適用上の注意

白い面が二つ並ぶ場合は選択と仮状態の識別を別の記号で補う。

<a name="run-2-item-2"></a>

## 黒い細帯の中の現在地と配信先

[分析の根拠と確認範囲](zenless_ja-jp-news_analysis_index.md#run-2)

要素番号 04 · Web UI

![黒い細帯の中の現在地と配信先](assets/analysis-r02-04-persistent-e3.png)

[元画像](assets/desktop-scroll-001.png) の切り抜き / [Element Map 04](assets/analysis-r02-e3-map.png)

![黒い細帯の中の現在地と配信先](assets/analysis-r02-04-persistent-e4.png)

[元画像](assets/desktop-scroll-002.png) の切り抜き / [Element Map 04](assets/analysis-r02-e4-map.png)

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

## 現在の分類を残したまま隣のタブに白い面を出す

[分析の根拠と確認範囲](zenless_ja-jp-news_analysis_index.md#run-1)

[元動画](assets/analysis-r01-recording.mp4) · desktop · 7283 ms

連続再生確認済み。

遷移元URL：https://zenless.hoyoverse.com/ja-jp/news

録画終了時URL：https://zenless.hoyoverse.com/ja-jp/news

### 発火条件・操作記録

未記録。因果関係は断定しない。

### 時系列観測（動画先頭フレーム基準）

観測区間：2000–6250 ms（差 4250 ms。実装Durationではない）

#### 2000 ms / frame 120

![現在の分類を残したまま隣のタブに白い面を出す](assets/analysis-r01-frame-0120.png)

黒帯の左端「最新」だけが白地。

#### 2683 ms / frame 161

![現在の分類を残したまま隣のタブに白い面を出す](assets/analysis-r01-frame-0161.png)

隣のニュースは白文字で黒地。

#### 3350 ms / frame 201

![現在の分類を残したまま隣のタブに白い面を出す](assets/analysis-r01-frame-0201.png)

ニュースにも斜端の白い面が現れる。左端の白は残る。

#### 4567 ms / frame 274

![現在の分類を残したまま隣のタブに白い面を出す](assets/analysis-r01-frame-0274.png)

二つの白面が並び、下のカードの順序は同じ。

#### 4833 ms / frame 290

![現在の分類を残したまま隣のタブに白い面を出す](assets/analysis-r01-frame-0290.png)

ニュース側の面が薄れ、最新の塗りは残っている。

#### 6250 ms / frame 375

![現在の分類を残したまま隣のタブに白い面を出す](assets/analysis-r01-frame-0375.png)

ニュースは黒帯上の白文字に戻る。

### 解釈（仮説）

滞在中の仮の対象と現在地を同時に表示できるが、途中の1枚では選択候補が二つに見える。

### 応用方法

分類バーの現在地とポインターの対象を別々に管理する。退出時は仮の面だけ消し、一覧を再配置しない。

### 適用上の注意

ホバーできない入力向けに別のフォーカス表示が必要。複数選択できない画面では現在地に下線などを併用する。記事のホバーやクリック結果は未観測。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"ba9c2f75-be89-4a07-983d-15c9075c3045"` |
| genre | `"ui"` |
| title | `"UI — ゼンレスゾーンゼロ — ニュース情報：デザイン分析"` |
| run_ids | `["b1be4b6a-9091-490d-a264-abd485631939","2fae7fd2-3f89-4f32-b19d-95220b7681e4"]` |

</details>
