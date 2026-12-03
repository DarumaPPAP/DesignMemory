# Visual Design — ゼンレスゾーンゼロ — Home：デザイン分析

[ページ概要](zenless-zone-zero_home.md) / [分析Index](zenless-zone-zero_home_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体的な視覚特徴](#run-1-item-1) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [フィルム穴で区切る黒いセクション帯](#run-1-item-2) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [車の張り出しと背景の角丸枠](#run-1-item-3) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体的な視覚特徴

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

![観測画像](assets/mobile-full.png)

車両のヒーローから02〜06の番号付きセクションへ、黒い斜線・蛍光色の面・フィルム穴の反復で連続する。小画面ではダウンロードとメニューの固定表示がコンテンツと重なる。

<a name="run-1-item-2"></a>

## フィルム穴で区切る黒いセクション帯

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

要素番号 01 · 背景

![フィルム穴で区切る黒いセクション帯](assets/analysis-r01-01-film-strip-e1.png)

[元画像](assets/mobile-full.png) の切り抜き / [Element Map 01](assets/analysis-r01-e1-map.png)

### 造形・配色・質感の観測

#### 装飾

- 黒い帯に白い小矩形が一定間隔で反復し、斜めの境界へつながる。

#### 配色

- 黄緑の面と白灰の面の間に黒い帯が入る。

### 解釈（仮説）

映像メディアを連想させる装飾で次のセクションへつなぐ。

### 応用方法

反復する小さな抜き形をセクション間だけに置いて視覚的な区切りを作る。

### 適用上の注意

細かい穴の繰返しを文字の背景に使わず、小画面でノイズ化しないよう確認する。

<a name="run-1-item-3"></a>

## 車の張り出しと背景の角丸枠

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

要素番号 03 · イラスト・映像素材

![車の張り出しと背景の角丸枠](assets/analysis-r01-03-hero-cutout-e2.png)

[元画像](assets/mobile.png) の切り抜き / [Element Map 03](assets/analysis-r01-e2-map.png)

### 造形・配色・質感の観測

#### 構図

- 車の前方が写真状の背景の下辺を越えて灰色面へ伸びる。

#### 奥行き・レイヤー

- 人物と車の輪郭が背景枠をまたぐことで前景・後景の差が見える。

### 解釈（仮説）

静止画でも枠を越える構図が勢いを作る。

### 応用方法

背景の矩形と前景の輪郭を別レイヤーで作り、主役だけ外へ出す。

### 適用上の注意

小画面で主役とボタンが重なりすぎないようにする。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"3de599e4-dad6-4d2a-82ee-32acecfefecd"` |
| genre | `"visual-design"` |
| title | `"Visual Design — ゼンレスゾーンゼロ — Home：デザイン分析"` |
| run_ids | `["822e1ba8-df1f-4c9a-a4aa-655dddeaa716"]` |

</details>
