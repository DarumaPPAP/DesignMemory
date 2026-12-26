# Effect — ゼンレスゾーンゼロ — 設定ファイル：デザイン分析

[ページ概要](zenless_ja-jp-world.md) / [分析Index](zenless_ja-jp-world_analysis_index.md)

## 概要

静止画または録画の観測に基づく。録画の時間は先頭動画フレーム基準。

| 分析対象 | 根拠 |
|---|---|
| [明るさが中央位置に先行する表紙送り](#run-4-item-1) | [Run 4](zenless_ja-jp-world_analysis_index.md#run-4) |
| [カセットの開示と中央カードの交代を分ける](#run-1-item-1) | [Run 1](zenless_ja-jp-world_analysis_index.md#run-1) |

<a name="run-4"></a>
<a name="run-4-item-1"></a>

## 明るさが中央位置に先行する表紙送り

[Run 4・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-4)

[元動画](assets/analysis-r04-recording.mp4) · desktop · 8233 ms

連続再生確認済み。

遷移元URL：https://zenless.hoyoverse.com/ja-jp/world

録画終了時URL：https://zenless.hoyoverse.com/ja-jp/world

### 発火条件・操作記録

2422 ms · hover / .world\_\_slide.swiper-slide-active · recorded-log

### 時系列観測（動画先頭フレーム基準）

観測区間：0–8217 ms（差 8217 ms。実装Durationではない）

#### 0 ms / frame 0

![明るさが中央位置に先行する表紙送り](assets/analysis-r04-frame-0000.png)

中央にBANGBOO。右は暗い。

#### 2917 ms / frame 175

![明るさが中央位置に先行する表紙送り](assets/analysis-r04-frame-0175.png)

表紙の右に黄色い背の一部。

#### 3333 ms / frame 200

![明るさが中央位置に先行する表紙送り](assets/analysis-r04-frame-0200.png)

表紙とカセットが横に広がる。

#### 4550 ms / frame 273

![明るさが中央位置に先行する表紙送り](assets/analysis-r04-frame-0273.png)

背の大半が表紙に隠れる。

#### 5333 ms / frame 320

![明るさが中央位置に先行する表紙送り](assets/analysis-r04-frame-0320.png)

中央が一枚の表紙に戻る。

#### 6100 ms / frame 366

![明るさが中央位置に先行する表紙送り](assets/analysis-r04-frame-0366.png)

大きい旧表紙は暗く、右の小さいTHE CITY LIFEがすでに明るい。

#### 6500 ms / frame 390

![明るさが中央位置に先行する表紙送り](assets/analysis-r04-frame-0390.png)

次の表紙が中央付近で広がる。

#### 8217 ms / frame 493

![明るさが中央位置に先行する表紙送り](assets/analysis-r04-frame-0493.png)

新しい表紙が中央で最大。旧表紙は左側に小さく残る。

### 解釈（仮説）

右の候補はまだ小さい段階で主役の明度を得る。視線は中央到着を待たずに次の題名へ移れる。

### 応用方法

開示を閉じてから横送りし、次の項目の文字を移動の早い段階で明るくする。前の項目が大きい時点を点検する。

### 適用上の注意

カセットが表紙に重なる環境では題名を隠す。今回の採用映像はChromeのGPU描画を無効化しOBSのNVENCを維持した。

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## カセットの開示と中央カードの交代を分ける

[Run 1・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-1)

[元動画](assets/analysis-r01-recording.mp4) · desktop · 9400 ms

連続再生確認済み。

遷移元URL：https://zenless.hoyoverse.com/ja-jp/world

録画終了時URL：https://zenless.hoyoverse.com/ja-jp/world

### 発火条件・操作記録

未記録。因果関係は断定しない。

### 時系列観測（動画先頭フレーム基準）

観測区間：2000–8667 ms（差 6667 ms。実装Durationではない）

#### 2000 ms / frame 120

![カセットの開示と中央カードの交代を分ける](assets/analysis-r01-frame-0120.png)

中央のBANGBOOが最大で、左右は暗い。

#### 2767 ms / frame 166

![カセットの開示と中央カードの交代を分ける](assets/analysis-r01-frame-0166.png)

黒い表紙の右端は閉じている。

#### 3617 ms / frame 217

![カセットの開示と中央カードの交代を分ける](assets/analysis-r01-frame-0217.png)

表紙が左へずれ、右側に縦書きの黄緑ラベルとカセットの丸い部分が現れる。

#### 4750 ms / frame 285

![カセットの開示と中央カードの交代を分ける](assets/analysis-r01-frame-0285.png)

右矢印は白地。表紙右の黄緑が細い線に縮む。

#### 6250 ms / frame 375

![カセットの開示と中央カードの交代を分ける](assets/analysis-r01-frame-0375.png)

表紙は閉じ、右隣のカードは暗い。

#### 6500 ms / frame 390

![カセットの開示と中央カードの交代を分ける](assets/analysis-r01-frame-0390.png)

旧中央は大きいまま暗くなり、小さい右カードではTHE CITY LIFEが白く読める。

#### 6917 ms / frame 415

![カセットの開示と中央カードの交代を分ける](assets/analysis-r01-frame-0415.png)

新しい表紙が中央近くで大きくなり、旧表紙は左へ。

#### 8667 ms / frame 520

![カセットの開示と中央カードの交代を分ける](assets/analysis-r01-frame-0520.png)

新しい表紙が中央で最大、左右は小さく暗い。

### 解釈（仮説）

予告では一つの物の内外が動き、交代では隣同士の面積と明暗が入れ替わる。390の時点で、最大の面積と最も明るい題字が別のカードに属するのが手掛かり。

### 応用方法

音楽一覧ではジャケットの中身を少し引き出して試聴先を予告し、曲送り時は次の題名を先に明るくしてから中央へ広げる。

### 適用上の注意

横に開く余地と隣接カードの間隔が必要。プレビューと送りを同じ入力で発火させない。媒体の詳細へ進む挙動は扱わない。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"47bc1563-0848-4a79-b5e7-aff16e6ab8d7"` |
| genre | `"effect"` |
| title | `"Effect — ゼンレスゾーンゼロ — 設定ファイル：デザイン分析"` |
| run_ids | `["0af85230-68e4-4ab0-88ba-2cca0b5c152f","3ea16d63-cfa4-4a9e-9a36-81ebd367f946"]` |

</details>
