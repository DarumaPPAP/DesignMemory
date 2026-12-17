# Layout — ゼンレスゾーンゼロ — M Ja Jp World：デザイン分析

[ページ概要](zenless_m-ja-jp-world.md) / [分析Index](zenless_m-ja-jp-world_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — mobile-full.png](#run-1-item-1) | [Run 1](zenless_m-ja-jp-world_analysis_index.md#run-1) |
| [全体構成 — mobile.png](#run-1-item-2) | [Run 1](zenless_m-ja-jp-world_analysis_index.md#run-1) |
| [全体構成 — mobile-scroll-001.png](#run-1-item-3) | [Run 1](zenless_m-ja-jp-world_analysis_index.md#run-1) |
| [全体構成 — mobile-scroll-002.png](#run-1-item-4) | [Run 1](zenless_m-ja-jp-world_analysis_index.md#run-1) |
| [両側の表紙を細く残した中央の一枚](#run-1-item-5) | [Run 1](zenless_m-ja-jp-world_analysis_index.md#run-1) |
| [両端に残る次の表紙と余白の大きい黒表紙と縦長の斜窓](#run-1-item-6) | [Run 1](zenless_m-ja-jp-world_analysis_index.md#run-1) |
| [両側の表紙を細く残した中央の一枚](#run-1-item-7) | [Run 1](zenless_m-ja-jp-world_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体構成 — mobile-full.png

[Run 1・根拠と観測範囲](zenless_m-ja-jp-world_analysis_index.md#run-1)

[元画像](assets/mobile-full.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 章見出しと背景 | コンテンツ |
| 02 | 表紙列 | コンテンツ |
| 03 | 背景の余白 | 余白 |
| 04 | SNSと配信登録 | 操作・案内 |
| 05 | 言語・権利表記 | コンテンツ |
| 06 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 全体の上端に共通バー。本文の順は章見出しと背景、表紙列、背景の余白、SNSと配信登録、言語・権利表記。（01. 章見出しと背景 / 02. 表紙列 / 03. 背景の余白 / 04. SNSと配信登録 / 05. 言語・権利表記 / 06. 上端の共通バー）
- **グリッド・整列：** 幅390pxに対し中央の表紙は約277px。両側には暗い表紙の内端だけが残り、その下でぼけた背景が広がる。（01. 章見出しと背景 / 02. 表紙列 / 03. 背景の余白 / 04. SNSと配信登録 / 05. 言語・権利表記 / 06. 上端の共通バー）
- **占有率・比率：** 上端から約900pxまでが章と本文。残る約1080pxは黒い共通の末尾で、登録案内の下に運営ロゴがある。（01. 章見出しと背景 / 02. 表紙列 / 03. 背景の余白 / 04. SNSと配信登録 / 05. 言語・権利表記 / 06. 上端の共通バー）

### 解釈（仮説）

中央の題名を大きく保ちながら、他にも項目があることを両端で示す。

### 応用方法

本棚の中央幅を先に決め、左右の見切れ量を対称に残す。

### 適用上の注意

静止画から横スワイプの可否は判断できない。両端を隠すと単独表紙に見える。

### 未観測事項

- 縦方向の境界は見える絵柄を基準にした概算。

<a name="run-1-item-2"></a>

## 全体構成 — mobile.png

[Run 1・根拠と観測範囲](zenless_m-ja-jp-world_analysis_index.md#run-1)

[元画像](assets/mobile.png)

[Layout Map](assets/analysis-r01-e2-layout-map.png) / [Wireframe](assets/analysis-r01-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 章見出しと背景 | コンテンツ |
| 02 | 表紙列 | コンテンツ |
| 03 | 背景の余白 | 余白 |
| 04 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から0pxの表示。上端のバーの下に見えるのは章見出しと背景、表紙列、背景の余白。（01. 章見出しと背景 / 02. 表紙列 / 03. 背景の余白 / 04. 上端の共通バー）
- **グリッド・整列：** 左右端の暗いカードは中央より上下に短い。外側の部分は画面外へ切れている。 上の小さな白い記号と大きい英字の間に黒い余白があり、右上から左下へ色の窓が走る。（01. 章見出しと背景 / 02. 表紙列 / 03. 背景の余白 / 04. 上端の共通バー）

### 解釈（仮説）

列の存在を別の記号なしに示せる。

### 応用方法

中央以外の表紙は輪郭が残るだけの幅と隙間を確保する。

### 適用上の注意

見切れだけで操作説明を済ませず、初見時の到達を確かめる。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-1-item-3"></a>

## 全体構成 — mobile-scroll-001.png

[Run 1・根拠と観測範囲](zenless_m-ja-jp-world_analysis_index.md#run-1)

[元画像](assets/mobile-scroll-001.png)

[Layout Map](assets/analysis-r01-e3-layout-map.png) / [Wireframe](assets/analysis-r01-e3-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 背景の余白 | 余白 |
| 02 | SNSと配信登録 | 操作・案内 |
| 03 | 言語・権利表記 | コンテンツ |
| 04 | 上端の共通バー | ナビゲーション |
| 05 | 右上の三本線 | オーバーレイ |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から675pxの表示。上端のバーの下に見えるのは背景の余白、SNSと配信登録、言語・権利表記。（01. 背景の余白 / 02. SNSと配信登録 / 03. 言語・権利表記 / 04. 上端の共通バー / 05. 右上の三本線）
- **レイヤー・重なり：** 右上の三本線が本文の右縁に重なる。上端に小さなロゴとダウンロード表示が残る。（01. 背景の余白 / 02. SNSと配信登録 / 03. 言語・権利表記 / 04. 上端の共通バー / 05. 右上の三本線）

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

[Run 1・根拠と観測範囲](zenless_m-ja-jp-world_analysis_index.md#run-1)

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

- **領域分割・構成：** 文書先頭から1136pxの表示。上端のバーの下に見えるのはSNSと配信登録、言語・権利表記。（01. SNSと配信登録 / 02. 言語・権利表記 / 03. 上端の共通バー / 04. 右上の三本線）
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

## 両側の表紙を細く残した中央の一枚

[Run 1・根拠と観測範囲](zenless_m-ja-jp-world_analysis_index.md#run-1)

[01. 章見出しと背景](assets/mobile-full.png) / [02. 表紙列](assets/mobile-full.png) / [03. 背景の余白](assets/mobile-full.png) / [04. SNSと配信登録](assets/mobile-full.png) / [05. 言語・権利表記](assets/mobile-full.png)

観測・解釈・応用・制約は「全体構成 — mobile-full.png」の同一記述を参照。

関連する個別要素：両側の表紙を細く残した中央の一枚

<a name="run-1-item-6"></a>

## 両端に残る次の表紙と余白の大きい黒表紙と縦長の斜窓

[Run 1・根拠と観測範囲](zenless_m-ja-jp-world_analysis_index.md#run-1)

[01. 章見出しと背景](assets/mobile.png) / [02. 表紙列](assets/mobile.png) / [03. 背景の余白](assets/mobile.png) / [04. 上端の共通バー](assets/mobile.png)

### 領域間の関係

左右端の暗いカードは中央より上下に短い。外側の部分は画面外へ切れている。上の小さな白い記号と大きい英字の間に黒い余白があり、右上から左下へ色の窓が走る。

### 解釈（仮説）

列の存在を別の記号なしに示せる。

### 応用方法

中央以外の表紙は輪郭が残るだけの幅と隙間を確保する。

### 適用上の注意

見切れだけで操作説明を済ませず、初見時の到達を確かめる。

関連する個別要素：両端に残る次の表紙 / 余白の大きい黒表紙と縦長の斜窓

<a name="run-1-item-7"></a>

## 両側の表紙を細く残した中央の一枚

[Run 1・根拠と観測範囲](zenless_m-ja-jp-world_analysis_index.md#run-1)

要素番号 01 · 全体構成

![両側の表紙を細く残した中央の一枚](assets/analysis-r01-01-section-e1.png)

[元画像](assets/mobile-full.png) の切り抜き / [Element Map 01](assets/analysis-r01-e1-map.png)

### 配置の観測

#### 構図

- 幅390pxに対し中央の表紙は約277px。両側には暗い表紙の内端だけが残り、その下でぼけた背景が広がる。

### 解釈（仮説）

中央の題名を大きく保ちながら、他にも項目があることを両端で示す。

### 応用方法

本棚の中央幅を先に決め、左右の見切れ量を対称に残す。

### 適用上の注意

静止画から横スワイプの可否は判断できない。両端を隠すと単独表紙に見える。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"4029e82b-189d-4b07-84b0-6e2e40468df1"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — M Ja Jp World：デザイン分析"` |
| run_ids | `["6b17143a-aa43-4c85-93e5-c41fee24c5ee"]` |

</details>
