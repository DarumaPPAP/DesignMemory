# UI — ゼンレスゾーンゼロ — 設定ファイル：デザイン分析

[ページ概要](zenless_ja-jp-world.md) / [分析Index](zenless_ja-jp-world_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [画面端の白い矢印](#run-3-item-1) | [Run 3](zenless_ja-jp-world_analysis_index.md#run-3) |
| [黒い細帯の中の現在地と配信先](#run-3-item-2) | [Run 3](zenless_ja-jp-world_analysis_index.md#run-3) |
| [背景から独立した左右の送り](#run-2-item-1) | [Run 2](zenless_ja-jp-world_analysis_index.md#run-2) |
| [黒い細帯の中の現在地と配信先](#run-2-item-2) | [Run 2](zenless_ja-jp-world_analysis_index.md#run-2) |

<a name="run-3"></a>
<a name="run-3-item-1"></a>

## 画面端の白い矢印

[Run 3・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-3)

要素番号 02 · Web UI

![画面端の白い矢印](assets/analysis-r03-02-control-e2.png)

[元画像](assets/desktop-f46acd37d8f34c3b.png) の切り抜き / [Element Map 02](assets/analysis-r03-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 白い右矢印を黒いカプセル形が囲い、中央の表紙と高さがほぼ揃う。

#### 表面処理

- 細い白の輪郭がぼけた街路に重なる。

### 解釈（仮説）

細部の多い背景でも送る方向を輪郭から拾える。

### 応用方法

絵に矢印を直接載せず無彩色の小面積を敷く。

### 適用上の注意

左右の操作点が遠いため短い反復操作には移動距離の確認が必要。

<a name="run-3-item-2"></a>

## 黒い細帯の中の現在地と配信先

[Run 3・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-3)

要素番号 04 · Web UI

![黒い細帯の中の現在地と配信先](assets/analysis-r03-04-persistent-e3.png)

[元画像](assets/desktop-scroll-001-0ce42b4534d142ae.png) の切り抜き / [Element Map 04](assets/analysis-r03-e3-map.png)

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

## 背景から独立した左右の送り

[Run 2・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-2)

要素番号 02 · Web UI

![背景から独立した左右の送り](assets/analysis-r02-02-control-e2.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 02](assets/analysis-r02-e2-map.png)

### Anatomy / 観測した表現

#### 形状

- 左右の端に黒い丸端の面と白い矢印がある。中央には表紙がある。

#### 表面処理

- 左右の矢印が表紙の斜線より太く、背景のぼけと対照を作る。

### 解釈（仮説）

送り先と操作位置を区別できる。

### 応用方法

背景の色が変わる場所でも矢印の直下に無彩色の面を保つ。

### 適用上の注意

外周に十分な余白を取り、カードのクリック領域と重ねない。

<a name="run-2-item-2"></a>

## 黒い細帯の中の現在地と配信先

[Run 2・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-2)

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

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"47bc1563-0848-4a79-b5e7-aff16e6ab8d7"` |
| genre | `"ui"` |
| title | `"UI — ゼンレスゾーンゼロ — 設定ファイル：デザイン分析"` |
| run_ids | `["2c17112c-6590-4377-9baa-dc4876a636be","cfb3a0fa-0eee-4039-8736-a83f43a601ec"]` |

</details>
