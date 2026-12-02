# 学園アイドルマスター — Media：デザイン分析 — UI

[分析Index](gakuen-idolmaster_media_analysis_index.md)

静止画像の観測に基づく。Run別の取得範囲・制約・分析マップは分析Indexを参照。

## Run 9

### 個別デザイン要素の分析（Micro）

#### 02. 半透明の円に橙色三角を置く再生印

Web UI

**desktop-18922e49437d6bbb.png**

![半透明の円に橙色三角を置く再生印・e3](assets/analysis-r09-02-play-glyph-e3.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**mobile-4bf0b2d86bfd180a.png**

![半透明の円に橙色三角を置く再生印・e4](assets/analysis-r09-02-play-glyph-e4.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**観測した表現**

- **形状：** 輪郭を抑えた淡い半透明の円に、小さな橙の右向き三角を置く。
- **奥行き・レイヤー：** 円を透かして画像の明暗が残る。文字が多い動画にも同じ中心位置を使う。

**ニュアンス・解釈（仮説）**

媒体を覆い切らずに、写真から操作の面だけを手前に起こして見せる。

**応用方法**

色のばらつくサムネイルに単色アイコンを載せるとき、円の明度を固定して三角を離す。

**適用上の注意**

半透明の程度は実測していない。明暗の強い絵で記号の可読性を別途確認する。

## Run 8

### 個別デザイン要素の分析（Micro）

#### 01. 固定の橙色ナビゲーション

Web UI

**desktop-18922e49437d6bbb.png**

![固定の橙色ナビゲーション・e1](assets/analysis-r08-01-desktop-header-e1.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**観測した表現**

- **形状：** 橙の横長面の下側の角が大きく丸い。
- **文字表現：** 和文ラベルの下に小さい英字を揃え、右へ公式アカウントの記号をまとめる。
- **装飾：** 右の橙面に大きな紋章の線が薄く反復する。

**ニュアンス・解釈（仮説）**

和文から目的の章を拾い、細い英字を添えて学園内の案内標識のように見せる。

**応用方法**

ロゴ・主ナビ・外部アカウントの3区画に分け、文字の上下軸を反復する。

**適用上の注意**

画像はDesktop幅1440 px。固定バーの高さはスクロール時に本文へかかる。

#### 02. 配信ストアと半透明の製品情報面

Web UI

**desktop-scroll-004-1421978fbfcddc91.png**

![配信ストアと半透明の製品情報面・e2](assets/analysis-r08-02-stores-e2.png)

[元画像](assets/desktop-scroll-004-1421978fbfcddc91.png) の切り抜き

**mobile-scroll-009.png**

![配信ストアと半透明の製品情報面・e5](assets/analysis-r08-02-stores-e5.png)

[元画像](assets/mobile-scroll-009.png) の切り抜き

**観測した表現**

- **表面処理：** 仕様面の背後に淡い校舎風の写真が敷かれ、仕様欄の内側は白く読める濃さが保たれる。
- **配置：** ストアの黒いボタン群が仕様情報の上に配置される。

**ニュアンス・解釈（仮説）**

入手案内から仕様へ進む二つの情報密度を、淡い地の一続きの面で束ねる。

**応用方法**

製品情報カードは背景写真を浅く敷き、ボタンと長文仕様の列だけ密度を上げる。

**適用上の注意**

写真のコントラストを下げても文字とボタンのコントラストの確認が必要。

#### 04. 共有・関連バナーのブロック

Web UI

**desktop-scroll-005-af2a014fd99bd8ba.png**

![共有・関連バナーのブロック・e3](assets/analysis-r08-04-footer-links-e3.png)

[元画像](assets/desktop-scroll-005-af2a014fd99bd8ba.png) の切り抜き

**mobile-scroll-009.png**

![共有・関連バナーのブロック・e5](assets/analysis-r08-04-footer-links-e5.png)

[元画像](assets/mobile-scroll-009.png) の切り抜き

**mobile-scroll-010.png**

![共有・関連バナーのブロック・e6](assets/analysis-r08-04-footer-links-e6.png)

[元画像](assets/mobile-scroll-010.png) の切り抜き

**観測した表現**

- **配置：** 共有の丸アイコンの下に、小型の関連バナーが2列で並ぶ。
- **配色：** 淡い背景に暗いバナーと明るいバナーが交互に見える。

**ニュアンス・解釈（仮説）**

短い共有操作と別目的の移動を上下で分けつつ、同じ製品情報面として読める。

**応用方法**

フッターでは共有を一行、関連先を複数列にし、ラベルの密度が高い会社情報をさらに下の帯へ移す。

**適用上の注意**

小さな画面では法務リンクと販促リンクの間に色面と余白の切替を残す。

#### 05. 法務リンクと企業ロゴ

Web UI

**desktop-scroll-005-af2a014fd99bd8ba.png**

![法務リンクと企業ロゴ・e3](assets/analysis-r08-05-legal-footer-e3.png)

[元画像](assets/desktop-scroll-005-af2a014fd99bd8ba.png) の切り抜き

**mobile-scroll-010.png**

![法務リンクと企業ロゴ・e6](assets/analysis-r08-05-legal-footer-e6.png)

[元画像](assets/mobile-scroll-010.png) の切り抜き

**観測した表現**

- **配置：** 法務リンクの列が企業ロゴの上にあり、狭幅では複数行に折り返す。
- **配色：** 製品面から無彩色に近い帯へ切り替わる。

**ニュアンス・解釈（仮説）**

販促や作品情報の区間が終わったことを淡い面の切替で示す。

**応用方法**

製品の関連リンクと運営主体の基本情報を別の背景面に載せて行先を整理する。

**適用上の注意**

ページ末尾の静止状態を観測。リンク遷移や操作の可否は評価対象外。

#### 06. 右上に固定されたMENU

Web UI

**mobile-4bf0b2d86bfd180a.png**

![右上に固定されたMENU・e4](assets/analysis-r08-06-mobile-menu-e4.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**観測した表現**

- **形状：** 右に接した橙のMENUに内側の細線と左下の丸みがある。
- **文字表現：** 白い小文字ラベルの横に線と小さな装飾を揃える。
- **配置：** 同じ高さで左にロゴが残り、Desktopの横一列は省かれる。

**ニュアンス・解釈（仮説）**

ブランドと操作の入口が左右に分かれ、画面中央を本文に渡せる。

**応用方法**

小幅ではロゴと開閉の入口を離し、引き続き色と角の形で関連を示す。

**適用上の注意**

閉じた状態を観測。開いたナビやタッチ範囲は分析していない。

## Run 7

### 個別デザイン要素の分析（Micro）

#### 01. 固定の橙色ナビゲーション

Web UI

**desktop-18922e49437d6bbb.png**

![固定の橙色ナビゲーション・e1](assets/analysis-r07-01-desktop-header-e1.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**観測した表現**

- **形状：** 橙の横長面の下側の角が大きく丸い。
- **文字表現：** 和文ラベルの下に小さい英字を揃え、右へ公式アカウントの記号をまとめる。
- **装飾：** 右の橙面に大きな紋章の線が薄く反復する。

**ニュアンス・解釈（仮説）**

和文から目的の章を拾い、細い英字を添えて学園内の案内標識のように見せる。

**応用方法**

ロゴ・主ナビ・外部アカウントの3区画に分け、文字の上下軸を反復する。

**適用上の注意**

画像はDesktop幅1440 px。固定バーの高さはスクロール時に本文へかかる。

#### 02. PV群の末尾と脚注

Web UI

**desktop-scroll-003.png**

![PV群の末尾と脚注・e2](assets/analysis-r07-02-media-grid-e2.png)

[元画像](assets/desktop-scroll-003.png) の切り抜き

**mobile-scroll-006.png**

![PV群の末尾と脚注・e4](assets/analysis-r07-02-media-grid-e4.png)

[元画像](assets/mobile-scroll-006.png) の切り抜き

**mobile-scroll-007.png**

![PV群の末尾と脚注・e5](assets/analysis-r07-02-media-grid-e5.png)

[元画像](assets/mobile-scroll-007.png) の切り抜き

**観測した表現**

- **配置：** 画像と脚注を一組とし、Desktopで3列、Mobileで1列にする。
- **形状：** 細金線の外枠と内側の対角丸は、章動画・360度動画・PVに共通。
- **文字表現：** 少し小さい薄灰色の脚注を画像の左縁から読む。

**ニュアンス・解釈（仮説）**

映像内容が違っても同じ閲覧単位と見えるため、一覧で種類の違いを比べやすい。

**応用方法**

画像内容に依存せず、外枠・再生印・脚注の配置を分離し、列数変更時にも形を保つ。

**適用上の注意**

絵の上の印が被写体を隠し過ぎないこと。動画の再生や360度操作は分析の観測対象外。

#### 03. 学園案内の暗い現在地を含む2列ナビ

Web UI

**desktop-scroll-003.png**

![学園案内の暗い現在地を含む2列ナビ・e2](assets/analysis-r07-03-section-nav-e2.png)

[元画像](assets/desktop-scroll-003.png) の切り抜き

**mobile-scroll-007.png**

![学園案内の暗い現在地を含む2列ナビ・e5](assets/analysis-r07-03-section-nav-e5.png)

[元画像](assets/mobile-scroll-007.png) の切り抜き

**mobile-scroll-008-9d75dcc1900e8073.png**

![学園案内の暗い現在地を含む2列ナビ・e6](assets/analysis-r07-03-section-nav-e6.png)

[元画像](assets/mobile-scroll-008-9d75dcc1900e8073.png) の切り抜き

**観測した表現**

- **形状：** 横長のカードに右上・左下の丸み、内側をたどる細線、右寄りの矢印を持つ。
- **文字表現：** 和文は明るい小札に置き、英字章名を大きく薄く面の奥に置く。
- **配色：** 内ページの現在地は橙から暗い写真面へ変わる。同じ形と短い和文で位置を保つ。

**ニュアンス・解釈（仮説）**

形の反復で一覧と分かり、現在地は色面の例外として見つけやすい。

**応用方法**

2列・1列で同じカード順と左のラベル軸を保ち、選択中は面の明暗を切り替える。

**適用上の注意**

Homeは橙色のカード群を確認。各内ページの現在地は対応する画像で判断する。

#### 04. 右上に固定されたMENU

Web UI

**mobile-4bf0b2d86bfd180a.png**

![右上に固定されたMENU・e3](assets/analysis-r07-04-mobile-menu-e3.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**観測した表現**

- **形状：** 右に接した橙のMENUに内側の細線と左下の丸みがある。
- **文字表現：** 白い小文字ラベルの横に線と小さな装飾を揃える。
- **配置：** 同じ高さで左にロゴが残り、Desktopの横一列は省かれる。

**ニュアンス・解釈（仮説）**

ブランドと操作の入口が左右に分かれ、画面中央を本文に渡せる。

**応用方法**

小幅ではロゴと開閉の入口を離し、引き続き色と角の形で関連を示す。

**適用上の注意**

閉じた状態を観測。開いたナビやタッチ範囲は分析していない。

## Run 6

### 個別デザイン要素の分析（Micro）

#### 01. 固定の橙色ナビゲーション

Web UI

**desktop-18922e49437d6bbb.png**

![固定の橙色ナビゲーション・e1](assets/analysis-r06-01-desktop-header-e1.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**観測した表現**

- **形状：** 橙の横長面の下側の角が大きく丸い。
- **文字表現：** 和文ラベルの下に小さい英字を揃え、右へ公式アカウントの記号をまとめる。
- **装飾：** 右の橙面に大きな紋章の線が薄く反復する。

**ニュアンス・解釈（仮説）**

和文から目的の章を拾い、細い英字を添えて学園内の案内標識のように見せる。

**応用方法**

ロゴ・主ナビ・外部アカウントの3区画に分け、文字の上下軸を反復する。

**適用上の注意**

画像はDesktop幅1440 px。固定バーの高さはスクロール時に本文へかかる。

#### 02. 屋外と室内の360度動画から告知PVへ続く3列

Web UI

**desktop-scroll-002.png**

![屋外と室内の360度動画から告知PVへ続く3列・e2](assets/analysis-r06-02-media-grid-e2.png)

[元画像](assets/desktop-scroll-002.png) の切り抜き

**mobile-scroll-003.png**

![屋外と室内の360度動画から告知PVへ続く3列・e4](assets/analysis-r06-02-media-grid-e4.png)

[元画像](assets/mobile-scroll-003.png) の切り抜き

**mobile-scroll-004.png**

![屋外と室内の360度動画から告知PVへ続く3列・e5](assets/analysis-r06-02-media-grid-e5.png)

[元画像](assets/mobile-scroll-004.png) の切り抜き

**mobile-scroll-005.png**

![屋外と室内の360度動画から告知PVへ続く3列・e6](assets/analysis-r06-02-media-grid-e6.png)

[元画像](assets/mobile-scroll-005.png) の切り抜き

**観測した表現**

- **配置：** 画像と脚注を一組とし、Desktopで3列、Mobileで1列にする。
- **形状：** 細金線の外枠と内側の対角丸は、章動画・360度動画・PVに共通。
- **文字表現：** 少し小さい薄灰色の脚注を画像の左縁から読む。

**ニュアンス・解釈（仮説）**

映像内容が違っても同じ閲覧単位と見えるため、一覧で種類の違いを比べやすい。

**応用方法**

画像内容に依存せず、外枠・再生印・脚注の配置を分離し、列数変更時にも形を保つ。

**適用上の注意**

絵の上の印が被写体を隠し過ぎないこと。動画の再生や360度操作は分析の観測対象外。

#### 03. 色調が異なる室内画像でも同じ中央再生印

Web UI

**desktop-scroll-002.png**

![色調が異なる室内画像でも同じ中央再生印・e2](assets/analysis-r06-03-play-glyph-e2.png)

[元画像](assets/desktop-scroll-002.png) の切り抜き

**mobile-scroll-003.png**

![色調が異なる室内画像でも同じ中央再生印・e4](assets/analysis-r06-03-play-glyph-e4.png)

[元画像](assets/mobile-scroll-003.png) の切り抜き

**mobile-scroll-004.png**

![色調が異なる室内画像でも同じ中央再生印・e5](assets/analysis-r06-03-play-glyph-e5.png)

[元画像](assets/mobile-scroll-004.png) の切り抜き

**mobile-scroll-005.png**

![色調が異なる室内画像でも同じ中央再生印・e6](assets/analysis-r06-03-play-glyph-e6.png)

[元画像](assets/mobile-scroll-005.png) の切り抜き

**観測した表現**

- **形状：** 輪郭を抑えた淡い半透明の円に、小さな橙の右向き三角を置く。
- **奥行き・レイヤー：** 円を透かして画像の明暗が残る。文字が多い動画にも同じ中心位置を使う。

**ニュアンス・解釈（仮説）**

媒体を覆い切らずに、写真から操作の面だけを手前に起こして見せる。

**応用方法**

色のばらつくサムネイルに単色アイコンを載せるとき、円の明度を固定して三角を離す。

**適用上の注意**

半透明の程度は実測していない。明暗の強い絵で記号の可読性を別途確認する。

#### 04. 右上に固定されたMENU

Web UI

**mobile-4bf0b2d86bfd180a.png**

![右上に固定されたMENU・e3](assets/analysis-r06-04-mobile-menu-e3.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**観測した表現**

- **形状：** 右に接した橙のMENUに内側の細線と左下の丸みがある。
- **文字表現：** 白い小文字ラベルの横に線と小さな装飾を揃える。
- **配置：** 同じ高さで左にロゴが残り、Desktopの横一列は省かれる。

**ニュアンス・解釈（仮説）**

ブランドと操作の入口が左右に分かれ、画面中央を本文に渡せる。

**応用方法**

小幅ではロゴと開閉の入口を離し、引き続き色と角の形で関連を示す。

**適用上の注意**

閉じた状態を観測。開いたナビやタッチ範囲は分析していない。

## Run 5

### 個別デザイン要素の分析（Micro）

#### 02. Movie・Fankit・Comicsの横並び

Web UI

**desktop-18922e49437d6bbb.png**

![Movie・Fankit・Comicsの横並び・e1](assets/analysis-r05-02-media-tabs-e1.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**mobile-4bf0b2d86bfd180a.png**

![Movie・Fankit・Comicsの横並び・e3](assets/analysis-r05-02-media-tabs-e3.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**観測した表現**

- **配色：** Movieは橙の塗り、FankitとComicsは白地に橙の輪郭。
- **形状：** 同じ背丈と対角の丸みの小さい項目が横並び。

**ニュアンス・解釈（仮説）**

選択中の項目をラベル面の差で識別できる。

**応用方法**

区分が少ない場合は同じ寸法のラベルを横に揃え、塗りと枠で選択を伝える。

**適用上の注意**

保有する動画数や各タブの内容の違いは静止画の対象外。

#### 03. サムネイルと脚注の横3列

Web UI

**desktop-18922e49437d6bbb.png**

![サムネイルと脚注の横3列・e1](assets/analysis-r05-03-media-grid-e1.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**desktop-scroll-001.png**

![サムネイルと脚注の横3列・e2](assets/analysis-r05-03-media-grid-e2.png)

[元画像](assets/desktop-scroll-001.png) の切り抜き

**mobile-4bf0b2d86bfd180a.png**

![サムネイルと脚注の横3列・e3](assets/analysis-r05-03-media-grid-e3.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**mobile-scroll-001.png**

![サムネイルと脚注の横3列・e4](assets/analysis-r05-03-media-grid-e4.png)

[元画像](assets/mobile-scroll-001.png) の切り抜き

**mobile-scroll-002.png**

![サムネイルと脚注の横3列・e5](assets/analysis-r05-03-media-grid-e5.png)

[元画像](assets/mobile-scroll-002.png) の切り抜き

**観測した表現**

- **配置：** 画像と脚注を一組とし、Desktopで3列、Mobileで1列にする。
- **形状：** 細金線の外枠と内側の対角丸は、章動画・360度動画・PVに共通。
- **文字表現：** 少し小さい薄灰色の脚注を画像の左縁から読む。

**ニュアンス・解釈（仮説）**

映像内容が違っても同じ閲覧単位と見えるため、一覧で種類の違いを比べやすい。

**応用方法**

画像内容に依存せず、外枠・再生印・脚注の配置を分離し、列数変更時にも形を保つ。

**適用上の注意**

絵の上の印が被写体を隠し過ぎないこと。動画の再生や360度操作は分析の観測対象外。

#### 04. 半透明の円に橙色三角を置く再生印

Web UI

**desktop-18922e49437d6bbb.png**

![半透明の円に橙色三角を置く再生印・e1](assets/analysis-r05-04-play-glyph-e1.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**desktop-scroll-001.png**

![半透明の円に橙色三角を置く再生印・e2](assets/analysis-r05-04-play-glyph-e2.png)

[元画像](assets/desktop-scroll-001.png) の切り抜き

**mobile-4bf0b2d86bfd180a.png**

![半透明の円に橙色三角を置く再生印・e3](assets/analysis-r05-04-play-glyph-e3.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**mobile-scroll-001.png**

![半透明の円に橙色三角を置く再生印・e4](assets/analysis-r05-04-play-glyph-e4.png)

[元画像](assets/mobile-scroll-001.png) の切り抜き

**mobile-scroll-002.png**

![半透明の円に橙色三角を置く再生印・e5](assets/analysis-r05-04-play-glyph-e5.png)

[元画像](assets/mobile-scroll-002.png) の切り抜き

**観測した表現**

- **形状：** 輪郭を抑えた淡い半透明の円に、小さな橙の右向き三角を置く。
- **奥行き・レイヤー：** 円を透かして画像の明暗が残る。文字が多い動画にも同じ中心位置を使う。

**ニュアンス・解釈（仮説）**

媒体を覆い切らずに、写真から操作の面だけを手前に起こして見せる。

**応用方法**

色のばらつくサムネイルに単色アイコンを載せるとき、円の明度を固定して三角を離す。

**適用上の注意**

半透明の程度は実測していない。明暗の強い絵で記号の可読性を別途確認する。

#### 05. 固定の橙色ナビゲーション

Web UI

**desktop-18922e49437d6bbb.png**

![固定の橙色ナビゲーション・e1](assets/analysis-r05-05-desktop-header-e1.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**観測した表現**

- **形状：** 橙の横長面の下側の角が大きく丸い。
- **文字表現：** 和文ラベルの下に小さい英字を揃え、右へ公式アカウントの記号をまとめる。
- **装飾：** 右の橙面に大きな紋章の線が薄く反復する。

**ニュアンス・解釈（仮説）**

和文から目的の章を拾い、細い英字を添えて学園内の案内標識のように見せる。

**応用方法**

ロゴ・主ナビ・外部アカウントの3区画に分け、文字の上下軸を反復する。

**適用上の注意**

画像はDesktop幅1440 px。固定バーの高さはスクロール時に本文へかかる。

#### 06. 右上に固定されたMENU

Web UI

**mobile-4bf0b2d86bfd180a.png**

![右上に固定されたMENU・e3](assets/analysis-r05-06-mobile-menu-e3.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**観測した表現**

- **形状：** 右に接した橙のMENUに内側の細線と左下の丸みがある。
- **文字表現：** 白い小文字ラベルの横に線と小さな装飾を揃える。
- **配置：** 同じ高さで左にロゴが残り、Desktopの横一列は省かれる。

**ニュアンス・解釈（仮説）**

ブランドと操作の入口が左右に分かれ、画面中央を本文に渡せる。

**応用方法**

小幅ではロゴと開閉の入口を離し、引き続き色と角の形で関連を示す。

**適用上の注意**

閉じた状態を観測。開いたナビやタッチ範囲は分析していない。

## Run 4

### 個別デザイン要素の分析（Micro）

#### 01. 固定の橙色ナビゲーション

Web UI

**desktop-18922e49437d6bbb.png**

![固定の橙色ナビゲーション・e1](assets/analysis-r04-01-desktop-header-e1.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**観測した表現**

- **形状：** 橙の横長面の下側の角が大きく丸い。
- **文字表現：** 和文ラベルの下に小さい英字を揃え、右へ公式アカウントの記号をまとめる。
- **装飾：** 右の橙面に大きな紋章の線が薄く反復する。

**ニュアンス・解釈（仮説）**

和文から目的の章を拾い、細い英字を添えて学園内の案内標識のように見せる。

**応用方法**

ロゴ・主ナビ・外部アカウントの3区画に分け、文字の上下軸を反復する。

**適用上の注意**

画像はDesktop幅1440 px。固定バーの高さはスクロール時に本文へかかる。

#### 02. 配信ストアと半透明の製品情報面

Web UI

**desktop-scroll-004.png**

![配信ストアと半透明の製品情報面・e2](assets/analysis-r04-02-stores-e2.png)

[元画像](assets/desktop-scroll-004.png) の切り抜き

**mobile-scroll-009.png**

![配信ストアと半透明の製品情報面・e5](assets/analysis-r04-02-stores-e5.png)

[元画像](assets/mobile-scroll-009.png) の切り抜き

**観測した表現**

- **表面処理：** 仕様面の背後に淡い校舎風の写真が敷かれ、仕様欄の内側は白く読める濃さが保たれる。
- **配置：** ストアの黒いボタン群が仕様情報の上に配置される。

**ニュアンス・解釈（仮説）**

入手案内から仕様へ進む二つの情報密度を、淡い地の一続きの面で束ねる。

**応用方法**

製品情報カードは背景写真を浅く敷き、ボタンと長文仕様の列だけ密度を上げる。

**適用上の注意**

写真のコントラストを下げても文字とボタンのコントラストの確認が必要。

#### 04. 共有・関連バナーのブロック

Web UI

**desktop-scroll-005.png**

![共有・関連バナーのブロック・e3](assets/analysis-r04-04-footer-links-e3.png)

[元画像](assets/desktop-scroll-005.png) の切り抜き

**mobile-scroll-009.png**

![共有・関連バナーのブロック・e5](assets/analysis-r04-04-footer-links-e5.png)

[元画像](assets/mobile-scroll-009.png) の切り抜き

**mobile-scroll-010.png**

![共有・関連バナーのブロック・e6](assets/analysis-r04-04-footer-links-e6.png)

[元画像](assets/mobile-scroll-010.png) の切り抜き

**観測した表現**

- **配置：** 共有の丸アイコンの下に、小型の関連バナーが2列で並ぶ。
- **配色：** 淡い背景に暗いバナーと明るいバナーが交互に見える。

**ニュアンス・解釈（仮説）**

短い共有操作と別目的の移動を上下で分けつつ、同じ製品情報面として読める。

**応用方法**

フッターでは共有を一行、関連先を複数列にし、ラベルの密度が高い会社情報をさらに下の帯へ移す。

**適用上の注意**

小さな画面では法務リンクと販促リンクの間に色面と余白の切替を残す。

#### 05. 法務リンクと企業ロゴ

Web UI

**desktop-scroll-005.png**

![法務リンクと企業ロゴ・e3](assets/analysis-r04-05-legal-footer-e3.png)

[元画像](assets/desktop-scroll-005.png) の切り抜き

**mobile-scroll-010.png**

![法務リンクと企業ロゴ・e6](assets/analysis-r04-05-legal-footer-e6.png)

[元画像](assets/mobile-scroll-010.png) の切り抜き

**観測した表現**

- **配置：** 法務リンクの列が企業ロゴの上にあり、狭幅では複数行に折り返す。
- **配色：** 製品面から無彩色に近い帯へ切り替わる。

**ニュアンス・解釈（仮説）**

販促や作品情報の区間が終わったことを淡い面の切替で示す。

**応用方法**

製品の関連リンクと運営主体の基本情報を別の背景面に載せて行先を整理する。

**適用上の注意**

ページ末尾の静止状態を観測。リンク遷移や操作の可否は評価対象外。

#### 06. 右上に固定されたMENU

Web UI

**mobile-4bf0b2d86bfd180a.png**

![右上に固定されたMENU・e4](assets/analysis-r04-06-mobile-menu-e4.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**観測した表現**

- **形状：** 右に接した橙のMENUに内側の細線と左下の丸みがある。
- **文字表現：** 白い小文字ラベルの横に線と小さな装飾を揃える。
- **配置：** 同じ高さで左にロゴが残り、Desktopの横一列は省かれる。

**ニュアンス・解釈（仮説）**

ブランドと操作の入口が左右に分かれ、画面中央を本文に渡せる。

**応用方法**

小幅ではロゴと開閉の入口を離し、引き続き色と角の形で関連を示す。

**適用上の注意**

閉じた状態を観測。開いたナビやタッチ範囲は分析していない。

## Run 3

### 個別デザイン要素の分析（Micro）

#### 01. 固定の橙色ナビゲーション

Web UI

**desktop-18922e49437d6bbb.png**

![固定の橙色ナビゲーション・e1](assets/analysis-r03-01-desktop-header-e1.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**観測した表現**

- **形状：** 橙の横長面の下側の角が大きく丸い。
- **文字表現：** 和文ラベルの下に小さい英字を揃え、右へ公式アカウントの記号をまとめる。
- **装飾：** 右の橙面に大きな紋章の線が薄く反復する。

**ニュアンス・解釈（仮説）**

和文から目的の章を拾い、細い英字を添えて学園内の案内標識のように見せる。

**応用方法**

ロゴ・主ナビ・外部アカウントの3区画に分け、文字の上下軸を反復する。

**適用上の注意**

画像はDesktop幅1440 px。固定バーの高さはスクロール時に本文へかかる。

#### 02. PV群の末尾と脚注

Web UI

**desktop-scroll-003.png**

![PV群の末尾と脚注・e2](assets/analysis-r03-02-media-grid-e2.png)

[元画像](assets/desktop-scroll-003.png) の切り抜き

**mobile-scroll-006.png**

![PV群の末尾と脚注・e4](assets/analysis-r03-02-media-grid-e4.png)

[元画像](assets/mobile-scroll-006.png) の切り抜き

**mobile-scroll-007.png**

![PV群の末尾と脚注・e5](assets/analysis-r03-02-media-grid-e5.png)

[元画像](assets/mobile-scroll-007.png) の切り抜き

**観測した表現**

- **配置：** 画像と脚注を一組とし、Desktopで3列、Mobileで1列にする。
- **形状：** 細金線の外枠と内側の対角丸は、章動画・360度動画・PVに共通。
- **文字表現：** 少し小さい薄灰色の脚注を画像の左縁から読む。

**ニュアンス・解釈（仮説）**

映像内容が違っても同じ閲覧単位と見えるため、一覧で種類の違いを比べやすい。

**応用方法**

画像内容に依存せず、外枠・再生印・脚注の配置を分離し、列数変更時にも形を保つ。

**適用上の注意**

絵の上の印が被写体を隠し過ぎないこと。動画の再生や360度操作は分析の観測対象外。

#### 03. 学園案内の暗い現在地を含む2列ナビ

Web UI

**desktop-scroll-003.png**

![学園案内の暗い現在地を含む2列ナビ・e2](assets/analysis-r03-03-section-nav-e2.png)

[元画像](assets/desktop-scroll-003.png) の切り抜き

**mobile-scroll-007.png**

![学園案内の暗い現在地を含む2列ナビ・e5](assets/analysis-r03-03-section-nav-e5.png)

[元画像](assets/mobile-scroll-007.png) の切り抜き

**mobile-scroll-008.png**

![学園案内の暗い現在地を含む2列ナビ・e6](assets/analysis-r03-03-section-nav-e6.png)

[元画像](assets/mobile-scroll-008.png) の切り抜き

**観測した表現**

- **形状：** 横長のカードに右上・左下の丸み、内側をたどる細線、右寄りの矢印を持つ。
- **文字表現：** 和文は明るい小札に置き、英字章名を大きく薄く面の奥に置く。
- **配色：** 内ページの現在地は橙から暗い写真面へ変わる。同じ形と短い和文で位置を保つ。

**ニュアンス・解釈（仮説）**

形の反復で一覧と分かり、現在地は色面の例外として見つけやすい。

**応用方法**

2列・1列で同じカード順と左のラベル軸を保ち、選択中は面の明暗を切り替える。

**適用上の注意**

Homeは橙色のカード群を確認。各内ページの現在地は対応する画像で判断する。

#### 04. 右上に固定されたMENU

Web UI

**mobile-4bf0b2d86bfd180a.png**

![右上に固定されたMENU・e3](assets/analysis-r03-04-mobile-menu-e3.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**観測した表現**

- **形状：** 右に接した橙のMENUに内側の細線と左下の丸みがある。
- **文字表現：** 白い小文字ラベルの横に線と小さな装飾を揃える。
- **配置：** 同じ高さで左にロゴが残り、Desktopの横一列は省かれる。

**ニュアンス・解釈（仮説）**

ブランドと操作の入口が左右に分かれ、画面中央を本文に渡せる。

**応用方法**

小幅ではロゴと開閉の入口を離し、引き続き色と角の形で関連を示す。

**適用上の注意**

閉じた状態を観測。開いたナビやタッチ範囲は分析していない。

## Run 2

### 個別デザイン要素の分析（Micro）

#### 01. 固定の橙色ナビゲーション

Web UI

**desktop-18922e49437d6bbb.png**

![固定の橙色ナビゲーション・e1](assets/analysis-r02-01-desktop-header-e1.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**観測した表現**

- **形状：** 橙の横長面の下側の角が大きく丸い。
- **文字表現：** 和文ラベルの下に小さい英字を揃え、右へ公式アカウントの記号をまとめる。
- **装飾：** 右の橙面に大きな紋章の線が薄く反復する。

**ニュアンス・解釈（仮説）**

和文から目的の章を拾い、細い英字を添えて学園内の案内標識のように見せる。

**応用方法**

ロゴ・主ナビ・外部アカウントの3区画に分け、文字の上下軸を反復する。

**適用上の注意**

画像はDesktop幅1440 px。固定バーの高さはスクロール時に本文へかかる。

#### 02. 屋外と室内の360度動画から告知PVへ続く3列

Web UI

**desktop-scroll-002.png**

![屋外と室内の360度動画から告知PVへ続く3列・e2](assets/analysis-r02-02-media-grid-e2.png)

[元画像](assets/desktop-scroll-002.png) の切り抜き

**mobile-scroll-003.png**

![屋外と室内の360度動画から告知PVへ続く3列・e4](assets/analysis-r02-02-media-grid-e4.png)

[元画像](assets/mobile-scroll-003.png) の切り抜き

**mobile-scroll-004.png**

![屋外と室内の360度動画から告知PVへ続く3列・e5](assets/analysis-r02-02-media-grid-e5.png)

[元画像](assets/mobile-scroll-004.png) の切り抜き

**mobile-scroll-005.png**

![屋外と室内の360度動画から告知PVへ続く3列・e6](assets/analysis-r02-02-media-grid-e6.png)

[元画像](assets/mobile-scroll-005.png) の切り抜き

**観測した表現**

- **配置：** 画像と脚注を一組とし、Desktopで3列、Mobileで1列にする。
- **形状：** 細金線の外枠と内側の対角丸は、章動画・360度動画・PVに共通。
- **文字表現：** 少し小さい薄灰色の脚注を画像の左縁から読む。

**ニュアンス・解釈（仮説）**

映像内容が違っても同じ閲覧単位と見えるため、一覧で種類の違いを比べやすい。

**応用方法**

画像内容に依存せず、外枠・再生印・脚注の配置を分離し、列数変更時にも形を保つ。

**適用上の注意**

絵の上の印が被写体を隠し過ぎないこと。動画の再生や360度操作は分析の観測対象外。

#### 03. 色調が異なる室内画像でも同じ中央再生印

Web UI

**desktop-scroll-002.png**

![色調が異なる室内画像でも同じ中央再生印・e2](assets/analysis-r02-03-play-glyph-e2.png)

[元画像](assets/desktop-scroll-002.png) の切り抜き

**mobile-scroll-003.png**

![色調が異なる室内画像でも同じ中央再生印・e4](assets/analysis-r02-03-play-glyph-e4.png)

[元画像](assets/mobile-scroll-003.png) の切り抜き

**mobile-scroll-004.png**

![色調が異なる室内画像でも同じ中央再生印・e5](assets/analysis-r02-03-play-glyph-e5.png)

[元画像](assets/mobile-scroll-004.png) の切り抜き

**mobile-scroll-005.png**

![色調が異なる室内画像でも同じ中央再生印・e6](assets/analysis-r02-03-play-glyph-e6.png)

[元画像](assets/mobile-scroll-005.png) の切り抜き

**観測した表現**

- **形状：** 輪郭を抑えた淡い半透明の円に、小さな橙の右向き三角を置く。
- **奥行き・レイヤー：** 円を透かして画像の明暗が残る。文字が多い動画にも同じ中心位置を使う。

**ニュアンス・解釈（仮説）**

媒体を覆い切らずに、写真から操作の面だけを手前に起こして見せる。

**応用方法**

色のばらつくサムネイルに単色アイコンを載せるとき、円の明度を固定して三角を離す。

**適用上の注意**

半透明の程度は実測していない。明暗の強い絵で記号の可読性を別途確認する。

#### 04. 右上に固定されたMENU

Web UI

**mobile-4bf0b2d86bfd180a.png**

![右上に固定されたMENU・e3](assets/analysis-r02-04-mobile-menu-e3.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**観測した表現**

- **形状：** 右に接した橙のMENUに内側の細線と左下の丸みがある。
- **文字表現：** 白い小文字ラベルの横に線と小さな装飾を揃える。
- **配置：** 同じ高さで左にロゴが残り、Desktopの横一列は省かれる。

**ニュアンス・解釈（仮説）**

ブランドと操作の入口が左右に分かれ、画面中央を本文に渡せる。

**応用方法**

小幅ではロゴと開閉の入口を離し、引き続き色と角の形で関連を示す。

**適用上の注意**

閉じた状態を観測。開いたナビやタッチ範囲は分析していない。

## Run 1

### 個別デザイン要素の分析（Micro）

#### 02. Movie・Fankit・Comicsの横並び

Web UI

**desktop-18922e49437d6bbb.png**

![Movie・Fankit・Comicsの横並び・e1](assets/analysis-r01-02-media-tabs-e1.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**mobile-4bf0b2d86bfd180a.png**

![Movie・Fankit・Comicsの横並び・e3](assets/analysis-r01-02-media-tabs-e3.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**観測した表現**

- **配色：** Movieは橙の塗り、FankitとComicsは白地に橙の輪郭。
- **形状：** 同じ背丈と対角の丸みの小さい項目が横並び。

**ニュアンス・解釈（仮説）**

選択中の項目をラベル面の差で識別できる。

**応用方法**

区分が少ない場合は同じ寸法のラベルを横に揃え、塗りと枠で選択を伝える。

**適用上の注意**

保有する動画数や各タブの内容の違いは静止画の対象外。

#### 03. サムネイルと脚注の横3列

Web UI

**desktop-18922e49437d6bbb.png**

![サムネイルと脚注の横3列・e1](assets/analysis-r01-03-media-grid-e1.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**desktop-scroll-001.png**

![サムネイルと脚注の横3列・e2](assets/analysis-r01-03-media-grid-e2.png)

[元画像](assets/desktop-scroll-001.png) の切り抜き

**mobile-4bf0b2d86bfd180a.png**

![サムネイルと脚注の横3列・e3](assets/analysis-r01-03-media-grid-e3.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**mobile-scroll-001.png**

![サムネイルと脚注の横3列・e4](assets/analysis-r01-03-media-grid-e4.png)

[元画像](assets/mobile-scroll-001.png) の切り抜き

**mobile-scroll-002.png**

![サムネイルと脚注の横3列・e5](assets/analysis-r01-03-media-grid-e5.png)

[元画像](assets/mobile-scroll-002.png) の切り抜き

**観測した表現**

- **配置：** 画像と脚注を一組とし、Desktopで3列、Mobileで1列にする。
- **形状：** 細金線の外枠と内側の対角丸は、章動画・360度動画・PVに共通。
- **文字表現：** 少し小さい薄灰色の脚注を画像の左縁から読む。

**ニュアンス・解釈（仮説）**

映像内容が違っても同じ閲覧単位と見えるため、一覧で種類の違いを比べやすい。

**応用方法**

画像内容に依存せず、外枠・再生印・脚注の配置を分離し、列数変更時にも形を保つ。

**適用上の注意**

絵の上の印が被写体を隠し過ぎないこと。動画の再生や360度操作は分析の観測対象外。

#### 04. 半透明の円に橙色三角を置く再生印

Web UI

**desktop-18922e49437d6bbb.png**

![半透明の円に橙色三角を置く再生印・e1](assets/analysis-r01-04-play-glyph-e1.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**desktop-scroll-001.png**

![半透明の円に橙色三角を置く再生印・e2](assets/analysis-r01-04-play-glyph-e2.png)

[元画像](assets/desktop-scroll-001.png) の切り抜き

**mobile-4bf0b2d86bfd180a.png**

![半透明の円に橙色三角を置く再生印・e3](assets/analysis-r01-04-play-glyph-e3.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**mobile-scroll-001.png**

![半透明の円に橙色三角を置く再生印・e4](assets/analysis-r01-04-play-glyph-e4.png)

[元画像](assets/mobile-scroll-001.png) の切り抜き

**mobile-scroll-002.png**

![半透明の円に橙色三角を置く再生印・e5](assets/analysis-r01-04-play-glyph-e5.png)

[元画像](assets/mobile-scroll-002.png) の切り抜き

**観測した表現**

- **形状：** 輪郭を抑えた淡い半透明の円に、小さな橙の右向き三角を置く。
- **奥行き・レイヤー：** 円を透かして画像の明暗が残る。文字が多い動画にも同じ中心位置を使う。

**ニュアンス・解釈（仮説）**

媒体を覆い切らずに、写真から操作の面だけを手前に起こして見せる。

**応用方法**

色のばらつくサムネイルに単色アイコンを載せるとき、円の明度を固定して三角を離す。

**適用上の注意**

半透明の程度は実測していない。明暗の強い絵で記号の可読性を別途確認する。

#### 05. 固定の橙色ナビゲーション

Web UI

**desktop-18922e49437d6bbb.png**

![固定の橙色ナビゲーション・e1](assets/analysis-r01-05-desktop-header-e1.png)

[元画像](assets/desktop-18922e49437d6bbb.png) の切り抜き

**観測した表現**

- **形状：** 橙の横長面の下側の角が大きく丸い。
- **文字表現：** 和文ラベルの下に小さい英字を揃え、右へ公式アカウントの記号をまとめる。
- **装飾：** 右の橙面に大きな紋章の線が薄く反復する。

**ニュアンス・解釈（仮説）**

和文から目的の章を拾い、細い英字を添えて学園内の案内標識のように見せる。

**応用方法**

ロゴ・主ナビ・外部アカウントの3区画に分け、文字の上下軸を反復する。

**適用上の注意**

画像はDesktop幅1440 px。固定バーの高さはスクロール時に本文へかかる。

#### 06. 右上に固定されたMENU

Web UI

**mobile-4bf0b2d86bfd180a.png**

![右上に固定されたMENU・e3](assets/analysis-r01-06-mobile-menu-e3.png)

[元画像](assets/mobile-4bf0b2d86bfd180a.png) の切り抜き

**観測した表現**

- **形状：** 右に接した橙のMENUに内側の細線と左下の丸みがある。
- **文字表現：** 白い小文字ラベルの横に線と小さな装飾を揃える。
- **配置：** 同じ高さで左にロゴが残り、Desktopの横一列は省かれる。

**ニュアンス・解釈（仮説）**

ブランドと操作の入口が左右に分かれ、画面中央を本文に渡せる。

**応用方法**

小幅ではロゴと開閉の入口を離し、引き続き色と角の形で関連を示す。

**適用上の注意**

閉じた状態を観測。開いたナビやタッチ範囲は分析していない。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"d3c8fadd-01e7-4e97-b153-a61ddb83f469"` |
| genre | `"ui"` |
| title | `"学園アイドルマスター — Media：デザイン分析 — UI"` |
| run_ids | `["dad4e358-8c2a-4fe0-be2e-eeca89ae7e19","d83c5be9-cd18-4b04-93b9-32b6b3af0d7f","1c396894-c9be-46ce-b332-7a4a8b331027","93fc3b9f-2f3e-4fd8-ab64-9fb997574af4","d4dcf120-eae1-45a6-be28-5dfff2151cfa","7f5b542d-f5c0-47af-8bf5-f88353b7ac24","a81e65e9-dfae-4e6d-8535-1fe46f49aa1a","cf953778-c151-4ff1-b3e1-e24ea6887eef","3d126546-daa6-4acf-8e74-781263e55d50"]` |

</details>
