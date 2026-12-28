# UI — ゼンレスゾーンゼロ — ニコ・デマラ：デザイン分析

[ページ概要](zenless_ja-jp-character.md) / [デザイン分析一覧](zenless_ja-jp-character_analysis_index.md)

<a name="overview"></a>

## 概要

![ニコを示す中央の斜め窓](assets/analysis-r02-e2-map.png)

**02 · ニコを示す中央の斜め窓**　平行四辺形の小窓が三枚。中央だけ顔が明るくピンクの縁がある。

| 分析対象 | 観測資料 |
|---|---|
| [ニコを示す中央の斜め窓](#run-2-item-1) | [静止画（2026-12-17）](zenless_ja-jp-character_analysis_index.md#run-2) |
| [黒い細帯の中の現在地と配信先](#run-2-item-2) | [静止画（2026-12-17）](zenless_ja-jp-character_analysis_index.md#run-2) |
| [陣営の縦列を一覧に広げ、ニコへ戻す](#run-1-item-1) | [操作動画（2026-12-17）](zenless_ja-jp-character_analysis_index.md#run-1) |

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## ニコを示す中央の斜め窓

[分析の根拠と確認範囲](zenless_ja-jp-character_analysis_index.md#run-2)

要素番号 02 · Web UI

![ニコを示す中央の斜め窓](assets/analysis-r02-02-control-e2.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 02](assets/analysis-r02-e2-map.png)

### Anatomy / 観測した表現

[形状の観測と位置を確認](#overview)

#### 表面処理

- 隣の像は暗く、列の左に黒い山形がある。

### 解釈（仮説）

視線を大きな立ち絵から同じ色の小窓へ戻せる。

### 応用方法

顔の中心を切り出し範囲内に保ち、選択時は縁と明度を同時に変える。

### 適用上の注意

小さい表示で隣の人物を判別できる明るさを残す。

<a name="run-2-item-2"></a>

## 黒い細帯の中の現在地と配信先

[分析の根拠と確認範囲](zenless_ja-jp-character_analysis_index.md#run-2)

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

## 陣営の縦列を一覧に広げ、ニコへ戻す

[分析の根拠と確認範囲](zenless_ja-jp-character_analysis_index.md#run-1)

[元動画](assets/analysis-r01-recording.mp4) · desktop · 8000 ms

連続再生確認済み。

遷移元URL：https://zenless.hoyoverse.com/ja-jp/character?id=102183

録画終了時URL：https://zenless.hoyoverse.com/ja-jp/character?id=102183

### 発火条件・操作記録

未記録。因果関係は断定しない。

### 時系列観測（動画先頭フレーム基準）

観測区間：2000–7017 ms（差 5017 ms。実装Durationではない）

#### 2000 ms / frame 120

![陣営の縦列を一覧に広げ、ニコへ戻す](assets/analysis-r01-frame-0120.png)

肖像、説明、中央が明るい候補列と右の陣営列が並ぶ。

#### 2883 ms / frame 173

![陣営の縦列を一覧に広げ、ニコへ戻す](assets/analysis-r01-frame-0173.png)

下端の陣営一覧ボタンまで見える。

#### 3500 ms / frame 210

![陣営の縦列を一覧に広げ、ニコへ戻す](assets/analysis-r01-frame-0210.png)

薄く見える肖像の上に4列の紋章が重なり、右端に戻るが現れる。

#### 4767 ms / frame 286

![陣営の縦列を一覧に広げ、ニコへ戻す](assets/analysis-r01-frame-0286.png)

人物が隠れ、暗い格子の3行目右端に黄緑の枠。

#### 5167 ms / frame 310

![陣営の縦列を一覧に広げ、ニコへ戻す](assets/analysis-r01-frame-0310.png)

肖像と下の候補が戻り、右の陣営列は細い縁だけ見える。

#### 7017 ms / frame 421

![陣営の縦列を一覧に広げ、ニコへ戻す](assets/analysis-r01-frame-0421.png)

右列のウサギの紋章と下のニコの枠が復帰。

### 解釈（仮説）

詳細から索引への切替を同じ画面内で見せると、戻った先を選択枠と肖像の二つで照合できる。格子の強調枠だけで現在の所属とは判定できない。

### 応用方法

装備図鑑で縦の系統リストを全幅の紋章一覧に切り替える。復帰時には選択アイテムと候補位置を保持し、戻る操作を一覧の端に残す。

### 適用上の注意

ホバーと選択を色だけで兼用すると誤読しやすい。選択済みには別の印を添え、行数が増えた場合も復帰手段を見失わせない。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"cfa02c53-4d36-4059-808f-fa4fc0469b95"` |
| genre | `"ui"` |
| title | `"UI — ゼンレスゾーンゼロ — ニコ・デマラ：デザイン分析"` |
| run_ids | `["38b314a4-a132-46c7-9590-e62f06ac00e7","12a45d60-d04f-4b5c-a5fa-0ff4063d75d3"]` |

</details>
