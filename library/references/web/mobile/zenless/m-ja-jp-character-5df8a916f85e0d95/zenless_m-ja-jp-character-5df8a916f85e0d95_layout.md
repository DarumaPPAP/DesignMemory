# Layout — ゼンレスゾーンゼロ — M Ja Jp Character 5Df8A916F85E0D95：デザイン分析

[ページ概要](zenless_m-ja-jp-character-5df8a916f85e0d95.md) / [分析Index](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — mobile-full.png](#run-1-item-1) | [Run 1](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1) |
| [全体構成 — mobile.png](#run-1-item-2) | [Run 1](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1) |
| [全体構成 — mobile-scroll-001.png](#run-1-item-3) | [Run 1](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1) |
| [全体構成 — mobile-scroll-002.png](#run-1-item-4) | [Run 1](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1) |
| [長い名前を足元に重ねたビリーの紹介](#run-1-item-5) | [Run 1](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1) |
| [左端だけ明るい候補列と赤い布と章番号の間の黒帯](#run-1-item-6) | [Run 1](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1) |
| [長い名前を足元に重ねたビリーの紹介](#run-1-item-7) | [Run 1](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体構成 — mobile-full.png

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1)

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
- **グリッド・整列：** 白い頭部から赤い布が斜めに続き、下で足先と名前の右端が重なる。細い声優欄と説明が続く。（01. 肖像と左右送り / 02. 氏名と声優と紹介 / 03. 人物候補 / 04. SNSと配信登録 / 05. 言語・権利表記 / 06. 上端の共通バー）
- **占有率・比率：** 上端から約936pxまでが章と本文。残る約1080pxは黒い共通の末尾で、登録案内の下に運営ロゴがある。（01. 肖像と左右送り / 02. 氏名と声優と紹介 / 03. 人物候補 / 04. SNSと配信登録 / 05. 言語・権利表記 / 06. 上端の共通バー）

### 解釈（仮説）

一行名を保つ代わりに足元の色が文字の背景条件になる。

### 応用方法

最長の名前を実際に重ね、下端の減光と名前の開始位置を決める。

### 適用上の注意

右端の字と足が接近する。名前を画像に焼き込むと拡大や翻訳に弱い。

### 未観測事項

- 縦方向の境界は見える絵柄を基準にした概算。

<a name="run-1-item-2"></a>

## 全体構成 — mobile.png

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1)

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
- **グリッド・整列：** 赤い枠の先頭と、暗い二枚の小窓が斜めに並ぶ。次の窓の一部が右に残る。 赤い章の左上とマフラーの赤の間に黒い斜線と灰白の余白が入る。（01. 肖像と左右送り / 02. 氏名と声優と紹介 / 03. 人物候補 / 04. 上端の共通バー）

### 解釈（仮説）

一部だけ見せた次の窓が列の続きの手掛かりになる。

### 応用方法

次の候補を端に少し残し、選択は枠と明度で示す。

### 適用上の注意

タッチ可能範囲は切り欠きの見かけと別に検証する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-1-item-3"></a>

## 全体構成 — mobile-scroll-001.png

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1)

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

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1)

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

## 長い名前を足元に重ねたビリーの紹介

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1)

[01. 肖像と左右送り](assets/mobile-full.png) / [02. 氏名と声優と紹介](assets/mobile-full.png) / [03. 人物候補](assets/mobile-full.png) / [04. SNSと配信登録](assets/mobile-full.png) / [05. 言語・権利表記](assets/mobile-full.png)

観測・解釈・応用・制約は「全体構成 — mobile-full.png」の同一記述を参照。

関連する個別要素：長い名前を足元に重ねたビリーの紹介

<a name="run-1-item-6"></a>

## 左端だけ明るい候補列と赤い布と章番号の間の黒帯

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1)

[01. 肖像と左右送り](assets/mobile.png) / [02. 氏名と声優と紹介](assets/mobile.png) / [03. 人物候補](assets/mobile.png) / [04. 上端の共通バー](assets/mobile.png)

### 領域間の関係

赤い枠の先頭と、暗い二枚の小窓が斜めに並ぶ。次の窓の一部が右に残る。赤い章の左上とマフラーの赤の間に黒い斜線と灰白の余白が入る。

### 解釈（仮説）

一部だけ見せた次の窓が列の続きの手掛かりになる。

### 応用方法

次の候補を端に少し残し、選択は枠と明度で示す。

### 適用上の注意

タッチ可能範囲は切り欠きの見かけと別に検証する。

関連する個別要素：左端だけ明るい候補列 / 赤い布と章番号の間の黒帯

<a name="run-1-item-7"></a>

## 長い名前を足元に重ねたビリーの紹介

[Run 1・根拠と観測範囲](zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1)

要素番号 01 · 全体構成

![長い名前を足元に重ねたビリーの紹介](assets/analysis-r01-01-section-e1.png)

[元画像](assets/mobile-full.png) の切り抜き / [Element Map 01](assets/analysis-r01-e1-map.png)

### 配置の観測

#### 構図

- 白い頭部から赤い布が斜めに続き、下で足先と名前の右端が重なる。細い声優欄と説明が続く。

### 解釈（仮説）

一行名を保つ代わりに足元の色が文字の背景条件になる。

### 応用方法

最長の名前を実際に重ね、下端の減光と名前の開始位置を決める。

### 適用上の注意

右端の字と足が接近する。名前を画像に焼き込むと拡大や翻訳に弱い。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"93f39dd7-0bf0-4c27-b053-72eb6216fa3a"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — M Ja Jp Character 5Df8A916F85E0D95：デザイン分析"` |
| run_ids | `["1fe09659-9e8e-41aa-88bc-77ec49cf63cf"]` |

</details>
