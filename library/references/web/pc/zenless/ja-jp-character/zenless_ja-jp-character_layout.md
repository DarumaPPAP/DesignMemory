# Layout — ゼンレスゾーンゼロ — ニコ・デマラ：デザイン分析

[ページ概要](zenless_ja-jp-character.md) / [分析Index](zenless_ja-jp-character_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — desktop-full-19bfb13f9b7f6440.png](#run-3-item-1) | [Run 3](zenless_ja-jp-character_analysis_index.md#run-3) |
| [全体構成 — desktop-6e26d951ae875eeb.png](#run-3-item-2) | [Run 3](zenless_ja-jp-character_analysis_index.md#run-3) |
| [全体構成 — desktop-scroll-001-98035af07312d65a.png](#run-3-item-3) | [Run 3](zenless_ja-jp-character_analysis_index.md#run-3) |
| [大判の人物と二方向の選択軸](#run-3-item-4) | [Run 3](zenless_ja-jp-character_analysis_index.md#run-3) |
| [中央の顔だけ明るい三連窓と章札と右下の三角形に同じ桃色](#run-3-item-5) | [Run 3](zenless_ja-jp-character_analysis_index.md#run-3) |
| [大判の人物と二方向の選択軸](#run-3-item-6) | [Run 3](zenless_ja-jp-character_analysis_index.md#run-3) |
| [全体構成 — desktop-full.png](#run-2-item-1) | [Run 2](zenless_ja-jp-character_analysis_index.md#run-2) |
| [全体構成 — desktop.png](#run-2-item-2) | [Run 2](zenless_ja-jp-character_analysis_index.md#run-2) |
| [全体構成 — desktop-scroll-001.png](#run-2-item-3) | [Run 2](zenless_ja-jp-character_analysis_index.md#run-2) |
| [ニコの肖像と陣営列に挟まれた紹介欄](#run-2-item-4) | [Run 2](zenless_ja-jp-character_analysis_index.md#run-2) |
| [ニコを示す中央の斜め窓と黒い斜面から抜けるピンクの髪](#run-2-item-5) | [Run 2](zenless_ja-jp-character_analysis_index.md#run-2) |
| [ニコの肖像と陣営列に挟まれた紹介欄](#run-2-item-6) | [Run 2](zenless_ja-jp-character_analysis_index.md#run-2) |

<a name="run-3"></a>
<a name="run-3-item-1"></a>

## 全体構成 — desktop-full-19bfb13f9b7f6440.png

[Run 3・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-3)

[元画像](assets/desktop-full-19bfb13f9b7f6440.png)

### Layout Map

![実画像の領域](assets/analysis-r03-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r03-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 肖像と紹介文 | コンテンツ |
| 02 | 候補と選択中の陣営 | コンテンツ |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 運営ロゴ・権利表記 | コンテンツ |
| 05 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 全体の上端に共通バー。本文の順は肖像と紹介文、候補と選択中の陣営、SNSと配信登録、運営ロゴ・権利表記。（01. 肖像と紹介文 / 02. 候補と選択中の陣営 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **グリッド・整列：** 左半分に縦長の人物、右半分に名前と紹介文。右端の紋章列が本文下の顔列と直交する。（01. 肖像と紹介文 / 02. 候補と選択中の陣営 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **占有率・比率：** 上端から約786pxまでが章と本文。残る約628pxは黒い共通の末尾で、登録案内の下に運営ロゴがある。（01. 肖像と紹介文 / 02. 候補と選択中の陣営 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）

### 解釈（仮説）

目の高さから横に名前を追い、文章を読み終えた位置で同じ所属の候補を見比べられる。

### 応用方法

所属が多い図鑑では上位分類を外縁に、同じ分類の候補を説明直下に置く。

### 適用上の注意

長い説明が候補列に届くと二つの探索方向が分離しない。

### 未観測事項

- 縦方向の境界は見える絵柄を基準にした概算。

<a name="run-3-item-2"></a>

## 全体構成 — desktop-6e26d951ae875eeb.png

[Run 3・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-3)

[元画像](assets/desktop-6e26d951ae875eeb.png)

[Layout Map](assets/analysis-r03-e2-layout-map.png) / [Wireframe](assets/analysis-r03-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 肖像と紹介文 | コンテンツ |
| 02 | 候補と選択中の陣営 | コンテンツ |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から0pxの表示。上端のバーの下に見えるのは肖像と紹介文、候補と選択中の陣営、SNSと配信登録。（01. 肖像と紹介文 / 02. 候補と選択中の陣営 / 03. SNSと配信登録 / 04. 上端の共通バー）
- **グリッド・整列：** 右下に同形の傾いた三枚。中央だけピンクの髪と目が明るく、両隣は暗い。 左上の02と右下の隅は薄桃色で、人物の髪も同系色。黒い斜面が札を囲う。（01. 肖像と紹介文 / 02. 候補と選択中の陣営 / 03. SNSと配信登録 / 04. 上端の共通バー）

### 解釈（仮説）

候補を消さずに大判との対応を顔で照合できる。

### 応用方法

選択中だけ原色を保ち、他候補にも顔の輪郭を残す。

### 適用上の注意

暗い絵同士では境界線やマークを併用する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-3-item-3"></a>

## 全体構成 — desktop-scroll-001-98035af07312d65a.png

[Run 3・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-3)

[元画像](assets/desktop-scroll-001-98035af07312d65a.png)

[Layout Map](assets/analysis-r03-e3-layout-map.png) / [Wireframe](assets/analysis-r03-e3-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 肖像と紹介文 | コンテンツ |
| 02 | 候補と選択中の陣営 | コンテンツ |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 運営ロゴ・権利表記 | コンテンツ |
| 05 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から514pxの表示。上端のバーの下に見えるのは肖像と紹介文、候補と選択中の陣営、SNSと配信登録、運営ロゴ・権利表記。（01. 肖像と紹介文 / 02. 候補と選択中の陣営 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **レイヤー・重なり：** 本文の上に黒帯があり、白い選択札と黄緑の配信先が同じ行に収まる。（01. 肖像と紹介文 / 02. 候補と選択中の陣営 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）

### 解釈（仮説）

配信登録の明るい面と運営表記の暗い背景が、本文から共通領域へ入った目印になる。

### 応用方法

共通領域は背景を切り替え、入力を伴う部分と法務リンクを別の段にする。

### 適用上の注意

固定帯に見出しが隠れないだけの上余白を確保する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-3-item-4"></a>

## 大判の人物と二方向の選択軸

[Run 3・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-3)

[01. 肖像と紹介文](assets/desktop-full-19bfb13f9b7f6440.png) / [02. 候補と選択中の陣営](assets/desktop-full-19bfb13f9b7f6440.png) / [03. SNSと配信登録](assets/desktop-full-19bfb13f9b7f6440.png) / [04. 運営ロゴ・権利表記](assets/desktop-full-19bfb13f9b7f6440.png)

観測・解釈・応用・制約は「全体構成 — desktop-full-19bfb13f9b7f6440.png」の同一記述を参照。

関連する個別要素：大判の人物と二方向の選択軸

<a name="run-3-item-5"></a>

## 中央の顔だけ明るい三連窓と章札と右下の三角形に同じ桃色

[Run 3・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-3)

[01. 肖像と紹介文](assets/desktop-6e26d951ae875eeb.png) / [02. 候補と選択中の陣営](assets/desktop-6e26d951ae875eeb.png) / [03. SNSと配信登録](assets/desktop-6e26d951ae875eeb.png) / [04. 上端の共通バー](assets/desktop-6e26d951ae875eeb.png)

### 領域間の関係

右下に同形の傾いた三枚。中央だけピンクの髪と目が明るく、両隣は暗い。左上の02と右下の隅は薄桃色で、人物の髪も同系色。黒い斜面が札を囲う。

### 解釈（仮説）

候補を消さずに大判との対応を顔で照合できる。

### 応用方法

選択中だけ原色を保ち、他候補にも顔の輪郭を残す。

### 適用上の注意

暗い絵同士では境界線やマークを併用する。

関連する個別要素：中央の顔だけ明るい三連窓 / 章札と右下の三角形に同じ桃色

<a name="run-3-item-6"></a>

## 大判の人物と二方向の選択軸

[Run 3・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-3)

要素番号 01 · 全体構成

![大判の人物と二方向の選択軸](assets/analysis-r03-01-section-e1.png)

[元画像](assets/desktop-full-19bfb13f9b7f6440.png) の切り抜き / [Element Map 01](assets/analysis-r03-e1-map.png)

### 配置の観測

#### 構図

- 左半分に縦長の人物、右半分に名前と紹介文。右端の紋章列が本文下の顔列と直交する。

### 解釈（仮説）

目の高さから横に名前を追い、文章を読み終えた位置で同じ所属の候補を見比べられる。

### 応用方法

所属が多い図鑑では上位分類を外縁に、同じ分類の候補を説明直下に置く。

### 適用上の注意

長い説明が候補列に届くと二つの探索方向が分離しない。

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## 全体構成 — desktop-full.png

[Run 2・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-2)

[元画像](assets/desktop-full.png)

### Layout Map

![実画像の領域](assets/analysis-r02-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r02-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | ニコの紹介と所属 | コンテンツ |
| 02 | 候補列 | コンテンツ |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 運営ロゴ・権利表記 | コンテンツ |
| 05 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 全体の上端に共通バー。本文の順はニコの紹介と所属、候補列、SNSと配信登録、運営ロゴ・権利表記。（01. ニコの紹介と所属 / 02. 候補列 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **グリッド・整列：** 左の立ち絵、中央右の紹介、右端の暗い陣営列の三つに分かれる。立ち絵の足先は候補列と同じ高さまで下がる。（01. ニコの紹介と所属 / 02. 候補列 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **占有率・比率：** 上端から約786pxまでが章と本文。残る約628pxは黒い共通の末尾で、登録案内の下に運営ロゴがある。（01. ニコの紹介と所属 / 02. 候補列 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）

### 解釈（仮説）

人物を大きく残しながら所属の切替と同じ陣営の候補を異なる軸で探せる。

### 応用方法

親分類は縦、同列候補は横に置き、詳細の本文を両者の交点の内側へ置く。

### 適用上の注意

陣営列に横幅を使うので本文の行長と名前の折返しを確認する。

### 未観測事項

- 縦方向の境界は見える絵柄を基準にした概算。

<a name="run-2-item-2"></a>

## 全体構成 — desktop.png

[Run 2・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-2)

[元画像](assets/desktop.png)

[Layout Map](assets/analysis-r02-e2-layout-map.png) / [Wireframe](assets/analysis-r02-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | ニコの紹介と所属 | コンテンツ |
| 02 | 候補列 | コンテンツ |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から0pxの表示。上端のバーの下に見えるのはニコの紹介と所属、候補列、SNSと配信登録。（01. ニコの紹介と所属 / 02. 候補列 / 03. SNSと配信登録 / 04. 上端の共通バー）
- **グリッド・整列：** 平行四辺形の小窓が三枚。中央だけ顔が明るくピンクの縁がある。 左端のピンクの章札に続いて暗い斜線の面があり、その境界に明るい髪と黒いケースが重なる。（01. ニコの紹介と所属 / 02. 候補列 / 03. SNSと配信登録 / 04. 上端の共通バー）

### 解釈（仮説）

視線を大きな立ち絵から同じ色の小窓へ戻せる。

### 応用方法

顔の中心を切り出し範囲内に保ち、選択時は縁と明度を同時に変える。

### 適用上の注意

小さい表示で隣の人物を判別できる明るさを残す。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-2-item-3"></a>

## 全体構成 — desktop-scroll-001.png

[Run 2・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-2)

[元画像](assets/desktop-scroll-001.png)

[Layout Map](assets/analysis-r02-e3-layout-map.png) / [Wireframe](assets/analysis-r02-e3-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | ニコの紹介と所属 | コンテンツ |
| 02 | 候補列 | コンテンツ |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 運営ロゴ・権利表記 | コンテンツ |
| 05 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から514pxの表示。上端のバーの下に見えるのはニコの紹介と所属、候補列、SNSと配信登録、運営ロゴ・権利表記。（01. ニコの紹介と所属 / 02. 候補列 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **レイヤー・重なり：** 本文の上に黒帯があり、白い選択札と黄緑の配信先が同じ行に収まる。（01. ニコの紹介と所属 / 02. 候補列 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）

### 解釈（仮説）

配信登録の明るい面と運営表記の暗い背景が、本文から共通領域へ入った目印になる。

### 応用方法

共通領域は背景を切り替え、入力を伴う部分と法務リンクを別の段にする。

### 適用上の注意

固定帯に見出しが隠れないだけの上余白を確保する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-2-item-4"></a>

## ニコの肖像と陣営列に挟まれた紹介欄

[Run 2・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-2)

[01. ニコの紹介と所属](assets/desktop-full.png) / [02. 候補列](assets/desktop-full.png) / [03. SNSと配信登録](assets/desktop-full.png) / [04. 運営ロゴ・権利表記](assets/desktop-full.png)

観測・解釈・応用・制約は「全体構成 — desktop-full.png」の同一記述を参照。

関連する個別要素：ニコの肖像と陣営列に挟まれた紹介欄

<a name="run-2-item-5"></a>

## ニコを示す中央の斜め窓と黒い斜面から抜けるピンクの髪

[Run 2・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-2)

[01. ニコの紹介と所属](assets/desktop.png) / [02. 候補列](assets/desktop.png) / [03. SNSと配信登録](assets/desktop.png) / [04. 上端の共通バー](assets/desktop.png)

### 領域間の関係

平行四辺形の小窓が三枚。中央だけ顔が明るくピンクの縁がある。左端のピンクの章札に続いて暗い斜線の面があり、その境界に明るい髪と黒いケースが重なる。

### 解釈（仮説）

視線を大きな立ち絵から同じ色の小窓へ戻せる。

### 応用方法

顔の中心を切り出し範囲内に保ち、選択時は縁と明度を同時に変える。

### 適用上の注意

小さい表示で隣の人物を判別できる明るさを残す。

関連する個別要素：ニコを示す中央の斜め窓 / 黒い斜面から抜けるピンクの髪

<a name="run-2-item-6"></a>

## ニコの肖像と陣営列に挟まれた紹介欄

[Run 2・根拠と観測範囲](zenless_ja-jp-character_analysis_index.md#run-2)

要素番号 01 · 全体構成

![ニコの肖像と陣営列に挟まれた紹介欄](assets/analysis-r02-01-section-e1.png)

[元画像](assets/desktop-full.png) の切り抜き / [Element Map 01](assets/analysis-r02-e1-map.png)

### 配置の観測

#### 構図

- 左の立ち絵、中央右の紹介、右端の暗い陣営列の三つに分かれる。立ち絵の足先は候補列と同じ高さまで下がる。

### 解釈（仮説）

人物を大きく残しながら所属の切替と同じ陣営の候補を異なる軸で探せる。

### 応用方法

親分類は縦、同列候補は横に置き、詳細の本文を両者の交点の内側へ置く。

### 適用上の注意

陣営列に横幅を使うので本文の行長と名前の折返しを確認する。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"cfa02c53-4d36-4059-808f-fa4fc0469b95"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — ニコ・デマラ：デザイン分析"` |
| run_ids | `["4c56a6ea-0b65-4f5a-a86f-4f5b2b679a47","38b314a4-a132-46c7-9590-e62f06ac00e7"]` |

</details>
