# Layout — ゼンレスゾーンゼロ — 設定ファイル：デザイン分析

[ページ概要](zenless_ja-jp-world.md) / [分析Index](zenless_ja-jp-world_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — desktop-full-f07d5e18780ea32e.png](#run-3-item-1) | [Run 3](zenless_ja-jp-world_analysis_index.md#run-3) |
| [全体構成 — desktop-f46acd37d8f34c3b.png](#run-3-item-2) | [Run 3](zenless_ja-jp-world_analysis_index.md#run-3) |
| [全体構成 — desktop-scroll-001-0ce42b4534d142ae.png](#run-3-item-3) | [Run 3](zenless_ja-jp-world_analysis_index.md#run-3) |
| [高さと明暗で決める中央の一冊](#run-3-item-4) | [Run 3](zenless_ja-jp-world_analysis_index.md#run-3) |
| [画面端の白い矢印と暗い表紙を貫く斜めの街路](#run-3-item-5) | [Run 3](zenless_ja-jp-world_analysis_index.md#run-3) |
| [高さと明暗で決める中央の一冊](#run-3-item-6) | [Run 3](zenless_ja-jp-world_analysis_index.md#run-3) |
| [全体構成 — desktop-full.png](#run-2-item-1) | [Run 2](zenless_ja-jp-world_analysis_index.md#run-2) |
| [全体構成 — desktop.png](#run-2-item-2) | [Run 2](zenless_ja-jp-world_analysis_index.md#run-2) |
| [全体構成 — desktop-scroll-001.png](#run-2-item-3) | [Run 2](zenless_ja-jp-world_analysis_index.md#run-2) |
| [中央と左右の表紙に大きさと明暗の差を付ける](#run-2-item-4) | [Run 2](zenless_ja-jp-world_analysis_index.md#run-2) |
| [背景から独立した左右の送りと表紙を斜めに抜く細い窓](#run-2-item-5) | [Run 2](zenless_ja-jp-world_analysis_index.md#run-2) |
| [中央と左右の表紙に大きさと明暗の差を付ける](#run-2-item-6) | [Run 2](zenless_ja-jp-world_analysis_index.md#run-2) |

<a name="run-3"></a>
<a name="run-3-item-1"></a>

## 全体構成 — desktop-full-f07d5e18780ea32e.png

[Run 3・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-3)

[元画像](assets/desktop-full-f07d5e18780ea32e.png)

### Layout Map

![実画像の領域](assets/analysis-r03-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r03-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 中央表紙と左右の候補 | コンテンツ |
| 02 | 背景の余白 | 余白 |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 運営ロゴ・権利表記 | コンテンツ |
| 05 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 全体の上端に共通バー。本文の順は中央表紙と左右の候補、背景の余白、SNSと配信登録、運営ロゴ・権利表記。（01. 中央表紙と左右の候補 / 02. 背景の余白 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **グリッド・整列：** 中央は高さ約545pxで左右は約375px。左右の矢印は外縁に離れ、背景の街路がぼける。（01. 中央表紙と左右の候補 / 02. 背景の余白 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **占有率・比率：** 上端から約898pxまでが章と本文。残る約630pxは黒い共通の末尾で、登録案内の下に運営ロゴがある。（01. 中央表紙と左右の候補 / 02. 背景の余白 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）

### 解釈（仮説）

最も明るく背の高い表紙の次に二番手が見える。矢印を外に置くと表紙を遮らない。

### 応用方法

商品を三点まで並べ、中央は高さと明暗を同時に変え、左右にも題名が読める幅を残す。

### 適用上の注意

隣の候補を暗くしすぎると内容を予想できない。

### 未観測事項

- 縦方向の境界は見える絵柄を基準にした概算。

<a name="run-3-item-2"></a>

## 全体構成 — desktop-f46acd37d8f34c3b.png

[Run 3・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-3)

[元画像](assets/desktop-f46acd37d8f34c3b.png)

[Layout Map](assets/analysis-r03-e2-layout-map.png) / [Wireframe](assets/analysis-r03-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 中央表紙と左右の候補 | コンテンツ |
| 02 | 背景の余白 | 余白 |
| 03 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から0pxの表示。上端のバーの下に見えるのは中央表紙と左右の候補、背景の余白。（01. 中央表紙と左右の候補 / 02. 背景の余白 / 03. 上端の共通バー）
- **グリッド・整列：** 白い右矢印を黒いカプセル形が囲い、中央の表紙と高さがほぼ揃う。 黒い表紙に白い英字、黄緑の短い和文。右上がりの複数の窓の中に街路が見える。（01. 中央表紙と左右の候補 / 02. 背景の余白 / 03. 上端の共通バー）

### 解釈（仮説）

細部の多い背景でも送る方向を輪郭から拾える。

### 応用方法

絵に矢印を直接載せず無彩色の小面積を敷く。

### 適用上の注意

左右の操作点が遠いため短い反復操作には移動距離の確認が必要。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-3-item-3"></a>

## 全体構成 — desktop-scroll-001-0ce42b4534d142ae.png

[Run 3・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-3)

[元画像](assets/desktop-scroll-001-0ce42b4534d142ae.png)

[Layout Map](assets/analysis-r03-e3-layout-map.png) / [Wireframe](assets/analysis-r03-e3-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 中央表紙と左右の候補 | コンテンツ |
| 02 | 背景の余白 | 余白 |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 運営ロゴ・権利表記 | コンテンツ |
| 05 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から628pxの表示。上端のバーの下に見えるのは中央表紙と左右の候補、背景の余白、SNSと配信登録、運営ロゴ・権利表記。（01. 中央表紙と左右の候補 / 02. 背景の余白 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **レイヤー・重なり：** 本文の上に黒帯があり、白い選択札と黄緑の配信先が同じ行に収まる。（01. 中央表紙と左右の候補 / 02. 背景の余白 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）

### 解釈（仮説）

配信登録の明るい面と運営表記の暗い背景が、本文から共通領域へ入った目印になる。

### 応用方法

共通領域は背景を切り替え、入力を伴う部分と法務リンクを別の段にする。

### 適用上の注意

固定帯に見出しが隠れないだけの上余白を確保する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-3-item-4"></a>

## 高さと明暗で決める中央の一冊

[Run 3・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-3)

[01. 中央表紙と左右の候補](assets/desktop-full-f07d5e18780ea32e.png) / [02. 背景の余白](assets/desktop-full-f07d5e18780ea32e.png) / [03. SNSと配信登録](assets/desktop-full-f07d5e18780ea32e.png) / [04. 運営ロゴ・権利表記](assets/desktop-full-f07d5e18780ea32e.png)

観測・解釈・応用・制約は「全体構成 — desktop-full-f07d5e18780ea32e.png」の同一記述を参照。

関連する個別要素：高さと明暗で決める中央の一冊

<a name="run-3-item-5"></a>

## 画面端の白い矢印と暗い表紙を貫く斜めの街路

[Run 3・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-3)

[01. 中央表紙と左右の候補](assets/desktop-f46acd37d8f34c3b.png) / [02. 背景の余白](assets/desktop-f46acd37d8f34c3b.png) / [03. 上端の共通バー](assets/desktop-f46acd37d8f34c3b.png)

### 領域間の関係

白い右矢印を黒いカプセル形が囲い、中央の表紙と高さがほぼ揃う。黒い表紙に白い英字、黄緑の短い和文。右上がりの複数の窓の中に街路が見える。

### 解釈（仮説）

細部の多い背景でも送る方向を輪郭から拾える。

### 応用方法

絵に矢印を直接載せず無彩色の小面積を敷く。

### 適用上の注意

左右の操作点が遠いため短い反復操作には移動距離の確認が必要。

関連する個別要素：画面端の白い矢印 / 暗い表紙を貫く斜めの街路

<a name="run-3-item-6"></a>

## 高さと明暗で決める中央の一冊

[Run 3・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-3)

要素番号 01 · 全体構成

![高さと明暗で決める中央の一冊](assets/analysis-r03-01-section-e1.png)

[元画像](assets/desktop-full-f07d5e18780ea32e.png) の切り抜き / [Element Map 01](assets/analysis-r03-e1-map.png)

### 配置の観測

#### 構図

- 中央は高さ約545pxで左右は約375px。左右の矢印は外縁に離れ、背景の街路がぼける。

### 解釈（仮説）

最も明るく背の高い表紙の次に二番手が見える。矢印を外に置くと表紙を遮らない。

### 応用方法

商品を三点まで並べ、中央は高さと明暗を同時に変え、左右にも題名が読める幅を残す。

### 適用上の注意

隣の候補を暗くしすぎると内容を予想できない。

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## 全体構成 — desktop-full.png

[Run 2・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-2)

[元画像](assets/desktop-full.png)

### Layout Map

![実画像の領域](assets/analysis-r02-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r02-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 三枚の表紙と左右送り | コンテンツ |
| 02 | 背景の余白 | 余白 |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 運営ロゴ・権利表記 | コンテンツ |
| 05 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 全体の上端に共通バー。本文の順は三枚の表紙と左右送り、背景の余白、SNSと配信登録、運営ロゴ・権利表記。（01. 三枚の表紙と左右送り / 02. 背景の余白 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **グリッド・整列：** 中央は大きく明るいBANGBOO、左右は小さく暗い表紙。外側に白い矢印があり、下のぼけた背景を挟んでフッターに切り替わる。（01. 三枚の表紙と左右送り / 02. 背景の余白 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **占有率・比率：** 上端から約900pxまでが章と本文。残る約628pxは黒い共通の末尾で、登録案内の下に運営ロゴがある。（01. 三枚の表紙と左右送り / 02. 背景の余白 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）

### 解釈（仮説）

中心から外へ表紙、候補、送りの三段を作り、周辺の情報量を抑えている。

### 応用方法

隣接候補を中央と同じ高さの軸に置き、幅と明度を下げる。送りはその外側に置く。

### 適用上の注意

左右を暗くし過ぎるとタイトルを読めない。候補名が比較に必要な場合は別欄を設ける。

### 未観測事項

- 縦方向の境界は見える絵柄を基準にした概算。

<a name="run-2-item-2"></a>

## 全体構成 — desktop.png

[Run 2・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-2)

[元画像](assets/desktop.png)

[Layout Map](assets/analysis-r02-e2-layout-map.png) / [Wireframe](assets/analysis-r02-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 三枚の表紙と左右送り | コンテンツ |
| 02 | 背景の余白 | 余白 |
| 03 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から0pxの表示。上端のバーの下に見えるのは三枚の表紙と左右送り、背景の余白。（01. 三枚の表紙と左右送り / 02. 背景の余白 / 03. 上端の共通バー）
- **グリッド・整列：** 左右の端に黒い丸端の面と白い矢印がある。中央には表紙がある。 黒い面の左上に白い大文字、その下に黄緑の和名。右上から左下へ街の絵が帯状に見える。（01. 三枚の表紙と左右送り / 02. 背景の余白 / 03. 上端の共通バー）

### 解釈（仮説）

送り先と操作位置を区別できる。

### 応用方法

背景の色が変わる場所でも矢印の直下に無彩色の面を保つ。

### 適用上の注意

外周に十分な余白を取り、カードのクリック領域と重ねない。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-2-item-3"></a>

## 全体構成 — desktop-scroll-001.png

[Run 2・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-2)

[元画像](assets/desktop-scroll-001.png)

[Layout Map](assets/analysis-r02-e3-layout-map.png) / [Wireframe](assets/analysis-r02-e3-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 三枚の表紙と左右送り | コンテンツ |
| 02 | 背景の余白 | 余白 |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 運営ロゴ・権利表記 | コンテンツ |
| 05 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から628pxの表示。上端のバーの下に見えるのは三枚の表紙と左右送り、背景の余白、SNSと配信登録、運営ロゴ・権利表記。（01. 三枚の表紙と左右送り / 02. 背景の余白 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **レイヤー・重なり：** 本文の上に黒帯があり、白い選択札と黄緑の配信先が同じ行に収まる。（01. 三枚の表紙と左右送り / 02. 背景の余白 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）

### 解釈（仮説）

配信登録の明るい面と運営表記の暗い背景が、本文から共通領域へ入った目印になる。

### 応用方法

共通領域は背景を切り替え、入力を伴う部分と法務リンクを別の段にする。

### 適用上の注意

固定帯に見出しが隠れないだけの上余白を確保する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-2-item-4"></a>

## 中央と左右の表紙に大きさと明暗の差を付ける

[Run 2・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-2)

[01. 三枚の表紙と左右送り](assets/desktop-full.png) / [02. 背景の余白](assets/desktop-full.png) / [03. SNSと配信登録](assets/desktop-full.png) / [04. 運営ロゴ・権利表記](assets/desktop-full.png)

観測・解釈・応用・制約は「全体構成 — desktop-full.png」の同一記述を参照。

関連する個別要素：中央と左右の表紙に大きさと明暗の差を付ける

<a name="run-2-item-5"></a>

## 背景から独立した左右の送りと表紙を斜めに抜く細い窓

[Run 2・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-2)

[01. 三枚の表紙と左右送り](assets/desktop.png) / [02. 背景の余白](assets/desktop.png) / [03. 上端の共通バー](assets/desktop.png)

### 領域間の関係

左右の端に黒い丸端の面と白い矢印がある。中央には表紙がある。黒い面の左上に白い大文字、その下に黄緑の和名。右上から左下へ街の絵が帯状に見える。

### 解釈（仮説）

送り先と操作位置を区別できる。

### 応用方法

背景の色が変わる場所でも矢印の直下に無彩色の面を保つ。

### 適用上の注意

外周に十分な余白を取り、カードのクリック領域と重ねない。

関連する個別要素：背景から独立した左右の送り / 表紙を斜めに抜く細い窓

<a name="run-2-item-6"></a>

## 中央と左右の表紙に大きさと明暗の差を付ける

[Run 2・根拠と観測範囲](zenless_ja-jp-world_analysis_index.md#run-2)

要素番号 01 · 全体構成

![中央と左右の表紙に大きさと明暗の差を付ける](assets/analysis-r02-01-section-e1.png)

[元画像](assets/desktop-full.png) の切り抜き / [Element Map 01](assets/analysis-r02-e1-map.png)

### 配置の観測

#### 構図

- 中央は大きく明るいBANGBOO、左右は小さく暗い表紙。外側に白い矢印があり、下のぼけた背景を挟んでフッターに切り替わる。

### 解釈（仮説）

中心から外へ表紙、候補、送りの三段を作り、周辺の情報量を抑えている。

### 応用方法

隣接候補を中央と同じ高さの軸に置き、幅と明度を下げる。送りはその外側に置く。

### 適用上の注意

左右を暗くし過ぎるとタイトルを読めない。候補名が比較に必要な場合は別欄を設ける。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"47bc1563-0848-4a79-b5e7-aff16e6ab8d7"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — 設定ファイル：デザイン分析"` |
| run_ids | `["2c17112c-6590-4377-9baa-dc4876a636be","cfb3a0fa-0eee-4039-8736-a83f43a601ec"]` |

</details>
