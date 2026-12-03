# Layout — ゼンレスゾーンゼロ — Home：デザイン分析

[ページ概要](zenless-zone-zero_home.md) / [分析Index](zenless-zone-zero_home_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体構成 — desktop-full.png](#run-2-item-1) | [Run 2](zenless-zone-zero_home_analysis_index.md#run-2) |
| [番号見出しと主画像の左右交替](#run-2-item-2) | [Run 2](zenless-zone-zero_home_analysis_index.md#run-2) |
| [斜線面とフィルム状の章間区切り](#run-2-item-3) | [Run 2](zenless-zone-zero_home_analysis_index.md#run-2) |
| [黒帯に並ぶ白いフィルム状の区切り](#run-2-item-4) | [Run 2](zenless-zone-zero_home_analysis_index.md#run-2) |
| [全体構成 — desktop.png](#run-1-item-1) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [全体構成 — desktop-scroll-001.png](#run-1-item-2) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [全体構成 — desktop-scroll-002.png](#run-1-item-3) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [全体構成 — desktop-scroll-003.png](#run-1-item-4) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [全体構成 — desktop-scroll-004.png](#run-1-item-5) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [全体構成 — desktop-scroll-005.png](#run-1-item-6) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [全体構成 — desktop-scroll-006.png](#run-1-item-7) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [desktop：主要領域の関係](#run-1-item-8) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [desktop-scroll-001：主要領域の関係](#run-1-item-9) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [desktop-scroll-002：主要領域の関係](#run-1-item-10) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [desktop-scroll-003：主要領域の関係](#run-1-item-11) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [desktop-scroll-004：主要領域の関係](#run-1-item-12) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [desktop-scroll-005：主要領域の関係](#run-1-item-13) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |
| [desktop-scroll-006：主要領域の関係](#run-1-item-14) | [Run 1](zenless-zone-zero_home_analysis_index.md#run-1) |

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## 全体構成 — desktop-full.png

[Run 2・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-2)

[元画像](assets/desktop-full.png)

### Layout Map

![実画像の領域](assets/analysis-r02-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r02-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 01 車両キービジュアルとダウンロード導線 | コンテンツ |
| 02 | 02 キャラクター紹介：左見出し・中央人物・右名称 | コンテンツ |
| 03 | 黒い斜線と丸い端の間隔 | 装飾 |
| 04 | 03 映像資料：左サムネイル・右見出し | コンテンツ |
| 05 | フィルム状の水平区切り | 装飾 |
| 06 | 04 ニュース情報：左見出し・右記事 | コンテンツ |
| 07 | ニュースから設定への黒い斜線帯 | 装飾 |
| 08 | 05 設定ファイル：左画像・右見出しとDrip Fest | コンテンツ |
| 09 | 06 ゲームの特徴：左見出し・右ゲーム画像 | コンテンツ |
| 10 | SNS・TOP・企業ロゴ・権利表記 | ナビゲーション |
| 11 | 上端黒ヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 上端ヘッダー、車両を大きく扱う導入、番号02〜06の章、SNS・企業情報フッターの順。矩形は合成画像上の概算外接範囲であり、CSSの境界ではない。（11. 上端黒ヘッダー / 01. 01 車両キービジュアルとダウンロード導線 / 02. 02 キャラクター紹介：左見出し・中央人物・右名称 / 04. 03 映像資料：左サムネイル・右見出し / 06. 04 ニュース情報：左見出し・右記事 / 08. 05 設定ファイル：左画像・右見出しとDrip Fest / 09. 06 ゲームの特徴：左見出し・右ゲーム画像 / 10. SNS・TOP・企業ロゴ・権利表記）
- **反復・リズム：** 02/04/06は左側に蛍光色の見出し、03は右側、05は白灰面の右側に黒文字の見出しが置かれる。画像の向きを交互に変えつつ番号表現を共通化している。（02. 02 キャラクター紹介：左見出し・中央人物・右名称 / 04. 03 映像資料：左サムネイル・右見出し / 06. 04 ニュース情報：左見出し・右記事 / 08. 05 設定ファイル：左画像・右見出しとDrip Fest / 09. 06 ゲームの特徴：左見出し・右ゲーム画像）
- **余白・密度：** キャラクターと映像、ニュースと設定の間に黒い斜線面が広がる。映像の下端には白い角丸矩形の反復帯があり、次章への区切りになる。（03. 黒い斜線と丸い端の間隔 / 05. フィルム状の水平区切り / 07. ニュースから設定への黒い斜線帯）
- **重心・バランス：** 導入は車両が中央から左に張り出し、人物紹介は中央に大きな人物を重ねる。ニュースとゲーム特徴は右側に主要画像を置き、左の見出し面と対を作る。（01. 01 車両キービジュアルとダウンロード導線 / 02. 02 キャラクター紹介：左見出し・中央人物・右名称 / 06. 04 ニュース情報：左見出し・右記事 / 09. 06 ゲームの特徴：左見出し・右ゲーム画像）
- **視覚的階層：** 冒頭のヘッダーに小さな操作項目が集中し、各章の大きい番号と主要画像が本文の階層を作り、末尾は黒面と小さなロゴ・リンク群へ密度が変化する。（11. 上端黒ヘッダー / 01. 01 車両キービジュアルとダウンロード導線 / 02. 02 キャラクター紹介：左見出し・中央人物・右名称 / 04. 03 映像資料：左サムネイル・右見出し / 06. 04 ニュース情報：左見出し・右記事 / 08. 05 設定ファイル：左画像・右見出しとDrip Fest / 09. 06 ゲームの特徴：左見出し・右ゲーム画像 / 10. SNS・TOP・企業ロゴ・権利表記）

### 解釈（仮説）

章番号・斜め帯の連続性が長いページを一つの視覚体系として結び、左右の反転が単調な縦積みを避けると考えられる。実際の視線計測ではない。

### 応用方法

全体幅を貫く共通の斜線帯と章番号の書式を先に定義し、各章のメイン画像と見出しを交互に配置する。導入とフッターでは情報密度を変え、主コンテンツの区切りを明示する。

### 適用上の注意

幅の狭い画面では左右配置をそのまま縮めない。合成画像で反復した固定章ナビを本文の独立した章とは数えない。画像や見出しを斜線で隠しすぎない。

### 未観測事項

- 同一取得一式の7 Detailを合成した画像。単一時刻のNative撮影ではない。右端の固定ナビは複数のスクロール時点が残る。
- 章範囲は見える画素からの概算。CSS、動的遷移、操作状態、MobileはこのRunでは未観測。

<a name="run-2-item-2"></a>

## 番号見出しと主画像の左右交替

[Run 2・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-2)

[02. 02 キャラクター紹介：左見出し・中央人物・右名称](assets/desktop-full.png) / [04. 03 映像資料：左サムネイル・右見出し](assets/desktop-full.png) / [06. 04 ニュース情報：左見出し・右記事](assets/desktop-full.png) / [08. 05 設定ファイル：左画像・右見出しとDrip Fest](assets/desktop-full.png) / [09. 06 ゲームの特徴：左見出し・右ゲーム画像](assets/desktop-full.png)

### 領域間の関係

02・04・06は左見出しと右寄りの内容、03・05は右見出しと左寄りの内容を持つ。02の人物は中央を横断する。

### 解釈（仮説）

左右反転により各章の個性を出しつつ番号の統一で連続したページとして読める可能性がある。

### 応用方法

章番号の文字組み・基準余白・共通の配色を固定し、見出しと主画像を入れ替えるテンプレートを設ける。

### 適用上の注意

各章の主役が見出しと干渉しない余白を確保し、モバイルでは順序を別途検証する。

<a name="run-2-item-3"></a>

## 斜線面とフィルム状の章間区切り

[Run 2・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-2)

[03. 黒い斜線と丸い端の間隔](assets/desktop-full.png) / [04. 03 映像資料：左サムネイル・右見出し](assets/desktop-full.png) / [05. フィルム状の水平区切り](assets/desktop-full.png) / [06. 04 ニュース情報：左見出し・右記事](assets/desktop-full.png) / [07. ニュースから設定への黒い斜線帯](assets/desktop-full.png)

### 領域間の関係

映像資料の下に白い角丸矩形が黒帯上で等間隔に反復し、前後の黒い斜線面・白灰面と接続している。

### 解釈（仮説）

映像という章の意味を区切り装飾に持たせながら、次章へ連続する視覚的なリズムを作っていると解釈できる。

### 応用方法

章固有のモチーフを共通のセパレータ寸法・帯色の中で変える。

### 適用上の注意

反復装飾は文字や操作UIの視認性を損なわない範囲に限定する。

関連する個別要素：黒帯に並ぶ白いフィルム状の区切り

<a name="run-2-item-4"></a>

## 黒帯に並ぶ白いフィルム状の区切り

[Run 2・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-2)

要素番号 01 · 全体構成

![黒帯に並ぶ白いフィルム状の区切り](assets/analysis-r02-01-film-divider-e1.png)

[元画像](assets/desktop-full.png) の切り抜き / [Element Map 01](assets/analysis-r02-e1-map.png)

### 配置の観測

#### 形状

- 黒い水平帯に角丸の白い矩形が等間隔に並ぶ。上端は蛍光黄緑の面、下端は白灰の面に接する。

#### 構図

- 映像資料の下端に沿って横方向に反復し、隣接する章との境界を作る。

### 解釈（仮説）

映画フィルムを思わせる反復が、映像資料のテーマと区切りの役割を結びつける。

### 応用方法

画面の機能・テーマに由来する反復形状をセクション境界の装飾に使用する。

### 適用上の注意

装飾として扱い、実際の操作部品と誤認させない。合成画像では時間変化を推定しない。

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体構成 — desktop.png

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[元画像](assets/desktop.png)

### Layout Map

![実画像の領域](assets/analysis-r01-e1-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e1-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 白灰と黒斜面の背景 | 背景 |
| 02 | 車両・人物のキービジュアル | コンテンツ |
| 03 | ダウンロード・ストアの導線群 | 操作・案内 |
| 04 | 右端の縦章ナビ | ナビゲーション |
| 05 | 黒い横長ヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 上部の固定ヘッダー、背景矩形から張り出す車、画像手前のダウンロード群、右端の章ナビを同時に表示。（01. 白灰と黒斜面の背景 / 02. 車両・人物のキービジュアル / 03. ダウンロード・ストアの導線群 / 04. 右端の縦章ナビ / 05. 黒い横長ヘッダー）
- **レイヤー・重なり：** 車が背景の角丸枠の下辺を越え、黒い導線群がその前に重なる。（01. 白灰と黒斜面の背景 / 02. 車両・人物のキービジュアル / 03. ダウンロード・ストアの導線群 / 04. 右端の縦章ナビ / 05. 黒い横長ヘッダー）

### 解釈（仮説）

枠を越える主役と統一された導線によって勢いと操作の位置を両立する構成。

### 応用方法

キービジュアルの前景だけマスク境界を越えさせ、CTAを暗色の共通形状で配置する。

### 適用上の注意

画面外の素材や操作・動画は未観測。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-2"></a>

## 全体構成 — desktop-scroll-001.png

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[元画像](assets/desktop-scroll-001.png)

[Layout Map](assets/analysis-r01-e2-layout-map.png) / [Wireframe](assets/analysis-r01-e2-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 黒い斜面と白灰の面 | 背景 |
| 02 | 蛍光のキャラクター02 | 見出し |
| 03 | 中央の全身イラスト | コンテンツ |
| 04 | 右の名前 | コンテンツ |
| 05 | 下のサムネイル・導線 | ナビゲーション |
| 06 | 黒い横長ヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 02の蛍光見出し、中央の人物、右の名前、下部の横長選択列で構成。（01. 黒い斜面と白灰の面 / 02. 蛍光のキャラクター02 / 03. 中央の全身イラスト / 04. 右の名前 / 05. 下のサムネイル・導線 / 06. 黒い横長ヘッダー）
- **レイヤー・重なり：** 人物が黒・白・黄緑の境界と見出し面にまたがり、下部に細い選択UIが重なる。（01. 黒い斜面と白灰の面 / 02. 蛍光のキャラクター02 / 03. 中央の全身イラスト / 04. 右の名前 / 05. 下のサムネイル・導線 / 06. 黒い横長ヘッダー）

### 解釈（仮説）

セクションの章番号を背景の大きな形と一体化し、人物を主役にしている。

### 応用方法

画像と斜面の境界を重ねつつ名前を別の白面へ逃がす。

### 適用上の注意

人物切替の実際の動作は未観測。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-3"></a>

## 全体構成 — desktop-scroll-002.png

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[元画像](assets/desktop-scroll-002.png)

[Layout Map](assets/analysis-r01-e3-layout-map.png) / [Wireframe](assets/analysis-r01-e3-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 黒い斜めストライプの背景 | 背景 |
| 02 | 顔の大きい映像サムネイル | コンテンツ |
| 03 | 右の蛍光03 | 見出し |
| 04 | 画像下のサムネイル選択帯 | ナビゲーション |
| 05 | 下端のフィルム穴 | 装飾 |
| 06 | 黒い横長ヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 映像03の章見出しは右に置かれ、左の大きい顔の映像画像と下のサムネイル帯が主。（01. 黒い斜めストライプの背景 / 02. 顔の大きい映像サムネイル / 03. 右の蛍光03 / 04. 画像下のサムネイル選択帯 / 05. 下端のフィルム穴 / 06. 黒い横長ヘッダー）
- **反復・リズム：** 黒地の中で画像と蛍光の面を斜め境界で切り替え、下端は白い反復矩形で区切る。（01. 黒い斜めストライプの背景 / 02. 顔の大きい映像サムネイル / 03. 右の蛍光03 / 04. 画像下のサムネイル選択帯 / 05. 下端のフィルム穴 / 06. 黒い横長ヘッダー）

### 解釈（仮説）

映像コーナーをフィルムのような装飾で区別する。

### 応用方法

映像セクションだけメディア固有の反復模様を境界に取り入れる。

### 適用上の注意

動画再生やスライドの動きは未観測。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-4"></a>

## 全体構成 — desktop-scroll-003.png

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[元画像](assets/desktop-scroll-003.png)

[Layout Map](assets/analysis-r01-e4-layout-map.png) / [Wireframe](assets/analysis-r01-e4-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 黒い斜面と白灰面 | 背景 |
| 02 | 左のニュース04 | 見出し |
| 03 | 右の注目記事と情報 | コンテンツ |
| 04 | ドット・もっと見る | ナビゲーション |
| 05 | 黒い横長ヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 04の蛍光見出しと右の白い記事面、画像・文字・ドット・詳細導線が見える。（01. 黒い斜面と白灰面 / 02. 左のニュース04 / 03. 右の注目記事と情報 / 04. ドット・もっと見る / 05. 黒い横長ヘッダー）
- **重心・バランス：** 大きい章番号とコンパクトな記事カードを斜めの面で左右に分ける。（01. 黒い斜面と白灰面 / 02. 左のニュース04 / 03. 右の注目記事と情報 / 04. ドット・もっと見る / 05. 黒い横長ヘッダー）

### 解釈（仮説）

章の存在感を保ちながら記事を一つずつ見せる構成。

### 応用方法

番号領域と内容領域の背景面を分け、記事の小さな操作をカードの近くへ集約する。

### 適用上の注意

記事の自動切替、正確な本文は未観測。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-5"></a>

## 全体構成 — desktop-scroll-004.png

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[元画像](assets/desktop-scroll-004.png)

[Layout Map](assets/analysis-r01-e5-layout-map.png) / [Wireframe](assets/analysis-r01-e5-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 白灰面と黒斜面 | 背景 |
| 02 | 左の街の画像 | コンテンツ |
| 03 | 右の設定05 | 見出し |
| 04 | 右下のDrip Fest導線 | 操作・案内 |
| 05 | 黒い横長ヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 05は左の街画像、右の番号、右下に黄緑のDrip Festの帯を置く。（01. 白灰面と黒斜面 / 02. 左の街の画像 / 03. 右の設定05 / 04. 右下のDrip Fest導線 / 05. 黒い横長ヘッダー）
- **重心・バランス：** 左の大きい画像と右の小さい蛍光の帯の大きさが異なる。（01. 白灰面と黒斜面 / 02. 左の街の画像 / 03. 右の設定05 / 04. 右下のDrip Fest導線 / 05. 黒い横長ヘッダー）

### 解釈（仮説）

資料画像を主要な世界観表現とし、小さい色面を補助導線として使う。

### 応用方法

大小の非対称を利用し、章番号と補助導線が同じ方向の斜面に接続する構図を作る。

### 適用上の注意

別ページへの遷移・カードの操作は未観測。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-6"></a>

## 全体構成 — desktop-scroll-005.png

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[元画像](assets/desktop-scroll-005.png)

[Layout Map](assets/analysis-r01-e6-layout-map.png) / [Wireframe](assets/analysis-r01-e6-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | 黒い斜面背景 | 背景 |
| 02 | 蛍光のゲーム特徴06 | 見出し |
| 03 | 青い光の掲載ゲーム画像 | コンテンツ |
| 04 | SNS帯 | ナビゲーション |
| 05 | 黒い横長ヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 06の番号面と右の大きいゲーム画像、下端の字幕帯・SNSへの終端が見える。（01. 黒い斜面背景 / 02. 蛍光のゲーム特徴06 / 03. 青い光の掲載ゲーム画像 / 04. SNS帯 / 05. 黒い横長ヘッダー）
- **視覚的階層：** 青白い発光表現が黒背景・黄緑の章面と対照になり、右の画像を目立たせる。（01. 黒い斜面背景 / 02. 蛍光のゲーム特徴06 / 03. 青い光の掲載ゲーム画像 / 04. SNS帯 / 05. 黒い横長ヘッダー）

### 解釈（仮説）

最後の訴求を画像のコントラストと章番号で強調する。

### 応用方法

強い演出画像の外に章情報を置き、字幕の地を暗くして情報を分離する。

### 適用上の注意

Web掲載画像の演出のみ。動画・ゲーム内操作・実装は未観測。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-7"></a>

## 全体構成 — desktop-scroll-006.png

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[元画像](assets/desktop-scroll-006.png)

[Layout Map](assets/analysis-r01-e7-layout-map.png) / [Wireframe](assets/analysis-r01-e7-wireframe.png)

### 領域一覧

| 番号 | 領域 | 役割 |
|---:|---|---|
| 01 | ゲーム特徴06の下部 | コンテンツ |
| 02 | SNS・TOPの帯 | ナビゲーション |
| 03 | ロゴ・リンク・権利表記 | コンテンツ |
| 04 | 黒い横長ヘッダー | ナビゲーション |

### 配置・整列・余白の観測

- **領域分割・構成：** 特徴画像の下端からSNS帯、ロゴと権利表記の黒いフッターに続く。（01. ゲーム特徴06の下部 / 02. SNS・TOPの帯 / 03. ロゴ・リンク・権利表記 / 04. 黒い横長ヘッダー）
- **余白・密度：** 黒い面でリンクとロゴの周囲を空け、訴求画像とは情報密度を大きく変える。（01. ゲーム特徴06の下部 / 02. SNS・TOPの帯 / 03. ロゴ・リンク・権利表記 / 04. 黒い横長ヘッダー）

### 解釈（仮説）

ページの終端を視覚的に区切る構成。

### 応用方法

主要訴求の直後に暗色の情報面を置き、SNSと権利表記の整列軸を分ける。

### 適用上の注意

フッターリンクの内容やTOP操作は未観測。

### 未観測事項

- 矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。

<a name="run-1-item-8"></a>

## desktop：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. 白灰と黒斜面の背景](assets/desktop.png) / [02. 車両・人物のキービジュアル](assets/desktop.png) / [03. ダウンロード・ストアの導線群](assets/desktop.png) / [04. 右端の縦章ナビ](assets/desktop.png)

観測・解釈・応用・制約は「全体構成 — desktop.png」の同一記述を参照。

関連する個別要素：背景枠を飛び出す車両の構図 / 黒いストア導線の密集グリッド

<a name="run-1-item-9"></a>

## desktop-scroll-001：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. 黒い斜面と白灰の面](assets/desktop-scroll-001.png) / [02. 蛍光のキャラクター02](assets/desktop-scroll-001.png) / [03. 中央の全身イラスト](assets/desktop-scroll-001.png) / [04. 右の名前](assets/desktop-scroll-001.png) / [05. 下のサムネイル・導線](assets/desktop-scroll-001.png)

観測・解釈・応用・制約は「全体構成 — desktop-scroll-001.png」の同一記述を参照。

関連する個別要素：02の人物と横長選択列

<a name="run-1-item-10"></a>

## desktop-scroll-002：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. 黒い斜めストライプの背景](assets/desktop-scroll-002.png) / [02. 顔の大きい映像サムネイル](assets/desktop-scroll-002.png) / [03. 右の蛍光03](assets/desktop-scroll-002.png) / [04. 画像下のサムネイル選択帯](assets/desktop-scroll-002.png) / [05. 下端のフィルム穴](assets/desktop-scroll-002.png)

観測・解釈・応用・制約は「全体構成 — desktop-scroll-002.png」の同一記述を参照。

関連する個別要素：映像03下端のフィルム穴装飾

<a name="run-1-item-11"></a>

## desktop-scroll-003：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. 黒い斜面と白灰面](assets/desktop-scroll-003.png) / [02. 左のニュース04](assets/desktop-scroll-003.png) / [03. 右の注目記事と情報](assets/desktop-scroll-003.png) / [04. ドット・もっと見る](assets/desktop-scroll-003.png)

観測・解釈・応用・制約は「全体構成 — desktop-scroll-003.png」の同一記述を参照。

関連する個別要素：注目ニュースのドットと詳細導線

<a name="run-1-item-12"></a>

## desktop-scroll-004：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. 白灰面と黒斜面](assets/desktop-scroll-004.png) / [02. 左の街の画像](assets/desktop-scroll-004.png) / [03. 右の設定05](assets/desktop-scroll-004.png) / [04. 右下のDrip Fest導線](assets/desktop-scroll-004.png)

観測・解釈・応用・制約は「全体構成 — desktop-scroll-004.png」の同一記述を参照。

関連する個別要素：Drip Festの蛍光帯と小さい端末風画像

<a name="run-1-item-13"></a>

## desktop-scroll-005：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. 黒い斜面背景](assets/desktop-scroll-005.png) / [02. 蛍光のゲーム特徴06](assets/desktop-scroll-005.png) / [03. 青い光の掲載ゲーム画像](assets/desktop-scroll-005.png)

観測・解釈・応用・制約は「全体構成 — desktop-scroll-005.png」の同一記述を参照。

関連する個別要素：掲載ゲーム画像内の青い弧状の光

<a name="run-1-item-14"></a>

## desktop-scroll-006：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. ゲーム特徴06の下部](assets/desktop-scroll-006.png) / [02. SNS・TOPの帯](assets/desktop-scroll-006.png)

観測・解釈・応用・制約は「全体構成 — desktop-scroll-006.png」の同一記述を参照。

関連する個別要素：SNSアイコンが反復する黒い帯

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"642d65f7-5d84-4dde-8eea-b9ef7a73c6c8"` |
| genre | `"layout"` |
| title | `"Layout — ゼンレスゾーンゼロ — Home：デザイン分析"` |
| run_ids | `["c35e87d9-17a2-4634-988e-f612a839964e","4791e1b0-469a-435d-a9a4-43063ba03052"]` |

</details>
