# UI — ゼンレスゾーンゼロ — Home：デザイン分析

[ページ概要](zenless-zone-zero_home.md) / [分析Index](zenless-zone-zero_home_analysis_index.md)

## 概要

静止画または録画の観測に基づく。録画の時間は先頭動画フレーム基準。

| 分析対象 | 根拠 |
|---|---|
| [右端の章番号ナビの状態変化](#run-3-item-1) | [Run 3](zenless-zone-zero_home_analysis_index.md#run-3) |
| [ヘッダーロゴの大・小表示の切替](#run-3-item-2) | [Run 3](zenless-zone-zero_home_analysis_index.md#run-3) |
| [黒いストア導線の密集グリッド](#run-1-item-1) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [02の人物と横長選択列](#run-1-item-2) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [注目ニュースのドットと詳細導線](#run-1-item-3) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [Drip Festの蛍光帯と小さい端末風画像](#run-1-item-4) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [SNSアイコンが反復する黒い帯](#run-1-item-5) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |

<a name="run-3"></a>
<a name="run-3-item-1"></a>

## 右端の章番号ナビの状態変化

[Run 3・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-3)

[元動画](assets/analysis-r03-recording.webm) · desktop · 10000 ms

サンプルフレームのみ確認。連続挙動は未観測。

遷移元URL：https://zenless.hoyoverse.com/ja-jp/main

録画終了時URL：https://zenless.hoyoverse.com/ja-jp/main

### 発火条件・操作記録

未記録。因果関係は断定しない。

### 時系列観測（動画先頭フレーム基準）

観測区間：0–5600 ms（差 5600 ms。実装Durationではない）

#### 0 ms / frame 0

![右端の章番号ナビの状態変化](assets/analysis-r03-frame-0000.png)

右端の黒い縦長ナビで01の数字が蛍光黄緑、次の番号が下側に見える。

#### 1600 ms / frame 40

![右端の章番号ナビの状態変化](assets/analysis-r03-frame-0040.png)

下方向に画面構成が変わった状態。01が白で表示され、下側に02の蛍光黄緑表示が見える。

#### 1800 ms / frame 45

![右端の章番号ナビの状態変化](assets/analysis-r03-frame-0045.png)

右端の同じ黒いナビ枠内で01と02の位置関係が変化している。02は蛍光黄緑。

#### 3000 ms / frame 75

![右端の章番号ナビの状態変化](assets/analysis-r03-frame-0075.png)

02が枠の中央寄りで蛍光黄緑、03が下端で白。キャラクター紹介の表示状態と対応する。

#### 5600 ms / frame 140

![右端の章番号ナビの状態変化](assets/analysis-r03-frame-0140.png)

車両の冒頭画面に戻り、01が蛍光黄緑の表示へ戻っている。

### 解釈（仮説）

長いページで現在の章を強調する表示と考えられる。画面遷移と同じ色・章番号を使うことで現在位置と本文を対応づける。

### 応用方法

章の識別子と選択状態を別レイヤーで表示し、現在の章を色と位置の両方で示す。逆方向に戻った場合も状態を復元できるようにする。

### 適用上の注意

右端UIへのクリックやキーボード操作は実施していない。スクロールとの対応は観測された状態の相関で、内部の閾値・イベント・因果関係・アクセシビリティは未検証。

<a name="run-3-item-2"></a>

## ヘッダーロゴの大・小表示の切替

[Run 3・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-3)

[元動画](assets/analysis-r03-recording.webm) · desktop · 10000 ms

サンプルフレームのみ確認。連続挙動は未観測。

遷移元URL：https://zenless.hoyoverse.com/ja-jp/main

録画終了時URL：https://zenless.hoyoverse.com/ja-jp/main

### 発火条件・操作記録

未記録。因果関係は断定しない。

### 時系列観測（動画先頭フレーム基準）

観測区間：0–5600 ms（差 5600 ms。実装Durationではない）

#### 0 ms / frame 0

![ヘッダーロゴの大・小表示の切替](assets/analysis-r03-frame-0000.png)

左上の大きな白いZ形ロゴが黒いヘッダー下へ張り出している。

#### 1600 ms / frame 40

![ヘッダーロゴの大・小表示の切替](assets/analysis-r03-frame-0040.png)

スクロール後も大きなロゴの張り出しが残っている。

#### 1800 ms / frame 45

![ヘッダーロゴの大・小表示の切替](assets/analysis-r03-frame-0045.png)

大きなロゴは縮小した見え方となり、周辺に暗い重なりが見える。

#### 3000 ms / frame 75

![ヘッダーロゴの大・小表示の切替](assets/analysis-r03-frame-0075.png)

ヘッダー内に小さいZ形ロゴと横長の文字ロゴが収まり、本文への張り出しはない。

#### 5600 ms / frame 140

![ヘッダーロゴの大・小表示の切替](assets/analysis-r03-frame-0140.png)

冒頭の大きなロゴ表示に戻っている。

### 解釈（仮説）

冒頭のブランド演出とスクロール中の省スペースなナビゲーション表現を区別していると考えられる。

### 応用方法

Hero用の大きいロゴと常設ナビ用の小さいロゴを状態別に設計し、コンテンツを読む段階ではヘッダー内に収める。戻り状態も確認する。

### 適用上の注意

フレーム単位の外観差のみ。Scale・Opacityの正確な値、ロゴの入れ替え方式、クリック領域、遷移時間は未測定。

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 黒いストア導線の密集グリッド

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

要素番号 02 · Web UI

![黒いストア導線の密集グリッド](assets/analysis-r01-02-store-buttons-e1.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 02](assets/analysis-r01-e1-map.png)

### Anatomy / 観測した表現

#### 形状

- 黒い横長矩形のボタンを複数列に並べ、白いプラットフォームロゴを載せる。

#### 配色

- 左側の蛍光色の面と黒いボタンの集団が対照になる。

### 解釈（仮説）

多くの導線を一つの機能群としてまとめる印象。

### 応用方法

ロゴの種類が異なっても背景・高さ・間隔を揃える。

### 適用上の注意

各導線の可読性と優先順位、操作可能領域を別途確認する。

<a name="run-1-item-2"></a>

## 02の人物と横長選択列

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

要素番号 03 · Web UI

![02の人物と横長選択列](assets/analysis-r01-03-character-carousel-e2.png)

[元画像](assets/desktop-scroll-001.png) の切り抜き / [Element Map 03](assets/analysis-r01-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 細い黒い外枠に小さい横長サムネイルと左右矢印が収まる。

#### 配色

- 一部のサムネイルを明るい色・枠で強調し、周囲の黄緑面と連続する。

### 解釈（仮説）

小さな選択列が大きい人物画像を邪魔しない。

### 応用方法

人物画を主役にして、小さな選択ナビだけ帯の端に配置する。

### 適用上の注意

静止画の選択状態は撮影時点に限定する。

<a name="run-1-item-3"></a>

## 注目ニュースのドットと詳細導線

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

要素番号 05 · Web UI

![注目ニュースのドットと詳細導線](assets/analysis-r01-05-news-feature-e4.png)

[元画像](assets/desktop-scroll-003.png) の切り抜き / [Element Map 05](assets/analysis-r01-e4-map.png)

### Anatomy / 観測した表現

#### 配置

- 横長画像の下に短い文字とドットがあり、右下に黒い丸端の「もっと見る」がある。

#### 形状

- 画像は丸角、ボタンは小さいカプセル形。

### 解釈（仮説）

記事の閲覧単位と次の導線が近接している。

### 応用方法

大きな画像を先に見せ、現在位置をドット列、次の導線を小さいボタンで分ける。

### 適用上の注意

ドットの操作可能性・記事の切替方法は未観測。

<a name="run-1-item-4"></a>

## Drip Festの蛍光帯と小さい端末風画像

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

要素番号 06 · Web UI

![Drip Festの蛍光帯と小さい端末風画像](assets/analysis-r01-06-drip-fest-e5.png)

[元画像](assets/desktop-scroll-004.png) の切り抜き / [Element Map 06](assets/analysis-r01-e5-map.png)

### Anatomy / 観測した表現

#### 形状

- 黄緑の横長面に、左から黒枠の小さいイラストが重なる。

#### 文字表現

- 太い黒い英字の短い名前を面の中央寄りに配置。

### 解釈（仮説）

小さい章内導線にラベルステッカーのような印象がある。

### 応用方法

補助機能を横長の共通アクセント面にし、端の小画像で内容を識別する。

### 適用上の注意

小画像の細部を操作に必須としない。

<a name="run-1-item-5"></a>

## SNSアイコンが反復する黒い帯

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

要素番号 08 · Web UI

![SNSアイコンが反復する黒い帯](assets/analysis-r01-08-footer-social-e7.png)

[元画像](assets/desktop-scroll-006.png) の切り抜き / [Element Map 08](assets/analysis-r01-e7-map.png)

### Anatomy / 観測した表現

#### 配色

- 暗い帯に灰白色の小アイコンを横に並べる。

#### 配置

- 左寄りの白いTOPボタンと中央付近のアイコン列を同じ高さの帯に置く。

### 解釈（仮説）

訴求画像から補助導線へ視線を切り替える。

### 応用方法

外部リンクのアイコンの色と視覚サイズを揃え、主要CTAとは異なる帯にまとめる。

### 適用上の注意

アイコンのみでは意味が不明な場合がある。アクセス可能な名前は別途検証。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"642d65f7-5d84-4dde-8eea-b9ef7a73c6c8"` |
| genre | `"ui"` |
| title | `"UI — ゼンレスゾーンゼロ — Home：デザイン分析"` |
| run_ids | `["aea95b36-6459-4447-a70a-d3d5ca913287","4791e1b0-469a-435d-a9a4-43063ba03052"]` |

</details>
