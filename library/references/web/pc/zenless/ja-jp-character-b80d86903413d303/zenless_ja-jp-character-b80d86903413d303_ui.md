# UI — ゼンレスゾーンゼロ — スターライト・ビリー：デザイン分析

[ページ概要](zenless_ja-jp-character-b80d86903413d303.md) / [デザイン分析一覧](zenless_ja-jp-character-b80d86903413d303_analysis_index.md)

<a name="overview"></a>

## 概要

![列の端を知らせる右矢印](assets/analysis-r02-e2-map.png)

**02 · 列の端を知らせる右矢印**　三枚の候補の左端に赤い選択縁があり、右外側に山形が一つある。

| 分析対象 | 観測資料 |
|---|---|
| [列の端を知らせる右矢印](#run-2-item-1) | [静止画（2026-12-17）](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2) |
| [黒い細帯の中の現在地と配信先](#run-2-item-2) | [静止画（2026-12-17）](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2) |
| [人物を動かさず候補だけを送る片側矢印](#run-1-item-1) | [操作動画（2026-12-17）](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-1) |

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## 列の端を知らせる右矢印

[分析の根拠と確認範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2)

要素番号 02 · Web UI

![列の端を知らせる右矢印](assets/analysis-r02-02-control-e2.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 02](assets/analysis-r02-e2-map.png)

### Anatomy / 観測した表現

[形状の観測と位置を確認](#overview)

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

[分析の根拠と確認範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2)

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

[分析の根拠と確認範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-1)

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
| run_ids | `["ec78f5c3-751f-4f96-ace4-db8564630ddf","e4de7230-faaf-4174-9cf5-101481e367dc"]` |

</details>
