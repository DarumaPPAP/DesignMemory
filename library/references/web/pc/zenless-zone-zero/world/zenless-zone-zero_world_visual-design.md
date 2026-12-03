# Visual Design — ゼンレスゾーンゼロ — 設定ファイル：デザイン分析

[ページ概要](zenless-zone-zero_world.md) / [分析Index](zenless-zone-zero_world_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体的な視覚特徴](#run-1-item-1) | [Run 1](zenless-zone-zero_world_analysis_index.md#run-1) |
| [暗い斜面と設定ファイル05](#run-1-item-2) | [Run 1](zenless-zone-zero_world_analysis_index.md#run-1) |
| [街のぼかし背景](#run-1-item-3) | [Run 1](zenless-zone-zero_world_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体的な視覚特徴

[Run 1・根拠と観測範囲](zenless-zone-zero_world_analysis_index.md#run-1)

![観測画像](assets/desktop-full.png)

黒い斜面と蛍光の05、街をぼかした背景、斜めに切り抜いた画像を持つ黒いカード群。中央のBANGBOOカードは隣より大きく明るく、背景との差が明確。

<a name="run-1-item-2"></a>

## 暗い斜面と設定ファイル05

[Run 1・根拠と観測範囲](zenless-zone-zero_world_analysis_index.md#run-1)

要素番号 01 · 全体構成

![暗い斜面と設定ファイル05](assets/analysis-r01-01-chapter-05-e1.png)

[元画像](assets/desktop-full.png) の切り抜き / [Element Map 01](assets/analysis-r01-e1-map.png)

### 造形・配色・質感の観測

#### 形状

- 黒い大きな斜面に蛍光色の番号面が重なる。

#### 奥行き・レイヤー

- 背景はボケた街並みで、見出しの黒い面は前景にある。

### 解釈（仮説）

街の案内標識と資料ファイルが混ざる印象。

### 応用方法

章ラベルの強い形を背景のトーンから分離して固定する。

### 適用上の注意

背景の情報量が大きい場合は文字の明暗差を確保する。

<a name="run-1-item-3"></a>

## 街のぼかし背景

[Run 1・根拠と観測範囲](zenless-zone-zero_world_analysis_index.md#run-1)

要素番号 03 · 背景

![街のぼかし背景](assets/analysis-r01-03-blurred-background-e2.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 03](assets/analysis-r01-e2-map.png)

### 造形・配色・質感の観測

#### 奥行き・レイヤー

- 背景の街並みは輪郭がぼやけ、前景カードは輪郭と文字が明瞭。

#### 配色

- 背景は青灰・黄系の色が広く混ざり、黒いカードの色面と対照になる。

### 解釈（仮説）

前景と背景の情報密度に差があり、中央に視線を誘導しやすいと考えられる。

### 応用方法

カードの背後のイラストだけ細部を弱め、前景の輪郭を保つ。

### 適用上の注意

実際のぼかし処理や動的な深度表現は未観測。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"08888a6d-50c7-4e77-9e83-e3a786dadafe"` |
| genre | `"visual-design"` |
| title | `"Visual Design — ゼンレスゾーンゼロ — 設定ファイル：デザイン分析"` |
| run_ids | `["baf34539-85eb-4431-857b-c7b80f782b1e"]` |

</details>
