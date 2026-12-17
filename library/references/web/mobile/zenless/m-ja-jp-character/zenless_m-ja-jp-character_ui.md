# UI — ゼンレスゾーンゼロ — M Ja Jp Character：デザイン分析

[ページ概要](zenless_m-ja-jp-character.md) / [分析Index](zenless_m-ja-jp-character_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [左右端の半透明な送り面](#run-1-item-1) | [Run 1](zenless_m-ja-jp-character_analysis_index.md#run-1) |
| [本文に重なる三本線の小窓](#run-1-item-2) | [Run 1](zenless_m-ja-jp-character_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 左右端の半透明な送り面

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character_analysis_index.md#run-1)

要素番号 02 · Web UI

![左右端の半透明な送り面](assets/analysis-r01-02-control-e2.png)

[元画像](assets/mobile.png) の切り抜き / [Element Map 02](assets/analysis-r01-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 画面両端の縦長の灰色面に左右の白い山形がある。

#### 表面処理

- 中央のケースと脚の上にはボタンの塗りがない。

### 解釈（仮説）

人物を挟むことで何を送る操作かを推測しやすい。

### 応用方法

端に送り面を寄せ、輪郭が広いポーズを含めて白矢印との距離を検証する。

### 適用上の注意

OSの端ジェスチャーとの干渉は実機で確かめる。

<a name="run-1-item-2"></a>

## 本文に重なる三本線の小窓

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character_analysis_index.md#run-1)

要素番号 04 · Web UI

![本文に重なる三本線の小窓](assets/analysis-r01-04-persistent-e3.png)

[元画像](assets/mobile-scroll-001.png) の切り抜き / [Element Map 04](assets/analysis-r01-e3-map.png)

![本文に重なる三本線の小窓](assets/analysis-r01-04-persistent-e4.png)

[元画像](assets/mobile-scroll-002.png) の切り抜き / [Element Map 04](assets/analysis-r01-e4-map.png)

### Anatomy / 観測した表現

#### 形状

- 黒い角丸の四角に白い縁と横棒が三本。

#### 配色

- 文字や絵が背面に来ても白い外周と黒い内側が残る。

### 解釈（仮説）

異なる背景の上でも操作部の輪郭が位置の目印になる。

### 応用方法

本文の背景色を変えた複数のスクロール位置で輪郭を点検する。

### 適用上の注意

本文の行末やボタンとの重なりは複数の位置で確かめる。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"f92c8ff1-661c-47a7-971b-d70e0c6a73ae"` |
| genre | `"ui"` |
| title | `"UI — ゼンレスゾーンゼロ — M Ja Jp Character：デザイン分析"` |
| run_ids | `["99e7214b-d6c6-40aa-a349-2a6850b5ccd4"]` |

</details>
