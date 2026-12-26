# UI — ゼンレスゾーンゼロ — ニコ・デマラ：デザイン分析

[ページ概要](zenless_ja-jp-character.md) / [分析Index](zenless_ja-jp-character_analysis_index.md)

## 概要

静止画または録画の観測に基づく。録画の時間は先頭動画フレーム基準。

| 分析対象 | 根拠 |
|---|---|
| [所属一覧への往復で選択の手掛かりを持ち替える](#run-4-item-1) | [Run 4](zenless_ja-jp-character_analysis_index.md#run-4) |
| [中央の顔だけ明るい三連窓](#run-3-item-1) | [Run 3](zenless_ja-jp-character_analysis_index.md#run-3) |
| [黒い細帯の中の現在地と配信先](#run-3-item-2) | [Run 3](zenless_ja-jp-character_analysis_index.md#run-3) |
| [ニコを示す中央の斜め窓](#run-2-item-1) | [Run 2](zenless_ja-jp-character_analysis_index.md#run-2) |
| [黒い細帯の中の現在地と配信先](#run-2-item-2) | [Run 2](zenless_ja-jp-character_analysis_index.md#run-2) |
| [陣営の縦列を一覧に広げ、ニコへ戻す](#run-1-item-1) | [Run 1](zenless_ja-jp-character_analysis_index.md#run-1) |

<a name="run-4"></a>
<a name="run-4-item-1"></a>

## 所属一覧への往復で選択の手掛かりを持ち替える

[Run 4・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-4)

[元動画](assets/analysis-r04-recording.mp4) · desktop · 7283 ms

連続再生確認済み。

遷移元URL：https://zenless.hoyoverse.com/ja-jp/character?id=102183

録画終了時URL：https://zenless.hoyoverse.com/ja-jp/character?id=102183

### 発火条件・操作記録

2454 ms · click / 陣営一覧 · recorded-log

### 時系列観測（動画先頭フレーム基準）

観測区間：0–7250 ms（差 7250 ms。実装Durationではない）

#### 0 ms / frame 0

![所属一覧への往復で選択の手掛かりを持ち替える](assets/analysis-r04-frame-0000.png)

ニコと中央の明るい顔、右端に陣営の縦列。

#### 3417 ms / frame 205

![所属一覧への往復で選択の手掛かりを持ち替える](assets/analysis-r04-frame-0205.png)

右列が退き、右端に戻る札が残る。

#### 3700 ms / frame 222

![所属一覧への往復で選択の手掛かりを持ち替える](assets/analysis-r04-frame-0222.png)

暗い四列の上に黄緑枠が浮かぶ。

#### 4300 ms / frame 258

![所属一覧への往復で選択の手掛かりを持ち替える](assets/analysis-r04-frame-0258.png)

三段目右端の紋章に枠。下に続く段も見える。

#### 5000 ms / frame 300

![所属一覧への往復で選択の手掛かりを持ち替える](assets/analysis-r04-frame-0300.png)

枠と戻る札が同じ右側にある。

#### 5250 ms / frame 315

![所属一覧への往復で選択の手掛かりを持ち替える](assets/analysis-r04-frame-0315.png)

ニコと右列が再び見える。

#### 7250 ms / frame 435

![所属一覧への往復で選択の手掛かりを持ち替える](assets/analysis-r04-frame-0435.png)

中央の顔と桃色の札が冒頭と同じ位置に残る。

### 解釈（仮説）

人物と陣営では選択を示す形が顔の明るさから紋章の枠に変わる。右端に復帰口を残すので、全体を見渡した後で戻る場所を探し直さずに済む。

### 応用方法

階層を一時的に広げる一覧では、現在の親を囲い、開いた辺と同じ辺に閉じる操作を置く。

### 適用上の注意

今回は別所属の決定を伴わない往復。別の所属へ切り替えた後の選択維持は未確認。

<a name="run-3"></a>
<a name="run-3-item-1"></a>

## 中央の顔だけ明るい三連窓

[Run 3・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-3)

要素番号 02 · Web UI

![中央の顔だけ明るい三連窓](assets/analysis-r03-02-control-e2.png)

[元画像](assets/desktop-6e26d951ae875eeb.png) の切り抜き / [Element Map 02](assets/analysis-r03-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 右下に同形の傾いた三枚。中央だけピンクの髪と目が明るく、両隣は暗い。

#### 表面処理

- 輪郭を黒で揃え、内部の露光差を使う。

### 解釈（仮説）

候補を消さずに大判との対応を顔で照合できる。

### 応用方法

選択中だけ原色を保ち、他候補にも顔の輪郭を残す。

### 適用上の注意

暗い絵同士では境界線やマークを併用する。

<a name="run-3-item-2"></a>

## 黒い細帯の中の現在地と配信先

[Run 3・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-3)

要素番号 04 · Web UI

![黒い細帯の中の現在地と配信先](assets/analysis-r03-04-persistent-e3.png)

[元画像](assets/desktop-scroll-001-98035af07312d65a.png) の切り抜き / [Element Map 04](assets/analysis-r03-e3-map.png)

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

## ニコを示す中央の斜め窓

[Run 2・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-2)

要素番号 02 · Web UI

![ニコを示す中央の斜め窓](assets/analysis-r02-02-control-e2.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 02](assets/analysis-r02-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 平行四辺形の小窓が三枚。中央だけ顔が明るくピンクの縁がある。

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

[Run 2・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-2)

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

[Run 1・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-1)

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
| run_ids | `["7d4c4aca-c1f5-4b53-a3f5-5cc79c31dcde","4c56a6ea-0b65-4f5a-a86f-4f5b2b679a47","38b314a4-a132-46c7-9590-e62f06ac00e7","12a45d60-d04f-4b5c-a5fa-0ff4063d75d3"]` |

</details>
