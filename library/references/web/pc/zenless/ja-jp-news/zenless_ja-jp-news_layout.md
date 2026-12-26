# Layout — ゼンレスゾーンゼロ — ニュース情報：デザイン分析

[ページ概要](zenless_ja-jp-news.md) / [分析Index](zenless_ja-jp-news_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — desktop-full-884a8b982840c952.png](#run-3-item-1) | [Run 3](zenless_ja-jp-news_analysis_index.md#run-3) |
| [全体構成 — desktop-b8cbf2d130e5af91.png](#run-3-item-2) | [Run 3](zenless_ja-jp-news_analysis_index.md#run-3) |
| [全体構成 — desktop-scroll-001-bae47f3f89dfc0e5.png](#run-3-item-3) | [Run 3](zenless_ja-jp-news_analysis_index.md#run-3) |
| [全体構成 — desktop-scroll-002-6f413c813eb2b7f3.png](#run-3-item-4) | [Run 3](zenless_ja-jp-news_analysis_index.md#run-3) |
| [大判の予告から九件の比較へ](#run-3-item-5) | [Run 3](zenless_ja-jp-news_analysis_index.md#run-3) |
| [四分類の細い黒帯と見出しが空白に沈む二重の章名](#run-3-item-6) | [Run 3](zenless_ja-jp-news_analysis_index.md#run-3) |
| [大判の予告から九件の比較へ](#run-3-item-7) | [Run 3](zenless_ja-jp-news_analysis_index.md#run-3) |
| [全体構成 — desktop-full.png](#run-2-item-1) | [Run 2](zenless_ja-jp-news_analysis_index.md#run-2) |
| [全体構成 — desktop.png](#run-2-item-2) | [Run 2](zenless_ja-jp-news_analysis_index.md#run-2) |
| [全体構成 — desktop-scroll-001.png](#run-2-item-3) | [Run 2](zenless_ja-jp-news_analysis_index.md#run-2) |
| [全体構成 — desktop-scroll-002.png](#run-2-item-4) | [Run 2](zenless_ja-jp-news_analysis_index.md#run-2) |
| [大きな予告と三列の記事を左端で揃える](#run-2-item-5) | [Run 2](zenless_ja-jp-news_analysis_index.md#run-2) |
| [黒帯に浮く最新の白い札と特集写真に残る対角の角](#run-2-item-6) | [Run 2](zenless_ja-jp-news_analysis_index.md#run-2) |
| [大きな予告と三列の記事を左端で揃える](#run-2-item-7) | [Run 2](zenless_ja-jp-news_analysis_index.md#run-2) |

<a name="run-3"></a>
<a name="run-3-item-1"></a>

## 全体構成 — desktop-full-884a8b982840c952.png

[Run 3・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-3)

[元画像](assets/desktop-full-884a8b982840c952.png)

### Layout Map

![実画像の領域](assets/analysis-r03-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r03-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 見出しと大判 | コンテンツ |
| 02 | 分類と記事九件 | コンテンツ |
| 03 | ページ移動 | コンテンツ |
| 04 | SNSと配信登録 | 操作・案内 |
| 05 | 運営ロゴ・権利表記 | コンテンツ |
| 06 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 全体の上端に共通バー。本文の順は見出しと大判、分類と記事九件、ページ移動、SNSと配信登録、運営ロゴ・権利表記。（01. 見出しと大判 / 02. 分類と記事九件 / 03. ページ移動 / 04. SNSと配信登録 / 05. 運営ロゴ・権利表記 / 06. 上端の共通バー）
- **グリッド・整列：** 大判二枚の右に三枚目の一部。下は三列三段で、各画像の下に日付と分類、記事名が並ぶ。（01. 見出しと大判 / 02. 分類と記事九件 / 03. ページ移動 / 04. SNSと配信登録 / 05. 運営ロゴ・権利表記 / 06. 上端の共通バー）
- **占有率・比率：** 上端から約1664pxまでが章と本文。残る約630pxは黒い共通の末尾で、登録案内の下に運営ロゴがある。（01. 見出しと大判 / 02. 分類と記事九件 / 03. ページ移動 / 04. SNSと配信登録 / 05. 運営ロゴ・権利表記 / 06. 上端の共通バー）

### 解釈（仮説）

上は続きを意識させ、下は同じ列幅で見出しの行頭を拾える。

### 応用方法

大判列と一覧で左端を揃え、右端の切れは送れる大判だけに使う。

### 適用上の注意

一覧まで右端が欠けると記事の比較が途中で止まる。

### 未観測事項

- 縦方向の境界は見える絵柄を基準にした概算。

<a name="run-3-item-2"></a>

## 全体構成 — desktop-b8cbf2d130e5af91.png

[Run 3・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-3)

[元画像](assets/desktop-b8cbf2d130e5af91.png)

[Layout Map](assets/analysis-r03-e2-layout-map.png) / [Wireframe](assets/analysis-r03-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 見出しと大判 | コンテンツ |
| 02 | 分類と記事九件 | コンテンツ |
| 03 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から0pxの表示。上端のバーの下に見えるのは見出しと大判、分類と記事九件。（01. 見出しと大判 / 02. 分類と記事九件 / 03. 上端の共通バー）
- **グリッド・整列：** 黒帯左端の最新だけが白い平行四辺形。残る三項目は黒地の白文字。 左は黄緑に黒い04と和文。右上は淡い灰色の大きなNEWS &amp; INFO。（01. 見出しと大判 / 02. 分類と記事九件 / 03. 上端の共通バー）

### 解釈（仮説）

一つの操作群の中で現在地を地の反転で発見できる。

### 応用方法

帯の外周は連続させたまま選択位置に明るい面を置く。

### 適用上の注意

一時強調も同色の場合は解除後の現在地を確認できる時間を確保する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-3-item-3"></a>

## 全体構成 — desktop-scroll-001-bae47f3f89dfc0e5.png

[Run 3・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-3)

[元画像](assets/desktop-scroll-001-bae47f3f89dfc0e5.png)

[Layout Map](assets/analysis-r03-e3-layout-map.png) / [Wireframe](assets/analysis-r03-e3-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 分類と記事九件 | コンテンツ |
| 02 | ページ移動 | コンテンツ |
| 03 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から720pxの表示。上端のバーの下に見えるのは分類と記事九件、ページ移動。（01. 分類と記事九件 / 02. ページ移動 / 03. 上端の共通バー）
- **レイヤー・重なり：** 本文の上に黒帯があり、白い選択札と黄緑の配信先が同じ行に収まる。（01. 分類と記事九件 / 02. ページ移動 / 03. 上端の共通バー）

### 解釈（仮説）

異なる内容が上端に来ても、同じ位置の操作部から章移動の入口を探せる。

### 応用方法

本文を送った位置でも上端に現在地か移動手段を残す。

### 適用上の注意

固定帯に見出しが隠れないだけの上余白を確保する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-3-item-4"></a>

## 全体構成 — desktop-scroll-002-6f413c813eb2b7f3.png

[Run 3・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-3)

[元画像](assets/desktop-scroll-002-6f413c813eb2b7f3.png)

[Layout Map](assets/analysis-r03-e4-layout-map.png) / [Wireframe](assets/analysis-r03-e4-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 分類と記事九件 | コンテンツ |
| 02 | ページ移動 | コンテンツ |
| 03 | SNSと配信登録 | 操作・案内 |
| 04 | 運営ロゴ・権利表記 | コンテンツ |
| 05 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から1394pxの表示。上端のバーの下に見えるのは分類と記事九件、ページ移動、SNSと配信登録、運営ロゴ・権利表記。（01. 分類と記事九件 / 02. ページ移動 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）
- **レイヤー・重なり：** 本文の上に黒帯があり、白い選択札と黄緑の配信先が同じ行に収まる。（01. 分類と記事九件 / 02. ページ移動 / 03. SNSと配信登録 / 04. 運営ロゴ・権利表記 / 05. 上端の共通バー）

### 解釈（仮説）

配信登録の明るい面と運営表記の暗い背景が、本文から共通領域へ入った目印になる。

### 応用方法

共通領域は背景を切り替え、入力を伴う部分と法務リンクを別の段にする。

### 適用上の注意

固定帯に見出しが隠れないだけの上余白を確保する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-3-item-5"></a>

## 大判の予告から九件の比較へ

[Run 3・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-3)

[01. 見出しと大判](assets/desktop-full-884a8b982840c952.png) / [02. 分類と記事九件](assets/desktop-full-884a8b982840c952.png) / [03. ページ移動](assets/desktop-full-884a8b982840c952.png) / [04. SNSと配信登録](assets/desktop-full-884a8b982840c952.png) / [05. 運営ロゴ・権利表記](assets/desktop-full-884a8b982840c952.png)

観測・解釈・応用・制約は「全体構成 — desktop-full-884a8b982840c952.png」の同一記述を参照。

関連する個別要素：大判の予告から九件の比較へ

<a name="run-3-item-6"></a>

## 四分類の細い黒帯と見出しが空白に沈む二重の章名

[Run 3・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-3)

[01. 見出しと大判](assets/desktop-b8cbf2d130e5af91.png) / [02. 分類と記事九件](assets/desktop-b8cbf2d130e5af91.png) / [03. 上端の共通バー](assets/desktop-b8cbf2d130e5af91.png)

### 領域間の関係

黒帯左端の最新だけが白い平行四辺形。残る三項目は黒地の白文字。左は黄緑に黒い04と和文。右上は淡い灰色の大きなNEWS &amp; INFO。

### 解釈（仮説）

一つの操作群の中で現在地を地の反転で発見できる。

### 応用方法

帯の外周は連続させたまま選択位置に明るい面を置く。

### 適用上の注意

一時強調も同色の場合は解除後の現在地を確認できる時間を確保する。

関連する個別要素：四分類の細い黒帯 / 見出しが空白に沈む二重の章名

<a name="run-3-item-7"></a>

## 大判の予告から九件の比較へ

[Run 3・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-3)

要素番号 01 · 全体構成

![大判の予告から九件の比較へ](assets/analysis-r03-01-section-e1.png)

[元画像](assets/desktop-full-884a8b982840c952.png) の切り抜き / [Element Map 01](assets/analysis-r03-e1-map.png)

### 配置の観測

#### 構図

- 大判二枚の右に三枚目の一部。下は三列三段で、各画像の下に日付と分類、記事名が並ぶ。

### 解釈（仮説）

上は続きを意識させ、下は同じ列幅で見出しの行頭を拾える。

### 応用方法

大判列と一覧で左端を揃え、右端の切れは送れる大判だけに使う。

### 適用上の注意

一覧まで右端が欠けると記事の比較が途中で止まる。

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## 全体構成 — desktop-full.png

[Run 2・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-2)

[元画像](assets/desktop-full.png)

### Layout Map

![実画像の領域](assets/analysis-r02-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r02-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 章見出しと特集 | コンテンツ |
| 02 | 分類帯 | コンテンツ |
| 03 | 記事カードとページ番号 | コンテンツ |
| 04 | SNSと配信登録 | 操作・案内 |
| 05 | 運営ロゴ・権利表記 | コンテンツ |
| 06 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 全体の上端に共通バー。本文の順は章見出しと特集、分類帯、記事カードとページ番号、SNSと配信登録、運営ロゴ・権利表記。（01. 章見出しと特集 / 02. 分類帯 / 03. 記事カードとページ番号 / 04. SNSと配信登録 / 05. 運営ロゴ・権利表記 / 06. 上端の共通バー）
- **グリッド・整列：** 左に04の斜めの章札、右に大判画像が二枚と次の一部。分類帯と下の三列が同じ左端から始まる。（01. 章見出しと特集 / 02. 分類帯 / 03. 記事カードとページ番号 / 04. SNSと配信登録 / 05. 運営ロゴ・権利表記 / 06. 上端の共通バー）
- **占有率・比率：** 上端から約1666pxまでが章と本文。残る約628pxは黒い共通の末尾で、登録案内の下に運営ロゴがある。（01. 章見出しと特集 / 02. 分類帯 / 03. 記事カードとページ番号 / 04. SNSと配信登録 / 05. 運営ロゴ・権利表記 / 06. 上端の共通バー）

### 解釈（仮説）

大きな予告を見た後に左端へ戻ると、分類と一覧を探せる。

### 応用方法

特集と一覧の列幅は変えても、第一画像と分類の始点は固定する。

### 適用上の注意

特集の右端は画面外に続く。見えていない件数は推定しない。

### 未観測事項

- 縦方向の境界は見える絵柄を基準にした概算。

<a name="run-2-item-2"></a>

## 全体構成 — desktop.png

[Run 2・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-2)

[元画像](assets/desktop.png)

[Layout Map](assets/analysis-r02-e2-layout-map.png) / [Wireframe](assets/analysis-r02-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 章見出しと特集 | コンテンツ |
| 02 | 分類帯 | コンテンツ |
| 03 | 記事カードとページ番号 | コンテンツ |
| 04 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から0pxの表示。上端のバーの下に見えるのは章見出しと特集、分類帯、記事カードとページ番号。（01. 章見出しと特集 / 02. 分類帯 / 03. 記事カードとページ番号 / 04. 上端の共通バー）
- **グリッド・整列：** 黒い丸端の帯に四項目があり、最新の下だけ白い斜端面がある。 最初の画像は左上と右下が直角で、右上と左下は丸い。（01. 章見出しと特集 / 02. 分類帯 / 03. 記事カードとページ番号 / 04. 上端の共通バー）

### 解釈（仮説）

帯のまとまりと項目の独立性を同時に示せる。

### 応用方法

一覧の先頭と帯の左端を揃え、選択面の左右に傾斜分の余白を足す。

### 適用上の注意

白い面が二つ並ぶ場合は選択と仮状態の識別を別の記号で補う。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-2-item-3"></a>

## 全体構成 — desktop-scroll-001.png

[Run 2・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-2)

[元画像](assets/desktop-scroll-001.png)

[Layout Map](assets/analysis-r02-e3-layout-map.png) / [Wireframe](assets/analysis-r02-e3-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 記事カードとページ番号 | コンテンツ |
| 02 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から720pxの表示。上端のバーの下に見えるのは記事カードとページ番号。（01. 記事カードとページ番号 / 02. 上端の共通バー）
- **レイヤー・重なり：** 本文の上に黒帯があり、白い選択札と黄緑の配信先が同じ行に収まる。（01. 記事カードとページ番号 / 02. 上端の共通バー）

### 解釈（仮説）

異なる内容が上端に来ても、同じ位置の操作部から章移動の入口を探せる。

### 応用方法

本文を送った位置でも上端に現在地か移動手段を残す。

### 適用上の注意

固定帯に見出しが隠れないだけの上余白を確保する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-2-item-4"></a>

## 全体構成 — desktop-scroll-002.png

[Run 2・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-2)

[元画像](assets/desktop-scroll-002.png)

[Layout Map](assets/analysis-r02-e4-layout-map.png) / [Wireframe](assets/analysis-r02-e4-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 記事カードとページ番号 | コンテンツ |
| 02 | SNSと配信登録 | 操作・案内 |
| 03 | 運営ロゴ・権利表記 | コンテンツ |
| 04 | 上端の共通バー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 文書先頭から1394pxの表示。上端のバーの下に見えるのは記事カードとページ番号、SNSと配信登録、運営ロゴ・権利表記。（01. 記事カードとページ番号 / 02. SNSと配信登録 / 03. 運営ロゴ・権利表記 / 04. 上端の共通バー）
- **レイヤー・重なり：** 本文の上に黒帯があり、白い選択札と黄緑の配信先が同じ行に収まる。（01. 記事カードとページ番号 / 02. SNSと配信登録 / 03. 運営ロゴ・権利表記 / 04. 上端の共通バー）

### 解釈（仮説）

配信登録の明るい面と運営表記の暗い背景が、本文から共通領域へ入った目印になる。

### 応用方法

共通領域は背景を切り替え、入力を伴う部分と法務リンクを別の段にする。

### 適用上の注意

固定帯に見出しが隠れないだけの上余白を確保する。

### 未観測事項

- 画面外の情報と動作はこの画像では判断できない。

<a name="run-2-item-5"></a>

## 大きな予告と三列の記事を左端で揃える

[Run 2・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-2)

[01. 章見出しと特集](assets/desktop-full.png) / [02. 分類帯](assets/desktop-full.png) / [03. 記事カードとページ番号](assets/desktop-full.png) / [04. SNSと配信登録](assets/desktop-full.png) / [05. 運営ロゴ・権利表記](assets/desktop-full.png)

観測・解釈・応用・制約は「全体構成 — desktop-full.png」の同一記述を参照。

関連する個別要素：大きな予告と三列の記事を左端で揃える

<a name="run-2-item-6"></a>

## 黒帯に浮く最新の白い札と特集写真に残る対角の角

[Run 2・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-2)

[01. 章見出しと特集](assets/desktop.png) / [02. 分類帯](assets/desktop.png) / [03. 記事カードとページ番号](assets/desktop.png) / [04. 上端の共通バー](assets/desktop.png)

### 領域間の関係

黒い丸端の帯に四項目があり、最新の下だけ白い斜端面がある。最初の画像は左上と右下が直角で、右上と左下は丸い。

### 解釈（仮説）

帯のまとまりと項目の独立性を同時に示せる。

### 応用方法

一覧の先頭と帯の左端を揃え、選択面の左右に傾斜分の余白を足す。

### 適用上の注意

白い面が二つ並ぶ場合は選択と仮状態の識別を別の記号で補う。

関連する個別要素：黒帯に浮く最新の白い札 / 特集写真に残る対角の角

<a name="run-2-item-7"></a>

## 大きな予告と三列の記事を左端で揃える

[Run 2・根拠と観測範囲](zenless_ja-jp-news_analysis_index.md#run-2)

要素番号 01 · 全体構成

![大きな予告と三列の記事を左端で揃える](assets/analysis-r02-01-section-e1.png)

[元画像](assets/desktop-full.png) の切り抜き / [Element Map 01](assets/analysis-r02-e1-map.png)

### 配置の観測

#### 構図

- 左に04の斜めの章札、右に大判画像が二枚と次の一部。分類帯と下の三列が同じ左端から始まる。

### 解釈（仮説）

大きな予告を見た後に左端へ戻ると、分類と一覧を探せる。

### 応用方法

特集と一覧の列幅は変えても、第一画像と分類の始点は固定する。

### 適用上の注意

特集の右端は画面外に続く。見えていない件数は推定しない。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"ba9c2f75-be89-4a07-983d-15c9075c3045"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — ニュース情報：デザイン分析"` |
| run_ids | `["a0cdb5ca-5070-495a-be84-7d5a3ff077dc","b1be4b6a-9091-490d-a264-abd485631939"]` |

</details>
