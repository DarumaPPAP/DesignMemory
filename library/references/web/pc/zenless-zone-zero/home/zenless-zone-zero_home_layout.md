# Layout — ゼンレスゾーンゼロ — Home：デザイン分析

[ページ概要](zenless-zone-zero_home.md) / [分析Index](zenless-zone-zero_home_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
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

### Layout Map

![実画像の領域](assets/analysis-r01-e2-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e2-wireframe.png)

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

### Layout Map

![実画像の領域](assets/analysis-r01-e3-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e3-wireframe.png)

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

### Layout Map

![実画像の領域](assets/analysis-r01-e4-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e4-wireframe.png)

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

### Layout Map

![実画像の領域](assets/analysis-r01-e5-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e5-wireframe.png)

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

### Layout Map

![実画像の領域](assets/analysis-r01-e6-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e6-wireframe.png)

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

### Layout Map

![実画像の領域](assets/analysis-r01-e7-layout-map.png)

### Wireframe

![領域の抽象化](assets/analysis-r01-e7-wireframe.png)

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

### 領域間の関係

車が背景の角丸枠の下辺を越え、黒い導線群がその前に重なる。

### 解釈（仮説）

枠を越える主役と統一された導線によって勢いと操作の位置を両立する構成。

### 応用方法

キービジュアルの前景だけマスク境界を越えさせ、CTAを暗色の共通形状で配置する。

### 適用上の注意

画面外の素材や操作・動画は未観測。

関連する個別要素：背景枠を飛び出す車両の構図 / 黒いストア導線の密集グリッド

<a name="run-1-item-9"></a>

## desktop-scroll-001：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. 黒い斜面と白灰の面](assets/desktop-scroll-001.png) / [02. 蛍光のキャラクター02](assets/desktop-scroll-001.png) / [03. 中央の全身イラスト](assets/desktop-scroll-001.png) / [04. 右の名前](assets/desktop-scroll-001.png) / [05. 下のサムネイル・導線](assets/desktop-scroll-001.png)

### 領域間の関係

人物が黒・白・黄緑の境界と見出し面にまたがり、下部に細い選択UIが重なる。

### 解釈（仮説）

セクションの章番号を背景の大きな形と一体化し、人物を主役にしている。

### 応用方法

画像と斜面の境界を重ねつつ名前を別の白面へ逃がす。

### 適用上の注意

人物切替の実際の動作は未観測。

関連する個別要素：02の人物と横長選択列

<a name="run-1-item-10"></a>

## desktop-scroll-002：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. 黒い斜めストライプの背景](assets/desktop-scroll-002.png) / [02. 顔の大きい映像サムネイル](assets/desktop-scroll-002.png) / [03. 右の蛍光03](assets/desktop-scroll-002.png) / [04. 画像下のサムネイル選択帯](assets/desktop-scroll-002.png) / [05. 下端のフィルム穴](assets/desktop-scroll-002.png)

### 領域間の関係

黒地の中で画像と蛍光の面を斜め境界で切り替え、下端は白い反復矩形で区切る。

### 解釈（仮説）

映像コーナーをフィルムのような装飾で区別する。

### 応用方法

映像セクションだけメディア固有の反復模様を境界に取り入れる。

### 適用上の注意

動画再生やスライドの動きは未観測。

関連する個別要素：映像03下端のフィルム穴装飾

<a name="run-1-item-11"></a>

## desktop-scroll-003：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. 黒い斜面と白灰面](assets/desktop-scroll-003.png) / [02. 左のニュース04](assets/desktop-scroll-003.png) / [03. 右の注目記事と情報](assets/desktop-scroll-003.png) / [04. ドット・もっと見る](assets/desktop-scroll-003.png)

### 領域間の関係

大きい章番号とコンパクトな記事カードを斜めの面で左右に分ける。

### 解釈（仮説）

章の存在感を保ちながら記事を一つずつ見せる構成。

### 応用方法

番号領域と内容領域の背景面を分け、記事の小さな操作をカードの近くへ集約する。

### 適用上の注意

記事の自動切替、正確な本文は未観測。

関連する個別要素：注目ニュースのドットと詳細導線

<a name="run-1-item-12"></a>

## desktop-scroll-004：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. 白灰面と黒斜面](assets/desktop-scroll-004.png) / [02. 左の街の画像](assets/desktop-scroll-004.png) / [03. 右の設定05](assets/desktop-scroll-004.png) / [04. 右下のDrip Fest導線](assets/desktop-scroll-004.png)

### 領域間の関係

左の大きい画像と右の小さい蛍光の帯の大きさが異なる。

### 解釈（仮説）

資料画像を主要な世界観表現とし、小さい色面を補助導線として使う。

### 応用方法

大小の非対称を利用し、章番号と補助導線が同じ方向の斜面に接続する構図を作る。

### 適用上の注意

別ページへの遷移・カードの操作は未観測。

関連する個別要素：Drip Festの蛍光帯と小さい端末風画像

<a name="run-1-item-13"></a>

## desktop-scroll-005：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. 黒い斜面背景](assets/desktop-scroll-005.png) / [02. 蛍光のゲーム特徴06](assets/desktop-scroll-005.png) / [03. 青い光の掲載ゲーム画像](assets/desktop-scroll-005.png)

### 領域間の関係

青白い発光表現が黒背景・黄緑の章面と対照になり、右の画像を目立たせる。

### 解釈（仮説）

最後の訴求を画像のコントラストと章番号で強調する。

### 応用方法

強い演出画像の外に章情報を置き、字幕の地を暗くして情報を分離する。

### 適用上の注意

Web掲載画像の演出のみ。動画・ゲーム内操作・実装は未観測。

関連する個別要素：掲載ゲーム画像内の青い弧状の光

<a name="run-1-item-14"></a>

## desktop-scroll-006：主要領域の関係

[Run 1・根拠と観測範囲](zenless-zone-zero_home_analysis_index.md#run-1)

[01. ゲーム特徴06の下部](assets/desktop-scroll-006.png) / [02. SNS・TOPの帯](assets/desktop-scroll-006.png)

### 領域間の関係

黒い面でリンクとロゴの周囲を空け、訴求画像とは情報密度を大きく変える。

### 解釈（仮説）

ページの終端を視覚的に区切る構成。

### 応用方法

主要訴求の直後に暗色の情報面を置き、SNSと権利表記の整列軸を分ける。

### 適用上の注意

フッターリンクの内容やTOP操作は未観測。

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
| run_ids | `["4791e1b0-469a-435d-a9a4-43063ba03052"]` |

</details>
