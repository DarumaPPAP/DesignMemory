# Visual Design — ゼンレスゾーンゼロ — ホーム：デザイン分析

[ページ概要](zenless_ja-jp-main.md) / [分析Index](zenless_ja-jp-main_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体的な視覚特徴](#run-3-item-1) | [Run 3](zenless_ja-jp-main_analysis_index.md#run-3) |
| [車の先端が角丸の写真枠を越える](#run-3-item-2) | [Run 3](zenless_ja-jp-main_analysis_index.md#run-3) |
| [全体的な視覚特徴](#run-2-item-1) | [Run 2](zenless_ja-jp-main_analysis_index.md#run-2) |
| [車体と写真枠の段差](#run-2-item-2) | [Run 2](zenless_ja-jp-main_analysis_index.md#run-2) |

<a name="run-3"></a>
<a name="run-3-item-1"></a>

## 全体的な視覚特徴

[Run 3・根拠と観測範囲](zenless_ja-jp-main_analysis_index.md#run-3)

![観測画像](assets/desktop-full-e1be622c5e53d9a6.png)

左右を交互に使う六つの章。人物とニュースの章番号は左、映像と設定は右。幅のある斜線が見出し側から隣の絵まで連なる。

<a name="run-3-item-2"></a>

## 車の先端が角丸の写真枠を越える

[Run 3・根拠と観測範囲](zenless_ja-jp-main_analysis_index.md#run-3)

要素番号 03 · Web UI

![車の先端が角丸の写真枠を越える](assets/analysis-r03-03-motif-e2.png)

[元画像](assets/desktop-5c757875b8cb3547.png) の切り抜き / [Element Map 03](assets/analysis-r03-e2-map.png)

### 造形・配色・質感の観測

#### 構図

- 背景の街路は角丸で止まるが、白い車のバンパーとタイヤは下の白場へ出る。

### 解釈（仮説）

車の輪郭を目で追うと次の章との余白まで視線が届く。

### 応用方法

奥の景色は矩形で切り、前景の一部だけを次の余白に渡す。文字の上には出さない。

### 適用上の注意

合成像では右の章表示が反復する。実際の同時表示数は各Detailで確認する。

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## 全体的な視覚特徴

[Run 2・根拠と観測範囲](zenless_ja-jp-main_analysis_index.md#run-2)

![観測画像](assets/desktop-full.png)

車の斜線を次章のフィルム帯につなぐ。初章の車は写真の下辺を越え、右下のフィルム帯と同じ右上がりの軸を作る。02・04・06の見出しは左、03・05は右に寄る。

<a name="run-2-item-2"></a>

## 車体と写真枠の段差

[Run 2・根拠と観測範囲](zenless_ja-jp-main_analysis_index.md#run-2)

要素番号 03 · Web UI

![車体と写真枠の段差](assets/analysis-r02-03-motif-e2.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 03](assets/analysis-r02-e2-map.png)

### 造形・配色・質感の観測

#### 構図

- 後方の写真は角の丸い面で終わるが、手前の車輪とボンネットはその下の白地まで続く。

### 解釈（仮説）

写真の外に主役を一部だけ残すと画面内で前後を作れる。

### 応用方法

一枚絵を背景と前景に分け、近い端だけ枠を越えさせる。

### 適用上の注意

合成画像右端の章表示は固定部品の反復。章数は本文見出しで数える。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"b8c5bc96-d413-424e-8b61-70eb919dd9d6"` |
| genre | `"visual-design"` |
| title | `"Visual Design — ゼンレスゾーンゼロ — ホーム：デザイン分析"` |
| run_ids | `["2f77d515-2ae7-47b9-86c8-73a025d90e0e","d5c13b41-267d-4df6-8570-ea1df0851514"]` |

</details>
