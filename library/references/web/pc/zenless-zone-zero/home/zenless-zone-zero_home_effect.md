# Effect — ゼンレスゾーンゼロ — Home：デザイン分析

[ページ概要](zenless-zone-zero_home.md) / [分析Index](zenless-zone-zero_home_analysis_index.md)

## 概要

静止画または録画の観測に基づく。録画の時間は先頭動画フレーム基準。

| 分析対象 | 根拠 |
|---|---|
| [キャラクター紹介の段階的な画面展開](#run-3-item-1) | [Run 3](zenless-zone-zero_home_analysis_index.md#run-3) |
| [掲載ゲーム画像内の青い弧状の光](#run-1-item-1) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |

<a name="run-3"></a>
<a name="run-3-item-1"></a>

## キャラクター紹介の段階的な画面展開

[Run 3・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-3)

[元動画](assets/analysis-r03-recording.webm) · desktop · 10000 ms

サンプルフレームのみ確認。連続挙動は未観測。

遷移元URL：https://zenless.hoyoverse.com/ja-jp/main

録画終了時URL：https://zenless.hoyoverse.com/ja-jp/main

### 発火条件・操作記録

未記録。因果関係は断定しない。

### 時系列観測（動画先頭フレーム基準）

観測区間：1600–3000 ms（差 1400 ms。実装Durationではない）

#### 1600 ms / frame 40

![キャラクター紹介の段階的な画面展開](assets/analysis-r03-frame-0040.png)

蛍光黄緑の大面が画面下部にあり、黒い斜線で左右を分割。見出しは左端で一部しか見えず、人物・白い表示面・右側の名前は未表示。下部の選択帯ともっと見るボタンは見えている。

#### 1800 ms / frame 45

![キャラクター紹介の段階的な画面展開](assets/analysis-r03-frame-0045.png)

左の日本語見出し・英字・02がより広く表示され、右側に白い斜めの面が現れている。人物はまだ見えない。

#### 2040 ms / frame 51

![キャラクター紹介の段階的な画面展開](assets/analysis-r03-frame-0051.png)

白い面が中央側まで広がり、人物が右側に現れている。左側の02は読める状態。

#### 2400 ms / frame 60

![キャラクター紹介の段階的な画面展開](assets/analysis-r03-frame-0060.png)

人物が中央寄りに大きく表示され、右側に名前文字の一部が現れている。黒い背景文字も見える。

#### 3000 ms / frame 75

![キャラクター紹介の段階的な画面展開](assets/analysis-r03-frame-0075.png)

中央の人物、左の02・見出し、右の名前、下のサムネイル帯が揃う。人物は背景・見出し面の境界をまたいで重なる。

### 解釈（仮説）

背景面・章見出し・人物・名前を同時に完成させず、視認可能な段階を分けることで主役の登場を強調する演出と解釈できる。

### 応用方法

章の基礎面、主役のグラフィック、名称などの補足情報を別の表示グループに分け、重要な要素が読める順番で状態遷移させる。斜め面の角度を見出しや背景の形状と共通化する。

### 適用上の注意

開始・終了は選択フレーム間でしか特定できない。右からの出現位置は観測できるが、連続軌跡、Mask方式、正確なDuration/Easing、CSS/JS実装、操作可能時刻は未観測。

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 掲載ゲーム画像内の青い弧状の光

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

要素番号 07 · イラスト・映像素材

![掲載ゲーム画像内の青い弧状の光](assets/analysis-r01-07-blue-arc-e6.png)

[元画像](assets/desktop-scroll-005.png) の切り抜き / [Element Map 07](assets/analysis-r01-e6-map.png)

### 静止画で観測した演出表現

#### 光・影

- 中心付近の青白い光と、右側の青く湾曲した太い帯が見える。

#### 奥行き・レイヤー

- 暗い街の背景に高輝度の光が前景として重なる。

### 解釈（仮説）

中心の強い光と広い曲線がアクションの方向性を視覚的に示すように見える。

### 応用方法

発光の核と曲線の帯を別の層にし、背景の明度を抑えて前景を読ませる。

### 適用上の注意

静止掲載画像のみ。Trigger、Duration、Motion、音声、実装は不明。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"642d65f7-5d84-4dde-8eea-b9ef7a73c6c8"` |
| genre | `"effect"` |
| title | `"Effect — ゼンレスゾーンゼロ — Home：デザイン分析"` |
| run_ids | `["aea95b36-6459-4447-a70a-d3d5ca913287","4791e1b0-469a-435d-a9a4-43063ba03052"]` |

</details>
