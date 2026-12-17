# Layout — ゼンレスゾーンゼロ — Ja Jp Video：デザイン分析

[ページ概要](zenless_ja-jp-video.md) / [分析Index](zenless_ja-jp-video_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — desktop-full.png](#run-1-item-1) | [Run 1](zenless_ja-jp-video_analysis_index.md#run-1) |
| [全体構成 — desktop.png](#run-1-item-2) | [Run 1](zenless_ja-jp-video_analysis_index.md#run-1) |
| [全体構成 — desktop-scroll-001.png](#run-1-item-3) | [Run 1](zenless_ja-jp-video_analysis_index.md#run-1) |
| [全体構成 — desktop-scroll-002.png](#run-1-item-4) | [Run 1](zenless_ja-jp-video_analysis_index.md#run-1) |
| [横に続く映像と三列の索引を分ける](#run-1-item-5) | [Run 1](zenless_ja-jp-video_analysis_index.md#run-1) |
| [三列分の幅に収めた分類帯と黒点列を従えた大判サムネイル](#run-1-item-6) | [Run 1](zenless_ja-jp-video_analysis_index.md#run-1) |
| [横に続く映像と三列の索引を分ける](#run-1-item-7) | [Run 1](zenless_ja-jp-video_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体構成 — desktop-full.png

[Run 1・根拠と観測範囲](zenless_ja-jp-video_analysis_index.md#run-1)

[元画像](assets/desktop-full.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 章見出しと特集 | コンテンツ |
| 02 | 映像の分類 | コンテンツ |
| 03 | 映像九件とページ番号 | コンテンツ |
| 04 | SNSと配信登録 | 操作・案内 |
| 05 | 運営ロゴ・権利表記 | コンテンツ |
| 06 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 全体の上端に共通バー。本文の順は章見出しと特集、映像の分類、映像九件とページ番号、SNSと配信登録、運営ロゴ・権利表記。（01. 章見出しと特集 / 02. 映像の分類 / 03. 映像九件とページ番号 / 04. SNSと配信登録 / 05. 運営ロゴ・権利表記 / 06. 上端の共通バー）
- **グリッド・整列：** 上段の大きな横長画面は右で切れ、黒い分類帯の下に三列三段の縮小画像が完結する。（01. 章見出しと特集 / 02. 映像の分類 / 03. 映像九件とページ番号 / 04. SNSと配信登録 / 05. 運営ロゴ・権利表記 / 06. 上端の共通バー）
- **占有率・比率：** 上端から約1608pxまでが章と本文。残る約628pxは黒い共通の末尾で、登録案内の下に運営ロゴがある。（01. 章見出しと特集 / 02. 映像の分類 / 03. 映像九件とページ番号 / 04. SNSと配信登録 / 05. 運営ロゴ・権利表記 / 06. 上端の共通バー）

### 解釈（仮説）

同じ映像が二度現れても、帯を境に特集と検索用の密度が変わる。

### 応用方法

特集と索引の第一列を揃え、特集だけ次の項目を見切らせる。

### 適用上の注意

同じ絵の反復が選択件数の誤読につながる場合は特集の見出しを追加する。

### 未観測事項

- 縦方向の境界は見える絵柄を基準にした概算。

<a name="run-1-item-2"></a>

## 全体構成 — desktop.png

[Run 1・根拠と観測範囲](zenless_ja-jp-video_analysis_index.md#run-1)

[元画像](assets/desktop.png)

[Layout Map](assets/analysis-r01-e2-layout-map.png) / [Wireframe](assets/analysis-r01-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 章見出しと特集 | コンテンツ |
| 02 | 映像の分類 | コンテンツ |
| 03 | 映像九件とページ番号 | コンテンツ |
| 04 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から0pxの表示。上端のバーの下に見えるのは章見出しと特集、映像の分類、映像九件とページ番号。（01. 章見出しと特集 / 02. 映像の分類 / 03. 映像九件とページ番号 / 04. 上端の共通バー）
- **グリッド・整列：** 中央の横長の黒帯に最新からエキシビションまで五項目が並ぶ。 紫色の人物像の下に暗い丸が並び、先頭の点の中心だけ明るい。（01. 章見出しと特集 / 02. 映像の分類 / 03. 映像九件とページ番号 / 04. 上端の共通バー）

### 解釈（仮説）

分類の作用範囲を下の三列の幅に合わせられる。

### 応用方法

タブ列を一覧幅に合わせ、最長語の左右にも余白を持たせる。

### 適用上の注意

翻訳で項目が増えたら等分を強制しない。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-1-item-3"></a>

## 全体構成 — desktop-scroll-001.png

[Run 1・根拠と観測範囲](zenless_ja-jp-video_analysis_index.md#run-1)

[元画像](assets/desktop-scroll-001.png)

[Layout Map](assets/analysis-r01-e3-layout-map.png) / [Wireframe](assets/analysis-r01-e3-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 映像九件とページ番号 | コンテンツ |
| 02 | SNSと配信登録 | 操作・案内 |
| 03 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から720pxの表示。上端のバーの下に見えるのは映像九件とページ番号、SNSと配信登録。（01. 映像九件とページ番号 / 02. SNSと配信登録 / 03. 上端の共通バー）
- **レイヤー・重なり：** 本文の上に黒帯があり、白い選択札と黄緑の配信先が同じ行に収まる。（01. 映像九件とページ番号 / 02. SNSと配信登録 / 03. 上端の共通バー）

### 解釈（仮説）

異なる内容が上端に来ても、同じ位置の操作部から章移動の入口を探せる。

### 応用方法

本文を送った位置でも上端に現在地か移動手段を残す。

### 適用上の注意

固定帯に見出しが隠れないだけの上余白を確保する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-1-item-4"></a>

## 全体構成 — desktop-scroll-002.png

[Run 1・根拠と観測範囲](zenless_ja-jp-video_analysis_index.md#run-1)

[元画像](assets/desktop-scroll-002.png)

[Layout Map](assets/analysis-r01-e4-layout-map.png) / [Wireframe](assets/analysis-r01-e4-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 映像九件とページ番号 | コンテンツ |
| 02 | SNSと配信登録 | 操作・案内 |
| 03 | 運営ロゴ・権利表記 | コンテンツ |
| 04 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から1336pxの表示。上端のバーの下に見えるのは映像九件とページ番号、SNSと配信登録、運営ロゴ・権利表記。（01. 映像九件とページ番号 / 02. SNSと配信登録 / 03. 運営ロゴ・権利表記 / 04. 上端の共通バー）
- **レイヤー・重なり：** 本文の上に黒帯があり、白い選択札と黄緑の配信先が同じ行に収まる。（01. 映像九件とページ番号 / 02. SNSと配信登録 / 03. 運営ロゴ・権利表記 / 04. 上端の共通バー）

### 解釈（仮説）

配信登録の明るい面と運営表記の暗い背景が、本文から共通領域へ入った目印になる。

### 応用方法

共通領域は背景を切り替え、入力を伴う部分と法務リンクを別の段にする。

### 適用上の注意

固定帯に見出しが隠れないだけの上余白を確保する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-1-item-5"></a>

## 横に続く映像と三列の索引を分ける

[Run 1・根拠と観測範囲](zenless_ja-jp-video_analysis_index.md#run-1)

[01. 章見出しと特集](assets/desktop-full.png) / [02. 映像の分類](assets/desktop-full.png) / [03. 映像九件とページ番号](assets/desktop-full.png) / [04. SNSと配信登録](assets/desktop-full.png) / [05. 運営ロゴ・権利表記](assets/desktop-full.png)

観測・解釈・応用・制約は「全体構成 — desktop-full.png」の同一記述を参照。

関連する個別要素：横に続く映像と三列の索引を分ける

<a name="run-1-item-6"></a>

## 三列分の幅に収めた分類帯と黒点列を従えた大判サムネイル

[Run 1・根拠と観測範囲](zenless_ja-jp-video_analysis_index.md#run-1)

[01. 章見出しと特集](assets/desktop.png) / [02. 映像の分類](assets/desktop.png) / [03. 映像九件とページ番号](assets/desktop.png) / [04. 上端の共通バー](assets/desktop.png)

### 領域間の関係

中央の横長の黒帯に最新からエキシビションまで五項目が並ぶ。紫色の人物像の下に暗い丸が並び、先頭の点の中心だけ明るい。

### 解釈（仮説）

分類の作用範囲を下の三列の幅に合わせられる。

### 応用方法

タブ列を一覧幅に合わせ、最長語の左右にも余白を持たせる。

### 適用上の注意

翻訳で項目が増えたら等分を強制しない。

関連する個別要素：三列分の幅に収めた分類帯 / 黒点列を従えた大判サムネイル

<a name="run-1-item-7"></a>

## 横に続く映像と三列の索引を分ける

[Run 1・根拠と観測範囲](zenless_ja-jp-video_analysis_index.md#run-1)

要素番号 01 · 全体構成

![横に続く映像と三列の索引を分ける](assets/analysis-r01-01-section-e1.png)

[元画像](assets/desktop-full.png) の切り抜き / [Element Map 01](assets/analysis-r01-e1-map.png)

### 配置の観測

#### 構図

- 上段の大きな横長画面は右で切れ、黒い分類帯の下に三列三段の縮小画像が完結する。

### 解釈（仮説）

同じ映像が二度現れても、帯を境に特集と検索用の密度が変わる。

### 応用方法

特集と索引の第一列を揃え、特集だけ次の項目を見切らせる。

### 適用上の注意

同じ絵の反復が選択件数の誤読につながる場合は特集の見出しを追加する。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"485bef03-229e-40bf-8462-a0924ff97928"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — Ja Jp Video：デザイン分析"` |
| run_ids | `["c7d9bfba-a593-4495-bb05-7dcec6460c2f"]` |

</details>
