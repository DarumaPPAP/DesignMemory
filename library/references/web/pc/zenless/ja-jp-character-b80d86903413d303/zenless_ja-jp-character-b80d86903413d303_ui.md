# UI — ゼンレスゾーンゼロ — スターライト・ビリー：デザイン分析

[ページ概要](zenless_ja-jp-character-b80d86903413d303.md) / [分析Index](zenless_ja-jp-character-b80d86903413d303_analysis_index.md)

## 概要

静止画または録画の観測に基づく。録画の時間は先頭動画フレーム基準。

| 分析対象 | 根拠 |
|---|---|
| [顔列の送り始めに戻り矢印が現れる](#run-4-item-1) | [Run 4](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-4) |
| [列末だけに見える送り矢印](#run-3-item-1) | [Run 3](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-3) |
| [黒い細帯の中の現在地と配信先](#run-3-item-2) | [Run 3](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-3) |
| [列の端を知らせる右矢印](#run-2-item-1) | [Run 2](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2) |
| [黒い細帯の中の現在地と配信先](#run-2-item-2) | [Run 2](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2) |
| [人物を動かさず候補だけを送る片側矢印](#run-1-item-1) | [Run 1](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-1) |

<a name="run-4"></a>
<a name="run-4-item-1"></a>

## 顔列の送り始めに戻り矢印が現れる

[Run 4・根拠と観測範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-4)

[元動画](assets/analysis-r04-recording.mp4) · desktop · 5267 ms

連続再生確認済み。

遷移元URL：https://zenless.hoyoverse.com/ja-jp/character?id=163293

録画終了時URL：https://zenless.hoyoverse.com/ja-jp/character?id=163293

### 発火条件・操作記録

2422 ms · click / .cha-pagination-arrow-right · recorded-log

### 時系列観測（動画先頭フレーム基準）

観測区間：0–5233 ms（差 5233 ms。実装Durationではない）

#### 0 ms / frame 0

![顔列の送り始めに戻り矢印が現れる](assets/analysis-r04-frame-0000.png)

赤い枠のビリーが左端。矢印は右だけ。

#### 3050 ms / frame 183

![顔列の送り始めに戻り矢印が現れる](assets/analysis-r04-frame-0183.png)

赤枠の右半分が左に残るうちに左矢印が現れ、右から桃色の髪が入る。

#### 3233 ms / frame 194

![顔列の送り始めに戻り矢印が現れる](assets/analysis-r04-frame-0194.png)

赤枠はほぼ見えず、三枚目に白髪の顔。

#### 5233 ms / frame 314

![顔列の送り始めに戻り矢印が現れる](assets/analysis-r04-frame-0314.png)

三枚は暗いまま。上のビリーと氏名は変わらず左矢印が残る。

### 解釈（仮説）

選択枠が画面を出る途中で戻る方向が分かる。大判が固定されるため次の三枚を見ても人物を選び直したようには見えにくい。

### 応用方法

横送りでは選択を維持したまま、元の候補が切れる時点で復帰方向を示す。

### 適用上の注意

選択結果を別の場所で常に読める場合に使う。大判まで隠すと暗い三枚のどれが現在値か判断しにくい。

<a name="run-3"></a>
<a name="run-3-item-1"></a>

## 列末だけに見える送り矢印

[Run 3・根拠と観測範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-3)

要素番号 02 · Web UI

![列末だけに見える送り矢印](assets/analysis-r03-02-control-e2.png)

[元画像](assets/desktop-682bb312ba5fd451.png) の切り抜き / [Element Map 02](assets/analysis-r03-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 三つの顔のうち左端が明るく、右端の外に黒い山形が一つある。

#### 表面処理

- 白地に単独の黒い矢印と暗い候補枠。

### 解釈（仮説）

顔を選ぶ領域と候補を送る領域を分け、列の外にも人物がいることを伝える。

### 応用方法

横送りの印を顔枠に重ねず、列の延長上に置く。

### 適用上の注意

選択画像と送り操作が同じ枠では、人物変更と候補移動を取り違える。

<a name="run-3-item-2"></a>

## 黒い細帯の中の現在地と配信先

[Run 3・根拠と観測範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-3)

要素番号 04 · Web UI

![黒い細帯の中の現在地と配信先](assets/analysis-r03-04-persistent-e3.png)

[元画像](assets/desktop-scroll-001-ec7d7ca5647f33c7.png) の切り抜き / [Element Map 04](assets/analysis-r03-e3-map.png)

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

## 列の端を知らせる右矢印

[Run 2・根拠と観測範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2)

要素番号 02 · Web UI

![列の端を知らせる右矢印](assets/analysis-r02-02-control-e2.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 02](assets/analysis-r02-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 三枚の候補の左端に赤い選択縁があり、右外側に山形が一つある。

#### 表面処理

- 細い縁に対して矢印は太い黒の塗りで独立している。

### 解釈（仮説）

選択位置とさらに探せる方向を別の記号で読める。

### 応用方法

送りは枠外へ出し、選択中の面に送り記号を重ねない。

### 適用上の注意

矢印を外側へ出す幅を確保し、進行方向が反転する言語でも確認する。

<a name="run-2-item-2"></a>

## 黒い細帯の中の現在地と配信先

[Run 2・根拠と観測範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2)

要素番号 04 · Web UI

![黒い細帯の中の現在地と配信先](assets/analysis-r02-04-persistent-e3.png)

[元画像](assets/desktop-scroll-001.png) の切り抜き / [Element Map 04](assets/analysis-r02-e3-map.png)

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

## 人物を動かさず候補だけを送る片側矢印

[Run 1・根拠と観測範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-1)

[元動画](assets/analysis-r01-recording.mp4) · desktop · 5833 ms

連続再生確認済み。

遷移元URL：https://zenless.hoyoverse.com/ja-jp/character?id=163293

録画終了時URL：https://zenless.hoyoverse.com/ja-jp/character?id=163293

### 発火条件・操作記録

未記録。因果関係は断定しない。

### 時系列観測（動画先頭フレーム基準）

観測区間：2000–4983 ms（差 2983 ms。実装Durationではない）

#### 2000 ms / frame 120

![人物を動かさず候補だけを送る片側矢印](assets/analysis-r01-frame-0120.png)

左のビリーの小窓だけ明るく、右に矢印。

#### 2683 ms / frame 161

![人物を動かさず候補だけを送る片側矢印](assets/analysis-r01-frame-0161.png)

大きな肖像と名前は上の位置を維持。

#### 2833 ms / frame 170

![人物を動かさず候補だけを送る片側矢印](assets/analysis-r01-frame-0170.png)

右矢印と選択枠がまだ見える。

#### 3200 ms / frame 192

![人物を動かさず候補だけを送る片側矢印](assets/analysis-r01-frame-0192.png)

左に戻り矢印が現れ、右端の小窓には白髪の顔。大きな名前はビリーのまま。

#### 4983 ms / frame 299

![人物を動かさず候補だけを送る片側矢印](assets/analysis-r01-frame-0299.png)

小窓3枚は暗いまま。右矢印はなく、赤い章色も維持される。

### 解釈（仮説）

候補の表示範囲と確定内容を分離している。上の肖像が残ることで、送り操作だけで人物が変わったという誤解を抑えられる。

### 応用方法

スキン選択では候補のページ移動でプレビューを更新せず、選んだときだけ大きな像を変える。端では移動可能な側に矢印を残す。

### 適用上の注意

選択枠が画面外へ出た後も現選択名は必ず残す。170〜192の間に起きた位置変化から移動曲線は決められない。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"4c3cb172-c307-4a29-a146-129ea33b92ab"` |
| genre | `"ui"` |
| title | `"UI — ゼンレスゾーンゼロ — スターライト・ビリー：デザイン分析"` |
| run_ids | `["f33021a5-5a9a-4a56-ab9e-f49195b96002","8f10c21c-4a02-42fc-b356-84236fa10f7b","ec78f5c3-751f-4f96-ace4-db8564630ddf","e4de7230-faaf-4174-9cf5-101481e367dc"]` |

</details>
