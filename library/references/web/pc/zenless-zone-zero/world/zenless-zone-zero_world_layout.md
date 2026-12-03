# Layout — ゼンレスゾーンゼロ — 設定ファイル：デザイン分析

[ページ概要](zenless-zone-zero_world.md) / [分析Index](zenless-zone-zero_world_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — desktop-full.png](#run-1-item-1) | [Run 1](zenless-zone-zero_world_analysis_index.md#run-1) |
| [全体構成 — desktop.png](#run-1-item-2) | [Run 1](zenless-zone-zero_world_analysis_index.md#run-1) |
| [desktop-full：主要領域の関係](#run-1-item-3) | [Run 1](zenless-zone-zero_world_analysis_index.md#run-1) |
| [desktop：主要領域の関係](#run-1-item-4) | [Run 1](zenless-zone-zero_world_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体構成 — desktop-full.png

[Run 1・根拠と観測範囲](zenless-zone-zero_world_analysis_index.md#run-1)

[元画像](assets/desktop-full.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | ぼかされた街の背景 | 背景 |
| 02 | 設定ファイル05 | 見出し |
| 03 | 左右の暗いカード断片 | コンテンツ |
| 04 | 中央BANGBOOカード | コンテンツ |
| 05 | SNS・権利表記フッター | ナビゲーション |
| 06 | 黒い横長ヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 背景の上に章見出しとカード群を置き、中央の大きいカードを主役にする。下は黒地のフッターに切り替わる。（01. ぼかされた街の背景 / 02. 設定ファイル05 / 03. 左右の暗いカード断片 / 04. 中央BANGBOOカード / 05. SNS・権利表記フッター / 06. 黒い横長ヘッダー）
- **レイヤー・重なり：** 中央カードの高さ・明るさが左右カードより目立ち、背景にはぼかしと暗い斜面がある。（01. ぼかされた街の背景 / 02. 設定ファイル05 / 03. 左右の暗いカード断片 / 04. 中央BANGBOOカード / 05. SNS・権利表記フッター / 06. 黒い横長ヘッダー）

### 解釈（仮説）

背景は世界観を伝えつつ、文字を持つ黒いカードの読みやすさを優先する階層と考えられる。

### 応用方法

背景の細部を弱め、中央の黒い面・見出し・斜め画像帯に視線を集約する。

### 適用上の注意

カード遷移・ぼかしの実装方法・他カードの全内容は未確認。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-2"></a>

## 全体構成 — desktop.png

[Run 1・根拠と観測範囲](zenless-zone-zero_world_analysis_index.md#run-1)

[元画像](assets/desktop.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e2-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 街の背景 | 背景 |
| 02 | 左右のカード | コンテンツ |
| 03 | 中央カード | コンテンツ |
| 04 | 章見出し | 見出し |
| 05 | 黒い横長ヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 中央の黒いBANGBOOカードに対して左右のカードが小さく暗い。（01. 街の背景 / 02. 左右のカード / 03. 中央カード / 04. 章見出し / 05. 黒い横長ヘッダー）
- **視覚的階層：** 中央だけ大きく、白いタイトルと斜めの画像帯が強い。隣は黒い面積が多く読ませ方が異なる。（01. 街の背景 / 02. 左右のカード / 03. 中央カード / 04. 章見出し / 05. 黒い横長ヘッダー）

### 解釈（仮説）

サイズと明暗差で現在の注目対象を示すと解釈できる。

### 応用方法

カードの外形を統一しつつ、中央カードのみ大きさと明度を強める。

### 適用上の注意

選択状態やスライド操作・実際のZ順は静止画から断定しない。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-3"></a>

## desktop-full：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_world_analysis_index.md#run-1)

[01. ぼかされた街の背景](assets/desktop-full.png) / [02. 設定ファイル05](assets/desktop-full.png) / [03. 左右の暗いカード断片](assets/desktop-full.png) / [04. 中央BANGBOOカード](assets/desktop-full.png)

### 領域間の関係

中央カードの高さ・明るさが左右カードより目立ち、背景にはぼかしと暗い斜面がある。

### 解釈（仮説）

背景は世界観を伝えつつ、文字を持つ黒いカードの読みやすさを優先する階層と考えられる。

### 応用方法

背景の細部を弱め、中央の黒い面・見出し・斜め画像帯に視線を集約する。

### 適用上の注意

カード遷移・ぼかしの実装方法・他カードの全内容は未確認。

関連する個別要素：暗い斜面と設定ファイル05

<a name="run-1-item-4"></a>

## desktop：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_world_analysis_index.md#run-1)

[01. 街の背景](assets/desktop.png) / [02. 左右のカード](assets/desktop.png) / [03. 中央カード](assets/desktop.png) / [04. 章見出し](assets/desktop.png)

### 領域間の関係

中央だけ大きく、白いタイトルと斜めの画像帯が強い。隣は黒い面積が多く読ませ方が異なる。

### 解釈（仮説）

サイズと明暗差で現在の注目対象を示すと解釈できる。

### 応用方法

カードの外形を統一しつつ、中央カードのみ大きさと明度を強める。

### 適用上の注意

選択状態やスライド操作・実際のZ順は静止画から断定しない。

関連する個別要素：斜め画像帯のBANGBOOカード / 街のぼかし背景

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"08888a6d-50c7-4e77-9e83-e3a786dadafe"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — 設定ファイル：デザイン分析"` |
| run_ids | `["baf34539-85eb-4431-857b-c7b80f782b1e"]` |

</details>
