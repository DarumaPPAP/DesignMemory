# Layout — ゼンレスゾーンゼロ — ニュース情報：デザイン分析

[ページ概要](zenless-zone-zero_news.md) / [分析Index](zenless-zone-zero_news_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — mobile-full.png](#run-1-item-1) | [Run 1](zenless-zone-zero_news_analysis_index.md#run-1) |
| [全体構成 — mobile.png](#run-1-item-2) | [Run 1](zenless-zone-zero_news_analysis_index.md#run-1) |
| [mobile-full：主要領域の関係](#run-1-item-3) | [Run 1](zenless-zone-zero_news_analysis_index.md#run-1) |
| [mobile：主要領域の関係](#run-1-item-4) | [Run 1](zenless-zone-zero_news_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体構成 — mobile-full.png

[Run 1・根拠と観測範囲](zenless-zone-zero_news_analysis_index.md#run-1)

[元画像](assets/mobile-full.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | ニュースの章見出し・分類 | 見出し |
| 02 | 縦一列のニュース一覧 | コンテンツ |
| 03 | さらに表示 | ナビゲーション |
| 04 | SNS・権利表記フッター | ナビゲーション |
| 05 | ロゴ・ダウンロードの黒いヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 章見出しの下に横幅に近い1列カードを長く反復し、末尾の操作からSNS・言語・フッターに続く。（01. ニュースの章見出し・分類 / 02. 縦一列のニュース一覧 / 03. さらに表示 / 04. SNS・権利表記フッター / 05. ロゴ・ダウンロードの黒いヘッダー）
- **反復・リズム：** 大きい横長画像と文章の小ブロックの繰返しが縦スクロールのリズムを作る。（01. ニュースの章見出し・分類 / 02. 縦一列のニュース一覧 / 03. さらに表示 / 04. SNS・権利表記フッター / 05. ロゴ・ダウンロードの黒いヘッダー）

### 解釈（仮説）

幅が限られた画面で情報の閲覧単位を一定にし、章ラベルと一覧を分けていると考えられる。

### 応用方法

ニュースなど文章を伴う項目は横幅を広く取り、画像→日付→見出し→補足の順で縦に並べる。

### 適用上の注意

Full Pageの小さな文字はDetailを根拠にする。下層の追加一覧・操作結果は未確認。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-2"></a>

## 全体構成 — mobile.png

[Run 1・根拠と観測範囲](zenless-zone-zero_news_analysis_index.md#run-1)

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
| 03 | 先頭の縦長記事列 | コンテンツ |
| 04 | ロゴ・ダウンロードの黒いヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 上部に章見出し・分類タブ、下に画像と文章が縦に連なる記事が表示される。（01. 斜めの章見出し / 02. 分類タブ / 03. 先頭の縦長記事列 / 04. ロゴ・ダウンロードの黒いヘッダー）
- **グリッド・整列：** 画像は左右に小さい余白を残してほぼ全幅、各カード間の垂直余白が区切りとなる。（01. 斜めの章見出し / 02. 分類タブ / 03. 先頭の縦長記事列 / 04. ロゴ・ダウンロードの黒いヘッダー）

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

[Run 1・根拠と観測範囲](zenless-zone-zero_news_analysis_index.md#run-1)

[01. ニュースの章見出し・分類](assets/mobile-full.png) / [02. 縦一列のニュース一覧](assets/mobile-full.png) / [03. さらに表示](assets/mobile-full.png)

### 領域間の関係

大きい横長画像と文章の小ブロックの繰返しが縦スクロールのリズムを作る。

### 解釈（仮説）

幅が限られた画面で情報の閲覧単位を一定にし、章ラベルと一覧を分けていると考えられる。

### 応用方法

ニュースなど文章を伴う項目は横幅を広く取り、画像→日付→見出し→補足の順で縦に並べる。

### 適用上の注意

Full Pageの小さな文字はDetailを根拠にする。下層の追加一覧・操作結果は未確認。

関連する個別要素：黒斜面と蛍光の章ラベル04

<a name="run-1-item-4"></a>

## mobile：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_news_analysis_index.md#run-1)

[01. 斜めの章見出し](assets/mobile.png) / [02. 分類タブ](assets/mobile.png) / [03. 先頭の縦長記事列](assets/mobile.png)

### 領域間の関係

画像は左右に小さい余白を残してほぼ全幅、各カード間の垂直余白が区切りとなる。

### 解釈（仮説）

縦の閲覧リズムが画像の違いを整理する。

### 応用方法

見出しと画像の整列軸を統一し、列数をコンテンツの文字量に応じて選ぶ。

### 適用上の注意

タブやカードの操作・追加読み込みは未観測。

関連する個別要素：1列の記事カード / 斜辺を使ったカテゴリタブ

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"7139c37f-bbdc-4035-b613-e1e70c40f460"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — ニュース情報：デザイン分析"` |
| run_ids | `["a54f54a8-9d7e-4ac5-8380-813bcc6b7f31"]` |

</details>
