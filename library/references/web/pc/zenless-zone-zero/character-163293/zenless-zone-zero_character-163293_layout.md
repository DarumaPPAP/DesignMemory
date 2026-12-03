# Layout — ゼンレスゾーンゼロ — スターライト・ビリー：デザイン分析

[ページ概要](zenless-zone-zero_character-163293.md) / [分析Index](zenless-zone-zero_character-163293_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — desktop-full.png](#run-1-item-1) | [Run 1](zenless-zone-zero_character-163293_analysis_index.md#run-1) |
| [全体構成 — desktop.png](#run-1-item-2) | [Run 1](zenless-zone-zero_character-163293_analysis_index.md#run-1) |
| [desktop-full：主要領域の関係](#run-1-item-3) | [Run 1](zenless-zone-zero_character-163293_analysis_index.md#run-1) |
| [desktop：主要領域の関係](#run-1-item-4) | [Run 1](zenless-zone-zero_character-163293_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体構成 — desktop-full.png

[Run 1・根拠と観測範囲](zenless-zone-zero_character-163293_analysis_index.md#run-1)

[元画像](assets/desktop-full.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 明灰と黒斜面の背景 | 背景 |
| 02 | 章番号02 | 見出し |
| 03 | スターライト・ビリーの全身 | コンテンツ |
| 04 | 名前・CV・プロフィール | コンテンツ |
| 05 | 斜めのキャラクター選択列 | ナビゲーション |
| 06 | 右の縦並び陣営カード | ナビゲーション |
| 07 | SNS・権利表記フッター | ナビゲーション |
| 08 | 黒い横長ヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 人物を左、名前と文章を右、選択列を右下、陣営のカードを右端に置いた構成。（01. 明灰と黒斜面の背景 / 02. 章番号02 / 03. スターライト・ビリーの全身 / 04. 名前・CV・プロフィール / 05. 斜めのキャラクター選択列 / 06. 右の縦並び陣営カード / 07. SNS・権利表記フッター / 08. 黒い横長ヘッダー）
- **重心・バランス：** 人物の縦長シルエットと右側の余白を持つ文章面が並び、右端に細い陣営ナビを置く。（01. 明灰と黒斜面の背景 / 02. 章番号02 / 03. スターライト・ビリーの全身 / 04. 名前・CV・プロフィール / 05. 斜めのキャラクター選択列 / 06. 右の縦並び陣営カード / 07. SNS・権利表記フッター / 08. 黒い横長ヘッダー）

### 解釈（仮説）

大きい人物画を主役とし、プロフィールと他キャラクターへの導線を周辺にまとめていると考えられる。

### 応用方法

人物とテキストを別のまとまりとして設計し、識別色は角・番号・選択枠など限定箇所へ置く。

### 適用上の注意

人物の立体モデル、実際のスクロール・キャラクター切替は未観測。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-2"></a>

## 全体構成 — desktop.png

[Run 1・根拠と観測範囲](zenless-zone-zero_character-163293_analysis_index.md#run-1)

[元画像](assets/desktop.png)

[Layout Map](assets/analysis-r01-e2-layout-map.png) / [Wireframe](assets/analysis-r01-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 白灰背景と斜面 | 背景 |
| 02 | スターライト・ビリーの全身 | コンテンツ |
| 03 | 名前とCV・プロフィール | コンテンツ |
| 04 | 色付き章番号02 | 見出し |
| 05 | 右側の陣営ナビ | ナビゲーション |
| 06 | 黒い横長ヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 全身画が左を大きく占め、名前とCV・プロフィールは右の明灰面に置かれる。（01. 白灰背景と斜面 / 02. スターライト・ビリーの全身 / 03. 名前とCV・プロフィール / 04. 色付き章番号02 / 05. 右側の陣営ナビ / 06. 黒い横長ヘッダー）
- **視覚的階層：** 人物のシルエットを灰色地から分離し、名前は黒く太い文字、説明は細く淡い文字。章番号の赤橙色が人物情報と背景を区切る。（01. 白灰背景と斜面 / 02. スターライト・ビリーの全身 / 03. 名前とCV・プロフィール / 04. 色付き章番号02 / 05. 右側の陣営ナビ / 06. 黒い横長ヘッダー）

### 解釈（仮説）

人物の造形をまず見せ、情報の優先度を文字のウェイトとサイズで示す構成と考えられる。

### 応用方法

立ち絵を先行して見せ、名前・役割・文章のコントラスト階層を変える。

### 適用上の注意

名前・CV・説明の正確なフォントや読み上げ・音声操作は未観測。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-3"></a>

## desktop-full：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_character-163293_analysis_index.md#run-1)

[01. 明灰と黒斜面の背景](assets/desktop-full.png) / [02. 章番号02](assets/desktop-full.png) / [03. スターライト・ビリーの全身](assets/desktop-full.png) / [04. 名前・CV・プロフィール](assets/desktop-full.png) / [05. 斜めのキャラクター選択列](assets/desktop-full.png) / [06. 右の縦並び陣営カード](assets/desktop-full.png)

観測・解釈・応用・制約は「全体構成 — desktop-full.png」の同一記述を参照。

関連する個別要素：斜めに傾いた選択サムネイル列

<a name="run-1-item-4"></a>

## desktop：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_character-163293_analysis_index.md#run-1)

[01. 白灰背景と斜面](assets/desktop.png) / [02. スターライト・ビリーの全身](assets/desktop.png) / [03. 名前とCV・プロフィール](assets/desktop.png) / [04. 色付き章番号02](assets/desktop.png) / [05. 右側の陣営ナビ](assets/desktop.png)

観測・解釈・応用・制約は「全体構成 — desktop.png」の同一記述を参照。

関連する個別要素：スターライト・ビリーのシルエットと斜め背景 / 黒い名前と縁取りCV表示

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"607b2ee8-6488-4c1e-855f-6c05b385d749"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — スターライト・ビリー：デザイン分析"` |
| run_ids | `["501f0a79-6d17-4000-9815-26c66dc31ada"]` |

</details>
