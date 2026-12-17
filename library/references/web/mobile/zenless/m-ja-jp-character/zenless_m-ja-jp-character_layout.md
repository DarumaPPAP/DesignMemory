# Layout — ゼンレスゾーンゼロ — M Ja Jp Character：デザイン分析

[ページ概要](zenless_m-ja-jp-character.md) / [分析Index](zenless_m-ja-jp-character_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — mobile-full.png](#run-1-item-1) | [Run 1](zenless_m-ja-jp-character_analysis_index.md#run-1) |
| [全体構成 — mobile.png](#run-1-item-2) | [Run 1](zenless_m-ja-jp-character_analysis_index.md#run-1) |
| [全体構成 — mobile-scroll-001.png](#run-1-item-3) | [Run 1](zenless_m-ja-jp-character_analysis_index.md#run-1) |
| [全体構成 — mobile-scroll-002.png](#run-1-item-4) | [Run 1](zenless_m-ja-jp-character_analysis_index.md#run-1) |
| [ニコの足元から名前と候補を縦につなぐ](#run-1-item-5) | [Run 1](zenless_m-ja-jp-character_analysis_index.md#run-1) |
| [左右端の半透明な送り面と章札と髪の色の呼応](#run-1-item-6) | [Run 1](zenless_m-ja-jp-character_analysis_index.md#run-1) |
| [ニコの足元から名前と候補を縦につなぐ](#run-1-item-7) | [Run 1](zenless_m-ja-jp-character_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体構成 — mobile-full.png

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character_analysis_index.md#run-1)

[元画像](assets/mobile-full.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 肖像と左右送り | コンテンツ |
| 02 | 氏名と声優と紹介 | コンテンツ |
| 03 | 人物候補 | コンテンツ |
| 04 | SNSと配信登録 | 操作・案内 |
| 05 | 言語・権利表記 | コンテンツ |
| 06 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 全体の上端に共通バー。本文の順は肖像と左右送り、氏名と声優と紹介、人物候補、SNSと配信登録、言語・権利表記。（01. 肖像と左右送り / 02. 氏名と声優と紹介 / 03. 人物候補 / 04. SNSと配信登録 / 05. 言語・権利表記 / 06. 上端の共通バー）
- **グリッド・整列：** 上半分の中央に大きな人物を置き、下の名前と説明は左に揃える。所属は右上に小さく残る。（01. 肖像と左右送り / 02. 氏名と声優と紹介 / 03. 人物候補 / 04. SNSと配信登録 / 05. 言語・権利表記 / 06. 上端の共通バー）
- **占有率・比率：** 上端から約936pxまでが章と本文。残る約1080pxは黒い共通の末尾で、登録案内の下に運営ロゴがある。（01. 肖像と左右送り / 02. 氏名と声優と紹介 / 03. 人物候補 / 04. SNSと配信登録 / 05. 言語・権利表記 / 06. 上端の共通バー）

### 解釈（仮説）

中央の顔から足先を経て左の名前に視線を返せる。

### 応用方法

縦長の人物画では下端を薄くし、名前の黒字が重ならない場所を確保する。

### 適用上の注意

説明は内側で下端が薄くなる。全説明が表示されたとは扱わない。

### 未観測事項

- 縦方向の境界は見える絵柄を基準にした概算。

<a name="run-1-item-2"></a>

## 全体構成 — mobile.png

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character_analysis_index.md#run-1)

[元画像](assets/mobile.png)

[Layout Map](assets/analysis-r01-e2-layout-map.png) / [Wireframe](assets/analysis-r01-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 肖像と左右送り | コンテンツ |
| 02 | 氏名と声優と紹介 | コンテンツ |
| 03 | 人物候補 | コンテンツ |
| 04 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から0pxの表示。上端のバーの下に見えるのは肖像と左右送り、氏名と声優と紹介、人物候補。（01. 肖像と左右送り / 02. 氏名と声優と紹介 / 03. 人物候補 / 04. 上端の共通バー）
- **グリッド・整列：** 画面両端の縦長の灰色面に左右の白い山形がある。 左上のピンクと髪の淡いピンクを黒い斜線が隔てる。（01. 肖像と左右送り / 02. 氏名と声優と紹介 / 03. 人物候補 / 04. 上端の共通バー）

### 解釈（仮説）

人物を挟むことで何を送る操作かを推測しやすい。

### 応用方法

端に送り面を寄せ、輪郭が広いポーズを含めて白矢印との距離を検証する。

### 適用上の注意

OSの端ジェスチャーとの干渉は実機で確かめる。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-1-item-3"></a>

## 全体構成 — mobile-scroll-001.png

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character_analysis_index.md#run-1)

[元画像](assets/mobile-scroll-001.png)

[Layout Map](assets/analysis-r01-e3-layout-map.png) / [Wireframe](assets/analysis-r01-e3-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 氏名と声優と紹介 | コンテンツ |
| 02 | 人物候補 | コンテンツ |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 言語・権利表記 | コンテンツ |
| 05 | 上端の共通バー | ナビゲーション |
| 06 | 右上の三本線 | オーバーレイ |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から675pxの表示。上端のバーの下に見えるのは氏名と声優と紹介、人物候補、SNSと配信登録、言語・権利表記。（01. 氏名と声優と紹介 / 02. 人物候補 / 03. SNSと配信登録 / 04. 言語・権利表記 / 05. 上端の共通バー / 06. 右上の三本線）
- **レイヤー・重なり：** 右上の三本線が本文の右縁に重なる。上端に小さなロゴとダウンロード表示が残る。（01. 氏名と声優と紹介 / 02. 人物候補 / 03. SNSと配信登録 / 04. 言語・権利表記 / 05. 上端の共通バー / 06. 右上の三本線）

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

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character_analysis_index.md#run-1)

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

- **領域分割・構成：** 文書先頭から1172pxの表示。上端のバーの下に見えるのはSNSと配信登録、言語・権利表記。（01. SNSと配信登録 / 02. 言語・権利表記 / 03. 上端の共通バー / 04. 右上の三本線）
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

## ニコの足元から名前と候補を縦につなぐ

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character_analysis_index.md#run-1)

[01. 肖像と左右送り](assets/mobile-full.png) / [02. 氏名と声優と紹介](assets/mobile-full.png) / [03. 人物候補](assets/mobile-full.png) / [04. SNSと配信登録](assets/mobile-full.png) / [05. 言語・権利表記](assets/mobile-full.png)

観測・解釈・応用・制約は「全体構成 — mobile-full.png」の同一記述を参照。

関連する個別要素：ニコの足元から名前と候補を縦につなぐ

<a name="run-1-item-6"></a>

## 左右端の半透明な送り面と章札と髪の色の呼応

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character_analysis_index.md#run-1)

[01. 肖像と左右送り](assets/mobile.png) / [02. 氏名と声優と紹介](assets/mobile.png) / [03. 人物候補](assets/mobile.png) / [04. 上端の共通バー](assets/mobile.png)

### 領域間の関係

画面両端の縦長の灰色面に左右の白い山形がある。左上のピンクと髪の淡いピンクを黒い斜線が隔てる。

### 解釈（仮説）

人物を挟むことで何を送る操作かを推測しやすい。

### 応用方法

端に送り面を寄せ、輪郭が広いポーズを含めて白矢印との距離を検証する。

### 適用上の注意

OSの端ジェスチャーとの干渉は実機で確かめる。

関連する個別要素：左右端の半透明な送り面 / 章札と髪の色の呼応

<a name="run-1-item-7"></a>

## ニコの足元から名前と候補を縦につなぐ

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character_analysis_index.md#run-1)

要素番号 01 · 全体構成

![ニコの足元から名前と候補を縦につなぐ](assets/analysis-r01-01-section-e1.png)

[元画像](assets/mobile-full.png) の切り抜き / [Element Map 01](assets/analysis-r01-e1-map.png)

### 配置の観測

#### 構図

- 上半分の中央に大きな人物を置き、下の名前と説明は左に揃える。所属は右上に小さく残る。

### 解釈（仮説）

中央の顔から足先を経て左の名前に視線を返せる。

### 応用方法

縦長の人物画では下端を薄くし、名前の黒字が重ならない場所を確保する。

### 適用上の注意

説明は内側で下端が薄くなる。全説明が表示されたとは扱わない。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"f92c8ff1-661c-47a7-971b-d70e0c6a73ae"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — M Ja Jp Character：デザイン分析"` |
| run_ids | `["99e7214b-d6c6-40aa-a349-2a6850b5ccd4"]` |

</details>
