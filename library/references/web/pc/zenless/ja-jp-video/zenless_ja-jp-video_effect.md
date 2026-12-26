# Effect — ゼンレスゾーンゼロ — 映像資料：デザイン分析

[ページ概要](zenless_ja-jp-video.md) / [分析Index](zenless_ja-jp-video_analysis_index.md)

## 概要

静止画または録画の観測に基づく。録画の時間は先頭動画フレーム基準。

| 分析対象 | 根拠 |
|---|---|
| [長い映像分類名が一時的に地へ溶ける](#run-3-item-1) | [Run 3](zenless_ja-jp-video_analysis_index.md#run-3) |

<a name="run-3"></a>
<a name="run-3-item-1"></a>

## 長い映像分類名が一時的に地へ溶ける

[Run 3・根拠と観測範囲](zenless_ja-jp-video_analysis_index.md#run-3)

[元動画](assets/analysis-r03-recording.mp4) · desktop · 6633 ms

連続再生確認済み。

遷移元URL：https://zenless.hoyoverse.com/ja-jp/video

録画終了時URL：https://zenless.hoyoverse.com/ja-jp/video

### 発火条件・操作記録

2407 ms · hover / .video-tab\_\_item · recorded-log

### 時系列観測（動画先頭フレーム基準）

観測区間：0–6617 ms（差 6617 ms。実装Durationではない）

#### 0 ms / frame 0

![長い映像分類名が一時的に地へ溶ける](assets/analysis-r03-frame-0000.png)

最新は白地。隣のバージョンPVは黒地に白文字。

#### 2900 ms / frame 174

![長い映像分類名が一時的に地へ溶ける](assets/analysis-r03-frame-0174.png)

二番目の面が灰色になり、文字を判別しにくい。

#### 3500 ms / frame 210

![長い映像分類名が一時的に地へ溶ける](assets/analysis-r03-frame-0210.png)

白地に黒いバージョンPV。最新の白も残る。

#### 4750 ms / frame 285

![長い映像分類名が一時的に地へ溶ける](assets/analysis-r03-frame-0285.png)

二番目が黒地に戻り白文字を読める。

#### 6617 ms / frame 397

![長い映像分類名が一時的に地へ溶ける](assets/analysis-r03-frame-0397.png)

最初と同じ分類帯と小型映像列が残る。

### 解釈（仮説）

切替の両端ではよく読めても、途中で文字と地の明度が近づく。隣の区画が動かないことが視線を同じ位置に留める助けになる。

### 応用方法

文字位置を固定し、面の明度が変わる途中だけは文字色の切替を先行させる案を中間フレームで検査する。

### 適用上の注意

一標本から読めない時間の長さや全利用者の読解を断定できない。短い連続ホバーでは再確認が必要。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"485bef03-229e-40bf-8462-a0924ff97928"` |
| genre | `"effect"` |
| title | `"Effect — ゼンレスゾーンゼロ — 映像資料：デザイン分析"` |
| run_ids | `["373567a7-b1ff-417c-bc85-dbfd1409c549"]` |

</details>
