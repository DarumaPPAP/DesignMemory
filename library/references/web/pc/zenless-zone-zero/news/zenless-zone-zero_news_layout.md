# Layout — ゼンレスゾーンゼロ — ニュース情報：デザイン分析

[ページ概要](zenless-zone-zero_news.md) / [分析Index](zenless-zone-zero_news_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — desktop-full.png](#run-1-item-1) | [Run 1](zenless-zone-zero_news_analysis_index.md#run-1) |
| [全体構成 — desktop.png](#run-1-item-2) | [Run 1](zenless-zone-zero_news_analysis_index.md#run-1) |
| [desktop-full：主要領域の関係](#run-1-item-3) | [Run 1](zenless-zone-zero_news_analysis_index.md#run-1) |
| [desktop：主要領域の関係](#run-1-item-4) | [Run 1](zenless-zone-zero_news_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体構成 — desktop-full.png

[Run 1・根拠と観測範囲](zenless-zone-zero_news_analysis_index.md#run-1)

[元画像](assets/desktop-full.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | ニュース資料の斜め章見出し | 見出し |
| 02 | 注目サムネイル横列 | コンテンツ |
| 03 | 分類タブ | ナビゲーション |
| 04 | 3列の一覧 | コンテンツ |
| 05 | ページ番号 | ナビゲーション |
| 06 | SNS・権利表記フッター | ナビゲーション |
| 07 | 黒い横長ヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 斜め章見出しと注目横列の後、分類タブ・3列一覧・ページ番号を中央寄りのまとまりとして配置し、末尾を黒いフッターで区切る。（01. ニュース資料の斜め章見出し / 02. 注目サムネイル横列 / 03. 分類タブ / 04. 3列の一覧 / 05. ページ番号 / 06. SNS・権利表記フッター / 07. 黒い横長ヘッダー）
- **グリッド・整列：** 注目列は右端まで伸びる一方、一覧は同幅の3列を反復し、ページ番号は一覧中央付近に置く。（01. ニュース資料の斜め章見出し / 02. 注目サムネイル横列 / 03. 分類タブ / 04. 3列の一覧 / 05. ページ番号 / 06. SNS・権利表記フッター / 07. 黒い横長ヘッダー）

### 解釈（仮説）

ニュースの注目導線と探索用一覧の優先順位を、サイズと行列密度の差で分けていると考えられる。

### 応用方法

特集を横方向の大きなカード、通常一覧を一定幅の列に分離し、タブとページ操作を一覧の整列軸へ寄せる。

### 適用上の注意

右端の注目画像は部分表示。静止画からカルーセルの挙動を断定しない。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-2"></a>

## 全体構成 — desktop.png

[Run 1・根拠と観測範囲](zenless-zone-zero_news_analysis_index.md#run-1)

[元画像](assets/desktop.png)

[Layout Map](assets/analysis-r01-e2-layout-map.png) / [Wireframe](assets/analysis-r01-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 左の章見出し | 見出し |
| 02 | 大きい注目カード | コンテンツ |
| 03 | 分類タブ | ナビゲーション |
| 04 | 一覧先頭3カード | コンテンツ |
| 05 | 黒い横長ヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** ヘッダーの下で章見出しと注目画像が視野を取り、下段に分類タブと小さな一覧先頭が見える。（01. 左の章見出し / 02. 大きい注目カード / 03. 分類タブ / 04. 一覧先頭3カード / 05. 黒い横長ヘッダー）
- **視覚的階層：** 注目画像の幅が一覧の画像より大きく、分類タブは濃い面の細い帯として二つの密度をつなぐ。（01. 左の章見出し / 02. 大きい注目カード / 03. 分類タブ / 04. 一覧先頭3カード / 05. 黒い横長ヘッダー）

### 解釈（仮説）

同じ画像でも大きさと配置が変わることで、特集と通常項目の役割を区別している。

### 応用方法

画像のアスペクト比を揃え、選択された分類だけ白い斜め面を重ねる。

### 適用上の注意

カードの本文は下端で切れるため、全項目の文章を評価しない。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-3"></a>

## desktop-full：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_news_analysis_index.md#run-1)

[01. ニュース資料の斜め章見出し](assets/desktop-full.png) / [02. 注目サムネイル横列](assets/desktop-full.png) / [03. 分類タブ](assets/desktop-full.png) / [04. 3列の一覧](assets/desktop-full.png) / [05. ページ番号](assets/desktop-full.png)

観測・解釈・応用・制約は「全体構成 — desktop-full.png」の同一記述を参照。

関連する個別要素：斜めに切った蛍光色の章番号04

<a name="run-1-item-4"></a>

## desktop：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_news_analysis_index.md#run-1)

[01. 左の章見出し](assets/desktop.png) / [02. 大きい注目カード](assets/desktop.png) / [03. 分類タブ](assets/desktop.png) / [04. 一覧先頭3カード](assets/desktop.png)

観測・解釈・応用・制約は「全体構成 — desktop.png」の同一記述を参照。

関連する個別要素：黒帯に白い斜面が入る分類タブ / ニュースの丸角サムネイルカード

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"d8a7300c-89ee-4305-b08f-b4ce2186581a"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — ニュース情報：デザイン分析"` |
| run_ids | `["fc80246d-e96c-426d-a8fa-6e97b71362b9"]` |

</details>
