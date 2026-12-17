# Layout — ゼンレスゾーンゼロ — M Ja Jp Video：デザイン分析

[ページ概要](zenless_m-ja-jp-video.md) / [分析Index](zenless_m-ja-jp-video_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — mobile-full.png](#run-1-item-1) | [Run 1](zenless_m-ja-jp-video_analysis_index.md#run-1) |
| [全体構成 — mobile.png](#run-1-item-2) | [Run 1](zenless_m-ja-jp-video_analysis_index.md#run-1) |
| [全体構成 — mobile-scroll-001.png](#run-1-item-3) | [Run 1](zenless_m-ja-jp-video_analysis_index.md#run-1) |
| [全体構成 — mobile-scroll-002.png](#run-1-item-4) | [Run 1](zenless_m-ja-jp-video_analysis_index.md#run-1) |
| [全体構成 — mobile-scroll-003.png](#run-1-item-5) | [Run 1](zenless_m-ja-jp-video_analysis_index.md#run-1) |
| [二列四段の映像を短い題名で揃える](#run-1-item-6) | [Run 1](zenless_m-ja-jp-video_analysis_index.md#run-1) |
| [右端へ続く斜めの分類片と映像の角と二行題名](#run-1-item-7) | [Run 1](zenless_m-ja-jp-video_analysis_index.md#run-1) |
| [二列四段の映像を短い題名で揃える](#run-1-item-8) | [Run 1](zenless_m-ja-jp-video_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体構成 — mobile-full.png

[Run 1・根拠と観測範囲](zenless_m-ja-jp-video_analysis_index.md#run-1)

[元画像](assets/mobile-full.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 章見出しと分類 | コンテンツ |
| 02 | 映像八件 | コンテンツ |
| 03 | 番号と先頭への導線 | コンテンツ |
| 04 | SNSと配信登録 | 操作・案内 |
| 05 | 言語・権利表記 | コンテンツ |
| 06 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 全体の上端に共通バー。本文の順は章見出しと分類、映像八件、番号と先頭への導線、SNSと配信登録、言語・権利表記。（01. 章見出しと分類 / 02. 映像八件 / 03. 番号と先頭への導線 / 04. SNSと配信登録 / 05. 言語・権利表記 / 06. 上端の共通バー）
- **グリッド・整列：** 左右約20pxの余白内に二列が並び、画像と二行程度の表題、日付の単位が四段続く。下に番号帯と独立した先頭への導線がある。（01. 章見出しと分類 / 02. 映像八件 / 03. 番号と先頭への導線 / 04. SNSと配信登録 / 05. 言語・権利表記 / 06. 上端の共通バー）
- **占有率・比率：** 上端から約1222pxまでが章と本文。残る約1080pxは黒い共通の末尾で、登録案内の下に運営ロゴがある。（01. 章見出しと分類 / 02. 映像八件 / 03. 番号と先頭への導線 / 04. SNSと配信登録 / 05. 言語・権利表記 / 06. 上端の共通バー）

### 解釈（仮説）

写真の高さと日付の位置を揃えることで、文字量の違う映像を横に見比べられる。

### 応用方法

画像比率と二行分の表題高を確保し、日付を各段の下辺に合わせる。

### 適用上の注意

省略された語尾に識別語を置くと内容を区別しづらい。

### 未観測事項

- 縦方向の境界は見える絵柄を基準にした概算。

<a name="run-1-item-2"></a>

## 全体構成 — mobile.png

[Run 1・根拠と観測範囲](zenless_m-ja-jp-video_analysis_index.md#run-1)

[元画像](assets/mobile.png)

[Layout Map](assets/analysis-r01-e2-layout-map.png) / [Wireframe](assets/analysis-r01-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 章見出しと分類 | コンテンツ |
| 02 | 映像八件 | コンテンツ |
| 03 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から0pxの表示。上端のバーの下に見えるのは章見出しと分類、映像八件。（01. 章見出しと分類 / 02. 映像八件 / 03. 上端の共通バー）
- **グリッド・整列：** 黄緑の最新と灰色の隣接項目が小さな隙間を挟んで並び、右端で一部が切れる。 二枚の画像の右上と左下に丸みがあり、下の黒い題名に対し日付は細く淡い。（01. 章見出しと分類 / 02. 映像八件 / 03. 上端の共通バー）

### 解釈（仮説）

小さな面を色で分け、先頭の選択位置を示せる。

### 応用方法

短い項目を先に配置し、列が続くときは次の端を残す。

### 適用上の注意

画面外の項目へ到達できるかは操作検証が必要。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-1-item-3"></a>

## 全体構成 — mobile-scroll-001.png

[Run 1・根拠と観測範囲](zenless_m-ja-jp-video_analysis_index.md#run-1)

[元画像](assets/mobile-scroll-001.png)

[Layout Map](assets/analysis-r01-e3-layout-map.png) / [Wireframe](assets/analysis-r01-e3-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 映像八件 | コンテンツ |
| 02 | 番号と先頭への導線 | コンテンツ |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 上端の共通バー | ナビゲーション |
| 05 | 右上の三本線 | オーバーレイ |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から675pxの表示。上端のバーの下に見えるのは映像八件、番号と先頭への導線、SNSと配信登録。（01. 映像八件 / 02. 番号と先頭への導線 / 03. SNSと配信登録 / 04. 上端の共通バー / 05. 右上の三本線）
- **レイヤー・重なり：** 右上の三本線が本文の右縁に重なる。上端に小さなロゴとダウンロード表示が残る。（01. 映像八件 / 02. 番号と先頭への導線 / 03. SNSと配信登録 / 04. 上端の共通バー / 05. 右上の三本線）

### 解釈（仮説）

配信登録の明るい面と運営表記の暗い背景が、本文から共通領域へ入った目印になる。

### 応用方法

共通領域は背景を切り替え、入力を伴う部分と法務リンクを別の段にする。

### 適用上の注意

右上の操作部と本文の行末やカードを重ねない。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-1-item-4"></a>

## 全体構成 — mobile-scroll-002.png

[Run 1・根拠と観測範囲](zenless_m-ja-jp-video_analysis_index.md#run-1)

[元画像](assets/mobile-scroll-002.png)

[Layout Map](assets/analysis-r01-e4-layout-map.png) / [Wireframe](assets/analysis-r01-e4-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | SNSと配信登録 | 操作・案内 |
| 02 | 言語・権利表記 | コンテンツ |
| 03 | 上端の共通バー | ナビゲーション |
| 04 | 右上の三本線 | オーバーレイ |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から1350pxの表示。上端のバーの下に見えるのはSNSと配信登録、言語・権利表記。（01. SNSと配信登録 / 02. 言語・権利表記 / 03. 上端の共通バー / 04. 右上の三本線）
- **レイヤー・重なり：** 右上の三本線が本文の右縁に重なる。上端に小さなロゴとダウンロード表示が残る。（01. SNSと配信登録 / 02. 言語・権利表記 / 03. 上端の共通バー / 04. 右上の三本線）

### 解釈（仮説）

配信登録の明るい面と運営表記の暗い背景が、本文から共通領域へ入った目印になる。

### 応用方法

共通領域は背景を切り替え、入力を伴う部分と法務リンクを別の段にする。

### 適用上の注意

右上の操作部と本文の行末やカードを重ねない。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-1-item-5"></a>

## 全体構成 — mobile-scroll-003.png

[Run 1・根拠と観測範囲](zenless_m-ja-jp-video_analysis_index.md#run-1)

[元画像](assets/mobile-scroll-003.png)

[Layout Map](assets/analysis-r01-e5-layout-map.png) / [Wireframe](assets/analysis-r01-e5-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | SNSと配信登録 | 操作・案内 |
| 02 | 言語・権利表記 | コンテンツ |
| 03 | 上端の共通バー | ナビゲーション |
| 04 | 右上の三本線 | オーバーレイ |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から1458pxの表示。上端のバーの下に見えるのはSNSと配信登録、言語・権利表記。（01. SNSと配信登録 / 02. 言語・権利表記 / 03. 上端の共通バー / 04. 右上の三本線）
- **レイヤー・重なり：** 右上の三本線が本文の右縁に重なる。上端に小さなロゴとダウンロード表示が残る。（01. SNSと配信登録 / 02. 言語・権利表記 / 03. 上端の共通バー / 04. 右上の三本線）

### 解釈（仮説）

配信登録の明るい面と運営表記の暗い背景が、本文から共通領域へ入った目印になる。

### 応用方法

共通領域は背景を切り替え、入力を伴う部分と法務リンクを別の段にする。

### 適用上の注意

右上の操作部と本文の行末やカードを重ねない。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-1-item-6"></a>

## 二列四段の映像を短い題名で揃える

[Run 1・根拠と観測範囲](zenless_m-ja-jp-video_analysis_index.md#run-1)

[01. 章見出しと分類](assets/mobile-full.png) / [02. 映像八件](assets/mobile-full.png) / [03. 番号と先頭への導線](assets/mobile-full.png) / [04. SNSと配信登録](assets/mobile-full.png) / [05. 言語・権利表記](assets/mobile-full.png)

観測・解釈・応用・制約は「全体構成 — mobile-full.png」の同一記述を参照。

関連する個別要素：二列四段の映像を短い題名で揃える

<a name="run-1-item-7"></a>

## 右端へ続く斜めの分類片と映像の角と二行題名

[Run 1・根拠と観測範囲](zenless_m-ja-jp-video_analysis_index.md#run-1)

[01. 章見出しと分類](assets/mobile.png) / [02. 映像八件](assets/mobile.png) / [03. 上端の共通バー](assets/mobile.png)

### 領域間の関係

黄緑の最新と灰色の隣接項目が小さな隙間を挟んで並び、右端で一部が切れる。二枚の画像の右上と左下に丸みがあり、下の黒い題名に対し日付は細く淡い。

### 解釈（仮説）

小さな面を色で分け、先頭の選択位置を示せる。

### 応用方法

短い項目を先に配置し、列が続くときは次の端を残す。

### 適用上の注意

画面外の項目へ到達できるかは操作検証が必要。

関連する個別要素：右端へ続く斜めの分類片 / 映像の角と二行題名

<a name="run-1-item-8"></a>

## 二列四段の映像を短い題名で揃える

[Run 1・根拠と観測範囲](zenless_m-ja-jp-video_analysis_index.md#run-1)

要素番号 01 · 全体構成

![二列四段の映像を短い題名で揃える](assets/analysis-r01-01-section-e1.png)

[元画像](assets/mobile-full.png) の切り抜き / [Element Map 01](assets/analysis-r01-e1-map.png)

### 配置の観測

#### 構図

- 左右約20pxの余白内に二列が並び、画像と二行程度の表題、日付の単位が四段続く。下に番号帯と独立した先頭への導線がある。

### 解釈（仮説）

写真の高さと日付の位置を揃えることで、文字量の違う映像を横に見比べられる。

### 応用方法

画像比率と二行分の表題高を確保し、日付を各段の下辺に合わせる。

### 適用上の注意

省略された語尾に識別語を置くと内容を区別しづらい。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"15615526-28de-45b7-9eb3-534b1fd7bb6d"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — M Ja Jp Video：デザイン分析"` |
| run_ids | `["b6aa273b-2c58-49b5-aa42-f010f426fe8d"]` |

</details>
