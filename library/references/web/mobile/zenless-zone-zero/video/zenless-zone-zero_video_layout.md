# Layout — ゼンレスゾーンゼロ — 映像資料：デザイン分析

[ページ概要](zenless-zone-zero_video.md) / [分析Index](zenless-zone-zero_video_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — mobile-full.png](#run-1-item-1) | [Run 1](zenless-zone-zero_video_analysis_index.md#run-1) |
| [全体構成 — mobile.png](#run-1-item-2) | [Run 1](zenless-zone-zero_video_analysis_index.md#run-1) |
| [mobile-full：主要領域の関係](#run-1-item-3) | [Run 1](zenless-zone-zero_video_analysis_index.md#run-1) |
| [mobile：主要領域の関係](#run-1-item-4) | [Run 1](zenless-zone-zero_video_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体構成 — mobile-full.png

[Run 1・根拠と観測範囲](zenless-zone-zero_video_analysis_index.md#run-1)

[元画像](assets/mobile-full.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 映像の章見出し・分類 | 見出し |
| 02 | 2列の映像一覧 | コンテンツ |
| 03 | ページ番号とトップに戻る | ナビゲーション |
| 04 | SNS・権利表記フッター | ナビゲーション |
| 05 | ロゴ・ダウンロードの黒いヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 章見出しの下に2列のサムネイルを4段反復し、末尾の操作からSNS・言語・フッターに続く。（01. 映像の章見出し・分類 / 02. 2列の映像一覧 / 03. ページ番号とトップに戻る / 04. SNS・権利表記フッター / 05. ロゴ・ダウンロードの黒いヘッダー）
- **反復・リズム：** 同幅の2列・行間の余白を反復し、ページ番号帯で一覧の終了を明示する。（01. 映像の章見出し・分類 / 02. 2列の映像一覧 / 03. ページ番号とトップに戻る / 04. SNS・権利表記フッター / 05. ロゴ・ダウンロードの黒いヘッダー）

### 解釈（仮説）

幅が限られた画面で情報の閲覧単位を一定にし、章ラベルと一覧を分けていると考えられる。

### 応用方法

映像一覧では画像の比率と列幅を固定して、複数サムネイルを比較できるようにする。

### 適用上の注意

Full Pageの小さな文字はDetailを根拠にする。下層の追加一覧・操作結果は未確認。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-2"></a>

## 全体構成 — mobile.png

[Run 1・根拠と観測範囲](zenless-zone-zero_video_analysis_index.md#run-1)

[元画像](assets/mobile.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e2-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 斜めの章見出し | 見出し |
| 02 | 分類タブ | ナビゲーション |
| 03 | 先頭の2列映像カード | コンテンツ |
| 04 | ロゴ・ダウンロードの黒いヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 上部に章見出し・分類タブ、下にサムネイルと見出しの2列が表示される。（01. 斜めの章見出し / 02. 分類タブ / 03. 先頭の2列映像カード / 04. ロゴ・ダウンロードの黒いヘッダー）
- **グリッド・整列：** 画像は左右同じ幅、2列間に細い余白、タイトルと日付を画像の下に揃える。（01. 斜めの章見出し / 02. 分類タブ / 03. 先頭の2列映像カード / 04. ロゴ・ダウンロードの黒いヘッダー）

### 解釈（仮説）

縦の閲覧リズムが画像の違いを整理する。

### 応用方法

見出しと画像の整列軸を統一し、列数をコンテンツの文字量に応じて選ぶ。

### 適用上の注意

タブやカードの操作・追加読み込みは未観測。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-3"></a>

## mobile-full：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_video_analysis_index.md#run-1)

[01. 映像の章見出し・分類](assets/mobile-full.png) / [02. 2列の映像一覧](assets/mobile-full.png) / [03. ページ番号とトップに戻る](assets/mobile-full.png)

### 領域間の関係

同幅の2列・行間の余白を反復し、ページ番号帯で一覧の終了を明示する。

### 解釈（仮説）

幅が限られた画面で情報の閲覧単位を一定にし、章ラベルと一覧を分けていると考えられる。

### 応用方法

映像一覧では画像の比率と列幅を固定して、複数サムネイルを比較できるようにする。

### 適用上の注意

Full Pageの小さな文字はDetailを根拠にする。下層の追加一覧・操作結果は未確認。

関連する個別要素：黒斜面と蛍光の章ラベル03

<a name="run-1-item-4"></a>

## mobile：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_video_analysis_index.md#run-1)

[01. 斜めの章見出し](assets/mobile.png) / [02. 分類タブ](assets/mobile.png) / [03. 先頭の2列映像カード](assets/mobile.png)

### 領域間の関係

画像は左右同じ幅、2列間に細い余白、タイトルと日付を画像の下に揃える。

### 解釈（仮説）

縦の閲覧リズムが画像の違いを整理する。

### 応用方法

見出しと画像の整列軸を統一し、列数をコンテンツの文字量に応じて選ぶ。

### 適用上の注意

タブやカードの操作・追加読み込みは未観測。

関連する個別要素：2列の映像カード / 斜辺を使ったカテゴリタブ

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"0cdf5e26-2e2a-4e66-8413-76ab56264b99"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — 映像資料：デザイン分析"` |
| run_ids | `["dc168e11-f48d-4978-9c00-5e20bbd48cac"]` |

</details>
