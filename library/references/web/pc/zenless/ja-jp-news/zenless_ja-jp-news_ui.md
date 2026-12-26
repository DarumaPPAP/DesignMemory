# UI — ゼンレスゾーンゼロ — ニュース情報：デザイン分析

[ページ概要](zenless_ja-jp-news.md) / [分析Index](zenless_ja-jp-news_analysis_index.md)

## 概要

静止画または録画の観測に基づく。録画の時間は先頭動画フレーム基準。

| 分析対象 | 根拠 |
|---|---|
| [現在の分類を残して隣の文字と地を反転する](#run-4-item-1) | [Run 4](zenless_ja-jp-news_analysis_index.md#run-4) |
| [四分類の細い黒帯](#run-3-item-1) | [Run 3](zenless_ja-jp-news_analysis_index.md#run-3) |
| [黒い細帯の中の現在地と配信先](#run-3-item-2) | [Run 3](zenless_ja-jp-news_analysis_index.md#run-3) |
| [黒帯に浮く最新の白い札](#run-2-item-1) | [Run 2](zenless_ja-jp-news_analysis_index.md#run-2) |
| [黒い細帯の中の現在地と配信先](#run-2-item-2) | [Run 2](zenless_ja-jp-news_analysis_index.md#run-2) |
| [現在の分類を残したまま隣のタブに白い面を出す](#run-1-item-1) | [Run 1](zenless_ja-jp-news_analysis_index.md#run-1) |

<a name="run-4"></a>
<a name="run-4-item-1"></a>

## 現在の分類を残して隣の文字と地を反転する

[Run 4・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-4)

[元動画](assets/analysis-r04-recording.mp4) · desktop · 6550 ms

連続再生確認済み。

遷移元URL：https://zenless.hoyoverse.com/ja-jp/news

録画終了時URL：https://zenless.hoyoverse.com/ja-jp/news

### 発火条件・操作記録

2422 ms · hover / .news-tab\_\_item · recorded-log

### 時系列観測（動画先頭フレーム基準）

観測区間：0–6517 ms（差 6517 ms。実装Durationではない）

#### 0 ms / frame 0

![現在の分類を残して隣の文字と地を反転する](assets/analysis-r04-frame-0000.png)

最新だけが白い。

#### 2900 ms / frame 174

![現在の分類を残して隣の文字と地を反転する](assets/analysis-r04-frame-0174.png)

ニュースに灰色の面が現れ文字は暗くなる。

#### 3500 ms / frame 210

![現在の分類を残して隣の文字と地を反転する](assets/analysis-r04-frame-0210.png)

最新とニュースがともに白い。二面の間に黒い隙間。

#### 4750 ms / frame 285

![現在の分類を残して隣の文字と地を反転する](assets/analysis-r04-frame-0285.png)

ニュースの地が黒に戻る。

#### 6517 ms / frame 391

![現在の分類を残して隣の文字と地を反転する](assets/analysis-r04-frame-0391.png)

最新だけが白く、同じ記事列が見える。

### 解釈（仮説）

白い面が横に移動せず一枚増えるため、記事を変えない試しの操作でも現在地を参照できる。一方、白が二枚の瞬間だけではどちらが現在地か分からない。

### 応用方法

選択中の札を固定し、隣の候補を別の面で明るくする。滞在中にも現在地を明示したい場合は下線を残す。

### 適用上の注意

この操作はホバーと退出のみ。クリック後の記事更新やキーボード操作の表現には一般化できない。

<a name="run-3"></a>
<a name="run-3-item-1"></a>

## 四分類の細い黒帯

[Run 3・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-3)

要素番号 02 · Web UI

![四分類の細い黒帯](assets/analysis-r03-02-control-e2.png)

[元画像](assets/desktop-b8cbf2d130e5af91.png) の切り抜き / [Element Map 02](assets/analysis-r03-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 黒帯左端の最新だけが白い平行四辺形。残る三項目は黒地の白文字。

#### 表面処理

- 両端だけは丸く、内側の白面は斜めに切れる。

### 解釈（仮説）

一つの操作群の中で現在地を地の反転で発見できる。

### 応用方法

帯の外周は連続させたまま選択位置に明るい面を置く。

### 適用上の注意

一時強調も同色の場合は解除後の現在地を確認できる時間を確保する。

<a name="run-3-item-2"></a>

## 黒い細帯の中の現在地と配信先

[Run 3・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-3)

要素番号 04 · Web UI

![黒い細帯の中の現在地と配信先](assets/analysis-r03-04-persistent-e3.png)

[元画像](assets/desktop-scroll-001-bae47f3f89dfc0e5.png) の切り抜き / [Element Map 04](assets/analysis-r03-e3-map.png)

![黒い細帯の中の現在地と配信先](assets/analysis-r03-04-persistent-e4.png)

[元画像](assets/desktop-scroll-002-6f413c813eb2b7f3.png) の切り抜き / [Element Map 04](assets/analysis-r03-e4-map.png)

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

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## 黒帯に浮く最新の白い札

[Run 2・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-2)

要素番号 02 · Web UI

![黒帯に浮く最新の白い札](assets/analysis-r02-02-control-e2.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 02](assets/analysis-r02-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 黒い丸端の帯に四項目があり、最新の下だけ白い斜端面がある。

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

[Run 2・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-2)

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

[Run 1・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-1)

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
| run_ids | `["08ad6423-a5ae-4f83-88b9-e176381dba24","a0cdb5ca-5070-495a-be84-7d5a3ff077dc","b1be4b6a-9091-490d-a264-abd485631939","2fae7fd2-3f89-4f32-b19d-95220b7681e4"]` |

</details>
