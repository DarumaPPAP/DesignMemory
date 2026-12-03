# Layout — ゼンレスゾーンゼロ — Home：デザイン分析

[ページ概要](zenless-zone-zero_home.md) / [分析Index](zenless-zone-zero_home_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — mobile-full.png](#run-1-item-1) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [全体構成 — mobile.png](#run-1-item-2) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [全体構成 — mobile-scroll-002.png](#run-1-item-3) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [mobile-full：主要領域の関係](#run-1-item-4) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [mobile：主要領域の関係](#run-1-item-5) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [mobile-scroll-002：主要領域の関係](#run-1-item-6) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体構成 — mobile-full.png

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[元画像](assets/mobile-full.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 車両のキービジュアル | コンテンツ |
| 02 | 02 キャラクター | コンテンツ |
| 03 | 03 映像資料 | コンテンツ |
| 04 | 04 ニュース | コンテンツ |
| 05 | 05 設定ファイル | コンテンツ |
| 06 | 06 ゲームの特徴 | コンテンツ |
| 07 | SNS・権利表記フッター | ナビゲーション |
| 08 | ロゴ・ダウンロードの黒いヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 番号02〜06を縦順に配置し、左右を入れ替えた斜めの色面と画像を反復。末尾にSNS・言語・ロゴをまとめる。（01. 車両のキービジュアル / 02. 02 キャラクター / 03. 03 映像資料 / 04. 04 ニュース / 05. 05 設定ファイル / 06. 06 ゲームの特徴 / 07. SNS・権利表記フッター / 08. ロゴ・ダウンロードの黒いヘッダー）
- **反復・リズム：** 白灰地と黒地を交互に使い、映像03とニュース04の間にはフィルム穴のような白い反復を置く。（01. 車両のキービジュアル / 02. 02 キャラクター / 03. 03 映像資料 / 04. 04 ニュース / 05. 05 設定ファイル / 06. 06 ゲームの特徴 / 07. SNS・権利表記フッター / 08. ロゴ・ダウンロードの黒いヘッダー）

### 解釈（仮説）

章ごとの内容差を番号と斜面のリズムで統一する構成と考えられる。

### 応用方法

異なる画面内容を共通の斜線、番号、角丸の面でつなぎ、セクションごとに左右の配置を変える。

### 適用上の注意

Full Pageは撮影時の固定UIやカルーセル状態を含む。一時的なUIと各Detailの状態差に留意。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-2"></a>

## 全体構成 — mobile.png

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[元画像](assets/mobile.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e2-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 車両のキービジュアル | コンテンツ |
| 02 | キャラクター02 | コンテンツ |
| 03 | 下部の黄緑ダウンロード導線 | 操作・案内 |
| 04 | ロゴ・ダウンロードの黒いヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 車両のヒーローからキャラクター02へ続き、画面下に黄緑の2ボタンが並んでいる。（01. 車両のキービジュアル / 02. キャラクター02 / 03. 下部の黄緑ダウンロード導線 / 04. ロゴ・ダウンロードの黒いヘッダー）
- **レイヤー・重なり：** 車の一部が背景の角丸矩形の外に張り出し、下部のボタンはコンテンツと別の黒い帯に置かれる。（01. 車両のキービジュアル / 02. キャラクター02 / 03. 下部の黄緑ダウンロード導線 / 04. ロゴ・ダウンロードの黒いヘッダー）

### 解釈（仮説）

人物・車の立体的な構図と導線を、重なりで分離していると考えられる。

### 応用方法

背景画像の枠を越える人物・物体を手前に置き、操作面は強い配色と独立した領域で保持する。

### 適用上の注意

固定表示の正確な挙動・ユーザー操作は未確認。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-3"></a>

## 全体構成 — mobile-scroll-002.png

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[元画像](assets/mobile-scroll-002.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e3-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e3-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | ゲーム特徴06の画像と番号 | コンテンツ |
| 02 | 画像下の矢印 | ナビゲーション |
| 03 | SNS・言語切替 | ナビゲーション |
| 04 | ロゴとリンク | コンテンツ |
| 05 | ロゴ・ダウンロードの黒いヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 06の画像と番号、画像下の矢印の後にSNS・言語・権利情報のフッターへ続く。（01. ゲーム特徴06の画像と番号 / 02. 画像下の矢印 / 03. SNS・言語切替 / 04. ロゴとリンク / 05. ロゴ・ダウンロードの黒いヘッダー）
- **視覚的階層：** 青い光が強い掲載画像と蛍光色の番号を主にし、フッターは黒地と小さな白文字に切り替える。（01. ゲーム特徴06の画像と番号 / 02. 画像下の矢印 / 03. SNS・言語切替 / 04. ロゴとリンク / 05. ロゴ・ダウンロードの黒いヘッダー）

### 解釈（仮説）

訴求内容と事務的情報の終端を明暗と密度で区切っている。

### 応用方法

最後の訴求画像の直後で画面の色調を切り替え、フッターのリンクを整列する。

### 適用上の注意

ゲーム画像はWebの掲載素材。操作やゲーム内VFXの時間・実装は未観測。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-4"></a>

## mobile-full：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. 車両のキービジュアル](assets/mobile-full.png) / [02. 02 キャラクター](assets/mobile-full.png) / [03. 03 映像資料](assets/mobile-full.png) / [04. 04 ニュース](assets/mobile-full.png) / [05. 05 設定ファイル](assets/mobile-full.png) / [06. 06 ゲームの特徴](assets/mobile-full.png)

### 領域間の関係

白灰地と黒地を交互に使い、映像03とニュース04の間にはフィルム穴のような白い反復を置く。

### 解釈（仮説）

章ごとの内容差を番号と斜面のリズムで統一する構成と考えられる。

### 応用方法

異なる画面内容を共通の斜線、番号、角丸の面でつなぎ、セクションごとに左右の配置を変える。

### 適用上の注意

Full Pageは撮影時の固定UIやカルーセル状態を含む。一時的なUIと各Detailの状態差に留意。

関連する個別要素：フィルム穴で区切る黒いセクション帯

<a name="run-1-item-5"></a>

## mobile：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. 車両のキービジュアル](assets/mobile.png) / [02. キャラクター02](assets/mobile.png) / [03. 下部の黄緑ダウンロード導線](assets/mobile.png)

### 領域間の関係

車の一部が背景の角丸矩形の外に張り出し、下部のボタンはコンテンツと別の黒い帯に置かれる。

### 解釈（仮説）

人物・車の立体的な構図と導線を、重なりで分離していると考えられる。

### 応用方法

背景画像の枠を越える人物・物体を手前に置き、操作面は強い配色と独立した領域で保持する。

### 適用上の注意

固定表示の正確な挙動・ユーザー操作は未確認。

関連する個別要素：黄緑のダウンロード2ボタン / 車の張り出しと背景の角丸枠

<a name="run-1-item-6"></a>

## mobile-scroll-002：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. ゲーム特徴06の画像と番号](assets/mobile-scroll-002.png) / [02. 画像下の矢印](assets/mobile-scroll-002.png) / [03. SNS・言語切替](assets/mobile-scroll-002.png)

### 領域間の関係

青い光が強い掲載画像と蛍光色の番号を主にし、フッターは黒地と小さな白文字に切り替える。

### 解釈（仮説）

訴求内容と事務的情報の終端を明暗と密度で区切っている。

### 応用方法

最後の訴求画像の直後で画面の色調を切り替え、フッターのリンクを整列する。

### 適用上の注意

ゲーム画像はWebの掲載素材。操作やゲーム内VFXの時間・実装は未観測。

関連する個別要素：掲載ゲーム画像内の青い弧状の光

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"3de599e4-dad6-4d2a-82ee-32acecfefecd"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — Home：デザイン分析"` |
| run_ids | `["822e1ba8-df1f-4c9a-a4aa-655dddeaa716"]` |

</details>
