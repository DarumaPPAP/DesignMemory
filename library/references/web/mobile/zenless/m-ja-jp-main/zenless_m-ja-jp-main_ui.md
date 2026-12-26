# UI — ゼンレスゾーンゼロ — ホーム：デザイン分析

[ページ概要](zenless_m-ja-jp-main.md) / [分析Index](zenless_m-ja-jp-main_analysis_index.md)

## 概要

静止画または録画の観測に基づく。録画の時間は先頭動画フレーム基準。

| 分析対象 | 根拠 |
|---|---|
| [下端の配信ボタンが閉じてから右上に現れる章ナビ](#run-3-item-1) | [Run 3](zenless_m-ja-jp-main_analysis_index.md#run-3) |
| [下端に並ぶ二つの配信ボタン](#run-2-item-1) | [Run 2](zenless_m-ja-jp-main_analysis_index.md#run-2) |
| [本文に重なる三本線の小窓](#run-2-item-2) | [Run 2](zenless_m-ja-jp-main_analysis_index.md#run-2) |
| [縦移動に合わせて配信導線を章ナビに譲る](#run-1-item-1) | [Run 1](zenless_m-ja-jp-main_analysis_index.md#run-1) |

<a name="run-3"></a>
<a name="run-3-item-1"></a>

## 下端の配信ボタンが閉じてから右上に現れる章ナビ

[Run 3・根拠と観測範囲](zenless_m-ja-jp-main_analysis_index.md#run-3)

[元動画](assets/analysis-r03-recording.mp4) · mobile · 6367 ms

連続再生確認済み。

遷移元URL：https://zenless.hoyoverse.com/m/ja-jp/main

録画終了時URL：https://zenless.hoyoverse.com/m/ja-jp/main

### 発火条件・操作記録

未記録。因果関係は断定しない。

### 時系列観測（動画先頭フレーム基準）

観測区間：1667–5333 ms（差 3666 ms。実装Durationではない）

#### 1667 ms / frame 100

![下端の配信ボタンが閉じてから右上に現れる章ナビ](assets/analysis-r03-frame-0100.png)

車の下に02の人物紹介。下端の黒い帯にクラウド版とダウンロードの黄緑ボタンが並ぶ。

#### 2333 ms / frame 140

![下端の配信ボタンが閉じてから右上に現れる章ナビ](assets/analysis-r03-frame-0140.png)

車が上へ移り、左上の大きなロゴと横組みの表記が重なる。下端の帯が映像資料に重なり、ボタンの文字は見えない。

#### 2517 ms / frame 151

![下端の配信ボタンが閉じてから右上に現れる章ナビ](assets/analysis-r03-frame-0151.png)

左上には小型ロゴ、下端には細い帯と上向きの矢印。右上の三本線はまだ見えない。

#### 2667 ms / frame 160

![下端の配信ボタンが閉じてから右上に現れる章ナビ](assets/analysis-r03-frame-0160.png)

03のフィルム状の下辺と04の見出しが画面に入り、右上は斜めのフィルム帯が見える。

#### 2833 ms / frame 170

![下端の配信ボタンが閉じてから右上に現れる章ナビ](assets/analysis-r03-frame-0170.png)

固定ヘッダーの下、右端に白い三本線の黒いボタンが現れる。上部の「今すぐダウンロード」は残る。

#### 3083 ms / frame 185

![下端の配信ボタンが閉じてから右上に現れる章ナビ](assets/analysis-r03-frame-0185.png)

三本線の下に人物名が収まり、02の選択列、03の映像資料、04のカード下端が同時に見える。

#### 5333 ms / frame 320

![下端の配信ボタンが閉じてから右上に現れる章ナビ](assets/analysis-r03-frame-0320.png)

章番号と三本線の位置は変わらず、04のカード下端と画面下の矢印の間に黒い余白がある。

### 解釈（仮説）

二つの配信ボタンが退いた直後は、映像資料の下辺まで目を移せる。章ナビが少し遅れて別の角に現れるため、画面の上下で大きな操作部が同時に入れ替わる瞬間がない。

### 応用方法

縦長の作品一覧で下端の配信帯を畳む際は、入手先をヘッダーにも残す。次の章が見えてから章ナビを出し、停止時に人物名とカード下端の両方が読めるか確認する。

### 適用上の注意

同じ画面幅でも停止位置が深いと章ナビが人物名に重なる。文字の長さやスワイプ量を変えて検証する。

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## 下端に並ぶ二つの配信ボタン

[Run 2・根拠と観測範囲](zenless_m-ja-jp-main_analysis_index.md#run-2)

要素番号 02 · Web UI

![下端に並ぶ二つの配信ボタン](assets/analysis-r02-02-control-e2.png)

[元画像](assets/mobile.png) の切り抜き / [Element Map 02](assets/analysis-r02-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 黒い帯の上に黄緑の角丸長方形が二つ並ぶ。

#### 表面処理

- 太い黒字とほぼ同じ高さの面を使い、二つの選択肢を同じ強さで表示する。

### 解釈（仮説）

端末の入手方法を比較できる一方、下の情報は狭くなる。

### 応用方法

導線のラベルを一行で比較し、背面の小さなリンクとの重なりを確認する。

### 適用上の注意

片方だけが主目的なら等しい強度は避ける。

<a name="run-2-item-2"></a>

## 本文に重なる三本線の小窓

[Run 2・根拠と観測範囲](zenless_m-ja-jp-main_analysis_index.md#run-2)

要素番号 04 · Web UI

![本文に重なる三本線の小窓](assets/analysis-r02-04-persistent-e3.png)

[元画像](assets/mobile-scroll-001.png) の切り抜き / [Element Map 04](assets/analysis-r02-e3-map.png)

![本文に重なる三本線の小窓](assets/analysis-r02-04-persistent-e4.png)

[元画像](assets/mobile-scroll-002.png) の切り抜き / [Element Map 04](assets/analysis-r02-e4-map.png)

![本文に重なる三本線の小窓](assets/analysis-r02-04-persistent-e5.png)

[元画像](assets/mobile-scroll-003.png) の切り抜き / [Element Map 04](assets/analysis-r02-e5-map.png)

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

## 縦移動に合わせて配信導線を章ナビに譲る

[Run 1・根拠と観測範囲](zenless_m-ja-jp-main_analysis_index.md#run-1)

[元動画](assets/analysis-r01-recording.mp4) · mobile · 6767 ms

連続再生確認済み。

遷移元URL：https://zenless.hoyoverse.com/m/ja-jp/main

録画終了時URL：https://zenless.hoyoverse.com/m/ja-jp/main

### 発火条件・操作記録

未記録。因果関係は断定しない。

### 時系列観測（動画先頭フレーム基準）

観測区間：2000–5833 ms（差 3833 ms。実装Durationではない）

#### 2000 ms / frame 120

![縦移動に合わせて配信導線を章ナビに譲る](assets/analysis-r01-frame-0120.png)

大きなロゴがヘッダーをまたぎ、下端に黄緑の二つの導線。

#### 2667 ms / frame 160

![縦移動に合わせて配信導線を章ナビに譲る](assets/analysis-r01-frame-0160.png)

車と人物紹介の間に斜めのフィルム帯。下端ボタンは残る。

#### 2967 ms / frame 178

![縦移動に合わせて配信導線を章ナビに譲る](assets/analysis-r01-frame-0178.png)

ロゴが横長の表記と重なる。車は上へ移り、下端に両ボタンがある。

#### 3200 ms / frame 192

![縦移動に合わせて配信導線を章ナビに譲る](assets/analysis-r01-frame-0192.png)

上に小型ロゴと横組みの文字。映像資料の下まで見え、大型ボタンは見えない。

#### 3750 ms / frame 225

![縦移動に合わせて配信導線を章ナビに譲る](assets/analysis-r01-frame-0225.png)

右上に三本線が現れ、03と04、05の上端が見える。

#### 5833 ms / frame 350

![縦移動に合わせて配信導線を章ナビに譲る](assets/analysis-r01-frame-0350.png)

上の小型ロゴと三本線の位置は変わらず、04の絵柄は変わっている。

### 解釈（仮説）

冒頭の獲得導線が退くと、一覧を読むための縦寸法が増える。上部に小型の配信ボタンが残るため、入口も保たれる。

### 応用方法

縦長の作品案内では初期の複数CTAを下に置き、閲覧が進んだ状態では一つをヘッダーへ残して章移動を優先する。

### 適用上の注意

スワイプの停止位置で操作が本文を塞がないか確認する。04の絵柄変化とスワイプとの因果や逆方向の挙動は未確認。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"0e9f269f-0bc2-4811-9e24-3b5306f98874"` |
| genre | `"ui"` |
| title | `"UI — ゼンレスゾーンゼロ — ホーム：デザイン分析"` |
| run_ids | `["b090aa9a-a1d6-4f46-a26d-fe1e13f3d2b8","e6c5e3f9-25ca-4af6-aa2a-91009a1787d6","1db0751e-6dd1-47fb-b2f7-5dd067917c9a"]` |

</details>
