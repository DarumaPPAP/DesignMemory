# Effect — ゼンレスゾーンゼロ — 設定ファイル：デザイン分析

[ページ概要](zenless_ja-jp-world.md) / [デザイン分析一覧](zenless_ja-jp-world_analysis_index.md)

## 概要

![カセットの開示と中央カードの交代を分ける](assets/analysis-r01-frame-0520.png)

新しい表紙が中央で最大、左右は小さく暗い。

| 分析対象 | 観測資料 |
|---|---|
| [カセットの開示と中央カードの交代を分ける](#run-1-item-1) | [操作動画（2026-12-17）](zenless_ja-jp-world_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## カセットの開示と中央カードの交代を分ける

[分析の根拠と確認範囲](zenless_ja-jp-world_analysis_index.md#run-1)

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
| run_ids | `["3ea16d63-cfa4-4a9e-9a36-81ebd367f946"]` |

</details>
