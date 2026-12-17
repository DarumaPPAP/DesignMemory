# Layout — ゼンレスゾーンゼロ — Ja Jp Character B80D86903413D303：デザイン分析

[ページ概要](zenless_ja-jp-character-b80d86903413d303.md) / [分析Index](zenless_ja-jp-character-b80d86903413d303_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — desktop-full.png](#run-2-item-1) | [Run 2](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2) |
| [全体構成 — desktop.png](#run-2-item-2) | [Run 2](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2) |
| [全体構成 — desktop-scroll-001.png](#run-2-item-3) | [Run 2](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2) |
| [ビリーの縦長の像と横長の名前の釣り合い](#run-2-item-4) | [Run 2](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2) |
| [列の端を知らせる右矢印と名前の下に置く細い声優欄](#run-2-item-5) | [Run 2](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2) |
| [ビリーの縦長の像と横長の名前の釣り合い](#run-2-item-6) | [Run 2](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2) |

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## 全体構成 — desktop-full.png

[Run 2・根拠と観測範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2)

[元画像](assets/desktop-full.png)

### Layout Map

![実画像の領域](assets/analysis-r02-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r02-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | ビリーの紹介と所属 | コンテンツ |
| 02 | 候補列 | コンテンツ |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 運営ロゴ・権利表記 | コンテンツ |
| 05 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 全体の上端に共通バー。本文の順はビリーの紹介と所属、候補列、SNSと配信登録、運営ロゴ・権利表記。（01. ビリーの紹介と所属 / 02. 候補列 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **グリッド・整列：** 左は上端に届く武器と両足までの像、右は長い名前と本文。下に三つの小窓、右端に陣営マークが並ぶ。（01. ビリーの紹介と所属 / 02. 候補列 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **占有率・比率：** 上端から約786pxまでが章と本文。残る約628pxは黒い共通の末尾で、登録案内の下に運営ロゴがある。（01. ビリーの紹介と所属 / 02. 候補列 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）

### 解釈（仮説）

縦と横の長さを別の領域に分けると、頭身と名前の双方を保ちやすい。

### 応用方法

長い項目名の最大幅を先に決め、肖像の突起は見出しの反対側へ逃がす。

### 適用上の注意

武器先端が上端にかかるため全身の資料と誤認しない。

### 未観測事項

- 縦方向の境界は見える絵柄を基準にした概算。

<a name="run-2-item-2"></a>

## 全体構成 — desktop.png

[Run 2・根拠と観測範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2)

[元画像](assets/desktop.png)

[Layout Map](assets/analysis-r02-e2-layout-map.png) / [Wireframe](assets/analysis-r02-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | ビリーの紹介と所属 | コンテンツ |
| 02 | 候補列 | コンテンツ |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から0pxの表示。上端のバーの下に見えるのはビリーの紹介と所属、候補列、SNSと配信登録。（01. ビリーの紹介と所属 / 02. 候補列 / 03. SNSと配信登録 / 04. 上端の共通バー）
- **グリッド・整列：** 三枚の候補の左端に赤い選択縁があり、右外側に山形が一つある。 太い黒の名前に対し下は細い輪郭の横長カプセルで、マイク部だけ黒く反転する。（01. ビリーの紹介と所属 / 02. 候補列 / 03. SNSと配信登録 / 04. 上端の共通バー）

### 解釈（仮説）

選択位置とさらに探せる方向を別の記号で読める。

### 応用方法

送りは枠外へ出し、選択中の面に送り記号を重ねない。

### 適用上の注意

矢印を外側へ出す幅を確保し、進行方向が反転する言語でも確認する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-2-item-3"></a>

## 全体構成 — desktop-scroll-001.png

[Run 2・根拠と観測範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2)

[元画像](assets/desktop-scroll-001.png)

[Layout Map](assets/analysis-r02-e3-layout-map.png) / [Wireframe](assets/analysis-r02-e3-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | ビリーの紹介と所属 | コンテンツ |
| 02 | 候補列 | コンテンツ |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 運営ロゴ・権利表記 | コンテンツ |
| 05 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から514pxの表示。上端のバーの下に見えるのはビリーの紹介と所属、候補列、SNSと配信登録、運営ロゴ・権利表記。（01. ビリーの紹介と所属 / 02. 候補列 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **レイヤー・重なり：** 本文の上に黒帯があり、白い選択札と黄緑の配信先が同じ行に収まる。（01. ビリーの紹介と所属 / 02. 候補列 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）

### 解釈（仮説）

配信登録の明るい面と運営表記の暗い背景が、本文から共通領域へ入った目印になる。

### 応用方法

共通領域は背景を切り替え、入力を伴う部分と法務リンクを別の段にする。

### 適用上の注意

固定帯に見出しが隠れないだけの上余白を確保する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-2-item-4"></a>

## ビリーの縦長の像と横長の名前の釣り合い

[Run 2・根拠と観測範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2)

[01. ビリーの紹介と所属](assets/desktop-full.png) / [02. 候補列](assets/desktop-full.png) / [03. SNSと配信登録](assets/desktop-full.png) / [04. 運営ロゴ・権利表記](assets/desktop-full.png)

観測・解釈・応用・制約は「全体構成 — desktop-full.png」の同一記述を参照。

関連する個別要素：ビリーの縦長の像と横長の名前の釣り合い

<a name="run-2-item-5"></a>

## 列の端を知らせる右矢印と名前の下に置く細い声優欄

[Run 2・根拠と観測範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2)

[01. ビリーの紹介と所属](assets/desktop.png) / [02. 候補列](assets/desktop.png) / [03. SNSと配信登録](assets/desktop.png) / [04. 上端の共通バー](assets/desktop.png)

### 領域間の関係

三枚の候補の左端に赤い選択縁があり、右外側に山形が一つある。太い黒の名前に対し下は細い輪郭の横長カプセルで、マイク部だけ黒く反転する。

### 解釈（仮説）

選択位置とさらに探せる方向を別の記号で読める。

### 応用方法

送りは枠外へ出し、選択中の面に送り記号を重ねない。

### 適用上の注意

矢印を外側へ出す幅を確保し、進行方向が反転する言語でも確認する。

関連する個別要素：列の端を知らせる右矢印 / 名前の下に置く細い声優欄

<a name="run-2-item-6"></a>

## ビリーの縦長の像と横長の名前の釣り合い

[Run 2・根拠と観測範囲](zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2)

要素番号 01 · 全体構成

![ビリーの縦長の像と横長の名前の釣り合い](assets/analysis-r02-01-section-e1.png)

[元画像](assets/desktop-full.png) の切り抜き / [Element Map 01](assets/analysis-r02-e1-map.png)

### 配置の観測

#### 構図

- 左は上端に届く武器と両足までの像、右は長い名前と本文。下に三つの小窓、右端に陣営マークが並ぶ。

### 解釈（仮説）

縦と横の長さを別の領域に分けると、頭身と名前の双方を保ちやすい。

### 応用方法

長い項目名の最大幅を先に決め、肖像の突起は見出しの反対側へ逃がす。

### 適用上の注意

武器先端が上端にかかるため全身の資料と誤認しない。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"4c3cb172-c307-4a29-a146-129ea33b92ab"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — Ja Jp Character B80D86903413D303：デザイン分析"` |
| run_ids | `["ec78f5c3-751f-4f96-ace4-db8564630ddf"]` |

</details>
