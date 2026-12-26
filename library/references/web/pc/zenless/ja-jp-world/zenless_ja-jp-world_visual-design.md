# Visual Design — ゼンレスゾーンゼロ — 設定ファイル：デザイン分析

[ページ概要](zenless_ja-jp-world.md) / [分析Index](zenless_ja-jp-world_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体的な視覚特徴](#run-3-item-1) | [Run 3](zenless_ja-jp-world_analysis_index.md#run-3) |
| [暗い表紙を貫く斜めの街路](#run-3-item-2) | [Run 3](zenless_ja-jp-world_analysis_index.md#run-3) |
| [全体的な視覚特徴](#run-2-item-1) | [Run 2](zenless_ja-jp-world_analysis_index.md#run-2) |
| [表紙を斜めに抜く細い窓](#run-2-item-2) | [Run 2](zenless_ja-jp-world_analysis_index.md#run-2) |

<a name="run-3"></a>
<a name="run-3-item-1"></a>

## 全体的な視覚特徴

[Run 3・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-3)

![観測画像](assets/desktop-full-f07d5e18780ea32e.png)

高さと明暗で決める中央の一冊。中央は高さ約545pxで左右は約375px。左右の矢印は外縁に離れ、背景の街路がぼける。

<a name="run-3-item-2"></a>

## 暗い表紙を貫く斜めの街路

[Run 3・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-3)

要素番号 03 · Web UI

![暗い表紙を貫く斜めの街路](assets/analysis-r03-03-motif-e2.png)

[元画像](assets/desktop-f46acd37d8f34c3b.png) の切り抜き / [Element Map 03](assets/analysis-r03-e2-map.png)

### 造形・配色・質感の観測

#### 構図

- 黒い表紙に白い英字、黄緑の短い和文。右上がりの複数の窓の中に街路が見える。

### 解釈（仮説）

外側のぼけた街路と内側の鮮明な断片の差で、表紙の奥に内容があると予告する。

### 応用方法

背景と同じ題材を窓の中だけ鮮明にし、タイトルには窓が重ならない面を残す。

### 適用上の注意

隣の候補を暗くしすぎると内容を予想できない。

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## 全体的な視覚特徴

[Run 2・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-2)

![観測画像](assets/desktop-full.png)

中央と左右の表紙に大きさと明暗の差を付ける。中央は大きく明るいBANGBOO、左右は小さく暗い表紙。外側に白い矢印があり、下のぼけた背景を挟んでフッターに切り替わる。

<a name="run-2-item-2"></a>

## 表紙を斜めに抜く細い窓

[Run 2・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-2)

要素番号 03 · Web UI

![表紙を斜めに抜く細い窓](assets/analysis-r02-03-motif-e2.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 03](assets/analysis-r02-e2-map.png)

### 造形・配色・質感の観測

#### 構図

- 黒い面の左上に白い大文字、その下に黄緑の和名。右上から左下へ街の絵が帯状に見える。

### 解釈（仮説）

見せる面積を絞ることで写真と題名が競合しにくい。

### 応用方法

題名の矩形を先に守り、残りを斜めに分割して絵の焦点を一つ見せる。

### 適用上の注意

左右を暗くし過ぎるとタイトルを読めない。候補名が比較に必要な場合は別欄を設ける。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"47bc1563-0848-4a79-b5e7-aff16e6ab8d7"` |
| genre | `"visual-design"` |
| title | `"Visual Design — ゼンレスゾーンゼロ — 設定ファイル：デザイン分析"` |
| run_ids | `["2c17112c-6590-4377-9baa-dc4876a636be","cfb3a0fa-0eee-4039-8736-a83f43a601ec"]` |

</details>
