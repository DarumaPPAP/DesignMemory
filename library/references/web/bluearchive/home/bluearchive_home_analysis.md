# ブルーアーカイブ — Home：デザイン分析

[登録資料](bluearchive_home.md)

## 要素別分析（第2回）

### 全体プレビュー・分析マップ

**desktop.png** · [元画像](assets/desktop.png)

![番号付き分析マップ](assets/analysis-r02-e1-map.png)

**mobile.png** · [元画像](assets/mobile.png)

![番号付き分析マップ](assets/analysis-r02-e2-map.png)

番号は下の要素見出しと対応します。

### デザインの全体的な特徴

青空から水辺まで細かな網点が広がり、発光するシアンと白がロゴ・縦書きコピー・メニューの目印に反復する。右の読み物は星付きの切り抜きやシール状の文字で絵の密度を上げ、左の入手案内は四角い暗色面にまとまる。Mobileの保存画では、その両群の背後まで人物のシルエットが伸びる。

### 01. 濃紺の帯とシアンのナビゲーション印

Web UI

![濃紺の帯とシアンのナビゲーション印・e1](assets/analysis-r02-01-nav-strip-e1.png)

[元画像](assets/desktop.png) の切り抜き

![濃紺の帯とシアンのナビゲーション印・e2](assets/analysis-r02-01-nav-strip-e2.png)

[元画像](assets/mobile.png) の切り抜き

**観測した表現**

- **表面処理：** Desktopの帯の内側には暗くなった雲や塔が見え、下端で明るい空へ切り替わる。Mobileも上端に濃紺の帯が横切る。
- **文字表現：** Desktopでは白い小さな大文字を広い字間で並べ、HOMEの上辺にシアンの横棒が付く。Mobileでは左の三本線と中央のシアン・白のロゴが目立つ。

**ニュアンス・解釈（仮説）**

濃紺の帯は空と連続しつつ、空より暗い面に文字を集めることで操作の位置を定めているように見える。

**応用方法**

明るい風景を背景にしたサイトで、ヘッダーの下まで絵を伸ばし、その上に暗色面を置く。横並びの選択印と狭幅のメニュー印に同じ高彩度の色を割り当てる。

**適用上の注意**

背景の白い雲がヘッダーを横切る状態でも、最も細い文字と選択印を原寸で判別できるか確認する。

### 02. 空と支柱を横断する青い網点

背景

![空と支柱を横断する青い網点・e1](assets/analysis-r02-02-sky-screen-e1.png)

[元画像](assets/desktop.png) の切り抜き

![空と支柱を横断する青い網点・e2](assets/analysis-r02-02-sky-screen-e2.png)

[元画像](assets/mobile.png) の切り抜き

**観測した表現**

- **質感：** 均等なピッチの細かな四角い点が空と雲を横断する。Desktopでは硬い白色の支柱の周囲に、Mobileでは白い縦線と散った明るい粒の周囲に広がる。
- **光・影：** 雲の明るい塊と空の青の間には連続する明暗差があり、その上で網点の規則正しい細部が見える。

**ニュアンス・解釈（仮説）**

同じ粒度のパターンが遠景と前景をまたぐため、風景をスクリーン越しに見ているような印象が生まれる。

**応用方法**

空・遠景・直線的な設備を組み合わせた背景に、低コントラストで等間隔の角点を一面に敷く。光の粒は疎らに散らし、角点と粒の密度に差を付ける。

**適用上の注意**

縮小や画面密度の違いで規則模様が縞に見えないかを確認し、本文や操作ラベルの背後では濃度を落とす。

### 03. 軌道線を通したシアンと白のロゴ

イラスト・映像素材

![軌道線を通したシアンと白のロゴ・e1](assets/analysis-r02-03-wordmark-e1.png)

[元画像](assets/desktop.png) の切り抜き

![軌道線を通したシアンと白のロゴ・e2](assets/analysis-r02-03-wordmark-e2.png)

[元画像](assets/mobile.png) の切り抜き

**観測した表現**

- **形状：** Desktopでは傾いた太い字形がシアンから白へ切り替わる。中央を白い斜めの弧と先の鋭いシアンの斜線が横切り、下に白い欧文が付く。
- **構図：** Desktopでは空の中央に大きく離して置かれ、Mobileでは胴体上へ縮小され、右のノート絵柄と近接する。Mobileの帯内には別の大きさのロゴも見える。

**ニュアンス・解釈（仮説）**

文字の傾きと、それを横切る弧が、タイトルに方向を持たせているように見える。

**応用方法**

別テーマのワードマークに短い太字と細い軌道線を用いる場合は、字の傾きと線の斜め方向に差を付ける。貫通させる位置を字間付近に絞り、線を文字面より細くする。

**適用上の注意**

小さな表示や人物上では、細い軌道線と下段の欧文が埋もれやすい。周囲の絵柄と文字の外形を同じ縮尺で照合する。

### 04. 耳先のシルエットと背後の光輪

イラスト・映像素材

![耳先のシルエットと背後の光輪・e2](assets/analysis-r02-04-portrait-halo-e2.png)

[元画像](assets/mobile.png) の切り抜き

**観測した表現**

- **奥行き・レイヤー：** 青緑に光る楕円の線が灰紫の髪の奥に回り、手前の耳と頭部の輪郭でその一部が途切れる。人物の左には斜めの明るい長物が見える。
- **光・影：** 髪の上側に淡い明るい斑があり、暗い上着と明るい青空が隣り合う。網点は人物の暗部にも見える。

**ニュアンス・解釈（仮説）**

楕円の切れ目が頭部の前後を示し、粒の面を共有することで人物が街の背景に溶け込んで見える。

**応用方法**

プロフィール画面で人物を空に抜く場合は、細い楕円の一部を頭部で隠し、反対側を空に残す。明るい空と暗い服の境界を使い、頭部の輪郭が読める位置に飾りを置く。

**適用上の注意**

輪の明るい端や斜めの小物が目・耳先と接線を作るとシルエットが読みにくい。顔周辺の余白を小画面で確認する。

### 05. 明朝調の縦書きコピーと薄い六角形

イラスト・映像素材

![明朝調の縦書きコピーと薄い六角形・e1](assets/analysis-r02-05-vertical-copy-e1.png)

[元画像](assets/desktop.png) の切り抜き

![明朝調の縦書きコピーと薄い六角形・e2](assets/analysis-r02-05-vertical-copy-e2.png)

[元画像](assets/mobile.png) の切り抜き

**観測した表現**

- **文字表現：** Desktopでは右上から白い縦書きが二列に伸びる。太い縦画と細い横画のある大きな漢字に、小さい仮名が挟まる。Mobileにも右上端に小さな二列が見える。
- **装飾：** Desktopでは縦書きの周囲に淡い六角形が浮き、右端の大きな形は画面端で切れる。文字の周囲には淡いシアンの明るさがにじむ。

**ニュアンス・解釈（仮説）**

列ごとの縦のリズムが塔の直線を拾い、薄い図形が空の奥行きを足しているように見える。

**応用方法**

縦書きの短いコピーを空に重ねるなら、二列の開始位置をずらし、文字の陰に淡いにじみを付ける。幾何形の装飾は文字から外し、一部を画面端で裁つ。

**適用上の注意**

白い雲の上では細い画線が消えやすく、同じ二列を狭い幅へ縮小すると文字が読める大きさを割りやすい。

### 06. シアンのチャージボタンと暗色の入手バッジ

Web UI

![シアンのチャージボタンと暗色の入手バッジ・e1](assets/analysis-r02-06-store-stack-e1.png)

[元画像](assets/desktop.png) の切り抜き

![シアンのチャージボタンと暗色の入手バッジ・e2](assets/analysis-r02-06-store-stack-e2.png)

[元画像](assets/mobile.png) の切り抜き

**観測した表現**

- **表面処理：** チャージ案内はシアンから青へ移る角丸の面で、Desktopの右側に細かな白い点がある。Windows面は濃灰で、背後の橋や支柱がかすかに見える。
- **形状：** Windowsは大きな横長角丸に窓の記号と白い二段文字を置き、下段では黒いストアバッジ二枚を並べる。Mobileでも三段の形は保たれ、左下で小さく表示される。

**ニュアンス・解釈（仮説）**

同じ群の中でシアンの面と暗い面に異なる役割が見え、右側の絵入りバナーより端正な固まりに見える。

**応用方法**

入手の操作群では、主要プラットフォームを大きな暗色の横長面に置き、下に公式バッジを同じ高さで並べる。別系統の操作には上段の色面と地の細かな点で差を付ける。

**適用上の注意**

Mobileの縮尺をそのまま採用する場合は文字の判読性と実際のタップ領域を別に確認する。背景が暗い場合は透けた面の輪郭も検証する。

### 07. ノートと星を積んだ切り抜きバナー

Web UI

![ノートと星を積んだ切り抜きバナー・e1](assets/analysis-r02-07-notebook-sticker-e1.png)

[元画像](assets/desktop.png) の切り抜き

![ノートと星を積んだ切り抜きバナー・e2](assets/analysis-r02-07-notebook-sticker-e2.png)

[元画像](assets/mobile.png) の切り抜き

**観測した表現**

- **形状：** 傾いた青いノート、黄の星、丸い小物、太い見出しが一つの不定形な輪郭を作る。見出しの外周に白と暗色の縁があり、赤い破線が字の下を通る。
- **奥行き・レイヤー：** 字が小物の前、小物がノートの前に重なる。Desktopでは街、Mobileでは人物の胴の前に同じ形が浮く。

**ニュアンス・解釈（仮説）**

部品同士の段差と周囲の抜けによって、街や人物の上に文具のシールを貼ったように見える。

**応用方法**

更新告知の小さなサムネイルに、傾いた道具・短い太字・一点の暖色の星を前後三層で重ねる。外周の白と暗色の縁を背景との境界に使う。

**適用上の注意**

文字まで傾ける場合は、星や小物で最初と最後の字を隠さず、暗背景と明背景の両方で外形を保つ。

### 08. 水色とピンクの表題が画像枠をまたぐバナー

Web UI

![水色とピンクの表題が画像枠をまたぐバナー・e1](assets/analysis-r02-08-record-cover-e1.png)

[元画像](assets/desktop.png) の切り抜き

![水色とピンクの表題が画像枠をまたぐバナー・e2](assets/analysis-r02-08-record-cover-e2.png)

[元画像](assets/mobile.png) の切り抜き

**観測した表現**

- **文字表現：** 丸みのある水色とピンクの太い字が白く縁取られ、下の長方形のイラスト枠上辺にはみ出す。
- **装飾：** 表題の背後に紫の曲線面と白い点列があり、白地の人物の周囲には赤と緑の十字が散る。底辺は水色の帯に白い短文を置く。

**ニュアンス・解釈（仮説）**

柔らかな表題が外側へ跳ね出す一方、底辺の帯で視線が落ち着き、雑誌の小さな表紙のように見える。

**応用方法**

連載バナーでは白い絵の面を細枠で囲み、表題だけを上辺から出す。表題に二色と白フチを、読む入口に水平な単色帯を割り当てる。

**適用上の注意**

張り出した文字は隣のバナーと取り合いになる。狭幅でも表題と下帯の間に顔が見える高さを残す。

### 09. 漫画のコマ窓と黒縁の泡文字

Web UI

![漫画のコマ窓と黒縁の泡文字・e1](assets/analysis-r02-09-comic-cutout-e1.png)

[元画像](assets/desktop.png) の切り抜き

![漫画のコマ窓と黒縁の泡文字・e2](assets/analysis-r02-09-comic-cutout-e2.png)

[元画像](assets/mobile.png) の切り抜き

**観測した表現**

- **表面処理：** シアンの膨らんだ字に細かな明暗と暗い縁があり、黄色い小さな星が字の中に見える。右上に人物の頭が枠から出る。
- **画像表現：** 題字の下は白地の漫画コマで、小さな人物と吹き出しが見える。底辺の水色帯は濃く縁取った白文字で締める。

**ニュアンス・解釈（仮説）**

青い字の遊びと白黒で細かなコマの密度が切り替わり、画像の種類が小さい表示でも分かる構成に見える。

**応用方法**

漫画やコミュニティ投稿の入口に、実際のコマを明るい四角い窓で見せる。その上に暗い縁の短い色文字、端に頭や吹き出しの一部を重ね、下辺に一行の入口ラベルを置く。

**適用上の注意**

コマとラベルの両方を読ませようとすると縮小時に競合する。サムネイルの段階ではコマの区切りとラベルの字形が残る密度に抑える。

### Desktop・Mobileの違い

Desktopでは街と大きなロゴを中心に、三つの読み物が右下で横に並ぶ。Mobileでは人物の背後に街が残り、同じ読み物が右に縦積みで、左下の入手群と比べて大きい。空・網点・シアンの反復は両方に見える。人物の有無や構図の差が幅・取得時点・素材の違いのどれに由来するかは確定できない。

### 検索語（AI分析）

青い網点, 軌道線のロゴ, 縦書きコピー, 切り抜きバナー, シアンの縁取り

### 未観測・限界

- 静止画像のみ。時間変化・操作・内部実装は未観測。
- 保存PNGはDesktop 1440×900、Mobile 390×844の各1枚。中間幅、Mobile右上コピーの見えない上部、クリック領域と遷移先は未確認。

<details>
<summary>旧形式の分析記録（比較用）</summary>

## 分析記録 — 89921db9-ff44-425c-9b84-c2e73d3131e9

### 観測した特徴

| ID | 観点 | 観測事実 | 根拠・領域 |
|---|---|---|---|
| o1 | composition | 横長画面では、空と水を挟んで橋や建物が広がり、中央の空にシアンと白のロゴが載る。縦長画面では水辺の街並みに加えて人物が中央から右を大きく占め、ロゴの縮小表示が人物に重なる。 | [e1](assets/desktop.png)（ヒーロー中央から下部）; [e2](assets/mobile.png)（ヒーロー上部から下部、中央と右） |
| o2 | responsive | Desktopの濃色ヘッダーには小さな白いロゴ、横並びの英字ナビゲーション、右端のSNS表示がある。Mobileの濃色ヘッダーには左の三本線と中央のシアン・白のロゴが見える。 | [e1](assets/desktop.png)（最上段のヘッダー全幅）; [e2](assets/mobile.png)（最上段のヘッダー全幅） |
| o3 | layout | チャージセンターとWindows・App Store・Google Playへの案内は左側に、イラスト付きの3件の告知は右側にある。Desktopでは左の導線が中段から下にまとまり、右の告知は横並び。Mobileでは左の導線が下端近くに小さく集まり、右は縦積み。 | [e1](assets/desktop.png)（ヒーロー左下と右下）; [e2](assets/mobile.png)（ヒーロー左下と右中段から右下） |
| o4 | typography | 白い縦書きコピーはどちらもヒーロー右上寄りにある。Desktopでは大きな2列が中央より下まで伸びる。Mobileでは小さな2列が右上に収まり、中央の人物と右の告知より占有面積が小さい。 | [e1](assets/desktop.png)（ヒーロー右上から右中段）; [e2](assets/mobile.png)（ヒーロー右上端） |
| o5 | color | どちらも青空・シアンの円弧・細かな格子がヒーローに見える。Windowsとストアの案内は暗色地に白文字で、右の告知バナーは白・ピンク・シアンの文字やイラストを持つ。 | [e1](assets/desktop.png)（上部の空とヒーロー下部）; [e2](assets/mobile.png)（人物背後の空とヒーロー下部） |
| o6 | layout | ヒーロー下の白い帯に区切り線付きの規約リンクが並ぶ。Desktopでは一行。Mobileでは2行に収まり、その下にNEXON GamesとYostarのロゴが見える。 | [e1](assets/desktop.png)（白地の画面最下部）; [e2](assets/mobile.png)（ヒーロー直下の白いフッター） |

### ニュアンス・解釈

| 解釈（仮説） | 根拠 |
|---|---|
| 広い空、水面、シアンの反復は、都市の景色に軽さと透明感を添える。Mobileでは人物の占有面積が大きく、キャラクターの存在感が加わる。 | o1, o5 |
| 横幅によってヒーローの主役を街とロゴから人物へ振り、画面幅が変わってもヘッダーのロゴと空の配色で同じ作品だと認識できる可能性がある。 | o1, o2, o5 |
| 左右の位置と見た目の差は、入手・課金の操作と読み物・告知の入口を探し分ける手掛かりになり得る。Mobileでは右の告知が大きいため、入手が主目的の人には左下の小さい導線が見つけづらい可能性がある。 | o3, o5 |
| 規約リンクを白地に移すことで、世界観の画面から実務情報へ視覚的な区切りができる。 | o5, o6 |

### 応用できる技法

| 原則 | 適用方法 | 制約・注意点 | 根拠 |
|---|---|---|---|
| 縦横比に応じてヒーローの主役を組み替える | ゲームの発表サイトなら横長では舞台の広がりとタイトル、縦長では人物の顔とタイトルを先に見せる構図を個別に用意する。空の色やロゴの位置関係に共通の目印を残す。 | 短い画面や長い翻訳でも、顔・ロゴ・最優先ボタンが重ならず一読できるかを確認する。 | o1, o2, o4, o5 |
| 目的が異なるリンク群に位置と外観の手掛かりを与える | ゲームの入手導線は控えめな装飾のボタン群にまとめ、イベント紹介はサムネイル群にする。幅が足りない場合は目的ごとのグループを縦積みに組み直す。 | 入手が主目的なら最優先ボタンの文字とタップ領域を確保する。初見の利用者が入手と新着情報をそれぞれ初回の操作で選べるか確かめる。 | o3, o5 |
| 世界観を見せる領域と補足情報を背景で区切る | ビジュアルの直後に無地の帯を設け、規約や運営情報を一定の行間でまとめる。狭い画面では意味のまとまり単位で折り返す。 | 縮小だけで一行に収めると本文が読みにくくなる。最小幅と文字拡大時にリンク間の余白と区切り位置を確認する。 | o5, o6 |

### 検索語（AI分析）

水辺の都市, デバイス別ヒーロー, 縦書きコピー, ストア導線, 告知バナー

### 未観測・限界

- 静止画像のみ。時間変化・操作・内部実装は未観測。
- 対象はDesktop 1440×900とMobile 390×844の各1枚。画像下端より先のページ構成と中間幅での配置は未観測。
- 人物の有無や背景構図の差が、画面幅・タイミング・別素材のどれに由来するかは確定できない。告知やストアのクリック領域と遷移先も未確認。
- 縦書きコピーや小さなリンクの読みやすさ、目的のボタンを見つけるまでの時間は利用者テストで検証していない。

</details>

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"analysis"` |
| resource_id | `"3f21eb93-3c3d-4db9-9ef2-c0e2df405403"` |
| title | `"ブルーアーカイブ — Home：デザイン分析"` |
| runs | `[{"run_id":"89921db9-ff44-425c-9b84-c2e73d3131e9","analyzed_at":"2026-12-01T08:58:51.858411+00:00","analyst":"OpenAI Codex","model":"GPT-6","source_commit":"cf13539f1c3fb6bf88693bddcb655e682b00eba072e9fbf82752b7c467ae7793","coverage":"static-image","evidence":[{"id":"e1","path":"assets/desktop.png","sha256":"1dbfc1139e18a051155e90e65de07fc946ab1a7edfc97014464a1676b73b7e35"},{"id":"e2","path":"assets/mobile.png","sha256":"23bb6faca7d94739f25659f30171dc27e436eec906051f68eba77ad6f88ef52c"}],"input_sha256":"c1dbfc9fa7b3dcdd3e0a35caf44859e7c38cf549775e5448db27f22824d9552b"},{"run_id":"9505d9c6-4372-4992-a1dc-c8a1046015a6","analyzed_at":"2026-12-01T09:38:54.659980+00:00","analyst":"Codex","model":null,"source_commit":"ec8709284cdb588616934ed308cb9003e951c9faacd0eb20992497b06ac1b6da","coverage":"static-image","evidence":[{"id":"e1","path":"assets/desktop.png","sha256":"1dbfc1139e18a051155e90e65de07fc946ab1a7edfc97014464a1676b73b7e35"},{"id":"e2","path":"assets/mobile.png","sha256":"23bb6faca7d94739f25659f30171dc27e436eec906051f68eba77ad6f88ef52c"}],"input_sha256":"5e312780a549778149dca4bde997ccf80616c76a4d8ec72e6b949f6dc21eb1a6","analysis_version":2,"recipe_version":1,"element_manifest":{"analysis_version":2,"resource_id":"3f21eb93-3c3d-4db9-9ef2-c0e2df405403","source_commit":"ec8709284cdb588616934ed308cb9003e951c9faacd0eb20992497b06ac1b6da","analyst":"Codex","model":null,"evidence":[{"id":"e1","path":"assets/desktop.png","sha256":"1dbfc1139e18a051155e90e65de07fc946ab1a7edfc97014464a1676b73b7e35"},{"id":"e2","path":"assets/mobile.png","sha256":"23bb6faca7d94739f25659f30171dc27e436eec906051f68eba77ad6f88ef52c"}],"overview":"青空から水辺まで細かな網点が広がり、発光するシアンと白がロゴ・縦書きコピー・メニューの目印に反復する。右の読み物は星付きの切り抜きやシール状の文字で絵の密度を上げ、左の入手案内は四角い暗色面にまとまる。Mobileの保存画では、その両群の背後まで人物のシルエットが伸びる。","elements":[{"id":"nav-strip","name":"濃紺の帯とシアンのナビゲーション印","scope":"web-ui","regions":[{"evidence_id":"e1","box":[65,0,507,58]},{"evidence_id":"e2","box":[11,0,278,65]}],"features":[{"aspect":"surface","statement":"Desktopの帯の内側には暗くなった雲や塔が見え、下端で明るい空へ切り替わる。Mobileも上端に濃紺の帯が横切る。"},{"aspect":"typography","statement":"Desktopでは白い小さな大文字を広い字間で並べ、HOMEの上辺にシアンの横棒が付く。Mobileでは左の三本線と中央のシアン・白のロゴが目立つ。"}],"nuance":"濃紺の帯は空と連続しつつ、空より暗い面に文字を集めることで操作の位置を定めているように見える。","application":"明るい風景を背景にしたサイトで、ヘッダーの下まで絵を伸ばし、その上に暗色面を置く。横並びの選択印と狭幅のメニュー印に同じ高彩度の色を割り当てる。","constraints":"背景の白い雲がヘッダーを横切る状態でも、最も細い文字と選択印を原寸で判別できるか確認する。"},{"id":"sky-screen","name":"空と支柱を横断する青い網点","scope":"background","regions":[{"evidence_id":"e1","box":[26,66,281,321]},{"evidence_id":"e2","box":[1,69,125,254]}],"features":[{"aspect":"texture","statement":"均等なピッチの細かな四角い点が空と雲を横断する。Desktopでは硬い白色の支柱の周囲に、Mobileでは白い縦線と散った明るい粒の周囲に広がる。"},{"aspect":"lighting","statement":"雲の明るい塊と空の青の間には連続する明暗差があり、その上で網点の規則正しい細部が見える。"}],"nuance":"同じ粒度のパターンが遠景と前景をまたぐため、風景をスクリーン越しに見ているような印象が生まれる。","application":"空・遠景・直線的な設備を組み合わせた背景に、低コントラストで等間隔の角点を一面に敷く。光の粒は疎らに散らし、角点と粒の密度に差を付ける。","constraints":"縮小や画面密度の違いで規則模様が縞に見えないかを確認し、本文や操作ラベルの背後では濃度を落とす。"},{"id":"wordmark","name":"軌道線を通したシアンと白のロゴ","scope":"illustration","regions":[{"evidence_id":"e1","box":[488,333,956,491]},{"evidence_id":"e2","box":[130,340,239,373]}],"features":[{"aspect":"shape","statement":"Desktopでは傾いた太い字形がシアンから白へ切り替わる。中央を白い斜めの弧と先の鋭いシアンの斜線が横切り、下に白い欧文が付く。"},{"aspect":"composition","statement":"Desktopでは空の中央に大きく離して置かれ、Mobileでは胴体上へ縮小され、右のノート絵柄と近接する。Mobileの帯内には別の大きさのロゴも見える。"}],"nuance":"文字の傾きと、それを横切る弧が、タイトルに方向を持たせているように見える。","application":"別テーマのワードマークに短い太字と細い軌道線を用いる場合は、字の傾きと線の斜め方向に差を付ける。貫通させる位置を字間付近に絞り、線を文字面より細くする。","constraints":"小さな表示や人物上では、細い軌道線と下段の欧文が埋もれやすい。周囲の絵柄と文字の外形を同じ縮尺で照合する。"},{"id":"portrait-halo","name":"耳先のシルエットと背後の光輪","scope":"illustration","regions":[{"evidence_id":"e2","box":[127,76,338,323]}],"features":[{"aspect":"depth","statement":"青緑に光る楕円の線が灰紫の髪の奥に回り、手前の耳と頭部の輪郭でその一部が途切れる。人物の左には斜めの明るい長物が見える。"},{"aspect":"lighting","statement":"髪の上側に淡い明るい斑があり、暗い上着と明るい青空が隣り合う。網点は人物の暗部にも見える。"}],"nuance":"楕円の切れ目が頭部の前後を示し、粒の面を共有することで人物が街の背景に溶け込んで見える。","application":"プロフィール画面で人物を空に抜く場合は、細い楕円の一部を頭部で隠し、反対側を空に残す。明るい空と暗い服の境界を使い、頭部の輪郭が読める位置に飾りを置く。","constraints":"輪の明るい端や斜めの小物が目・耳先と接線を作るとシルエットが読みにくい。顔周辺の余白を小画面で確認する。"},{"id":"vertical-copy","name":"明朝調の縦書きコピーと薄い六角形","scope":"illustration","regions":[{"evidence_id":"e1","box":[1194,136,1440,510]},{"evidence_id":"e2","box":[320,56,373,153]}],"features":[{"aspect":"typography","statement":"Desktopでは右上から白い縦書きが二列に伸びる。太い縦画と細い横画のある大きな漢字に、小さい仮名が挟まる。Mobileにも右上端に小さな二列が見える。"},{"aspect":"decoration","statement":"Desktopでは縦書きの周囲に淡い六角形が浮き、右端の大きな形は画面端で切れる。文字の周囲には淡いシアンの明るさがにじむ。"}],"nuance":"列ごとの縦のリズムが塔の直線を拾い、薄い図形が空の奥行きを足しているように見える。","application":"縦書きの短いコピーを空に重ねるなら、二列の開始位置をずらし、文字の陰に淡いにじみを付ける。幾何形の装飾は文字から外し、一部を画面端で裁つ。","constraints":"白い雲の上では細い画線が消えやすく、同じ二列を狭い幅へ縮小すると文字が読める大きさを割りやすい。"},{"id":"store-stack","name":"シアンのチャージボタンと暗色の入手バッジ","scope":"web-ui","regions":[{"evidence_id":"e1","box":[27,448,379,698]},{"evidence_id":"e2","box":[4,591,108,675]}],"features":[{"aspect":"surface","statement":"チャージ案内はシアンから青へ移る角丸の面で、Desktopの右側に細かな白い点がある。Windows面は濃灰で、背後の橋や支柱がかすかに見える。"},{"aspect":"shape","statement":"Windowsは大きな横長角丸に窓の記号と白い二段文字を置き、下段では黒いストアバッジ二枚を並べる。Mobileでも三段の形は保たれ、左下で小さく表示される。"}],"nuance":"同じ群の中でシアンの面と暗い面に異なる役割が見え、右側の絵入りバナーより端正な固まりに見える。","application":"入手の操作群では、主要プラットフォームを大きな暗色の横長面に置き、下に公式バッジを同じ高さで並べる。別系統の操作には上段の色面と地の細かな点で差を付ける。","constraints":"Mobileの縮尺をそのまま採用する場合は文字の判読性と実際のタップ領域を別に確認する。背景が暗い場合は透けた面の輪郭も検証する。"},{"id":"notebook-sticker","name":"ノートと星を積んだ切り抜きバナー","scope":"web-ui","regions":[{"evidence_id":"e1","box":[775,551,1006,689]},{"evidence_id":"e2","box":[215,314,373,405]}],"features":[{"aspect":"shape","statement":"傾いた青いノート、黄の星、丸い小物、太い見出しが一つの不定形な輪郭を作る。見出しの外周に白と暗色の縁があり、赤い破線が字の下を通る。"},{"aspect":"depth","statement":"字が小物の前、小物がノートの前に重なる。Desktopでは街、Mobileでは人物の胴の前に同じ形が浮く。"}],"nuance":"部品同士の段差と周囲の抜けによって、街や人物の上に文具のシールを貼ったように見える。","application":"更新告知の小さなサムネイルに、傾いた道具・短い太字・一点の暖色の星を前後三層で重ねる。外周の白と暗色の縁を背景との境界に使う。","constraints":"文字まで傾ける場合は、星や小物で最初と最後の字を隠さず、暗背景と明背景の両方で外形を保つ。"},{"id":"record-cover","name":"水色とピンクの表題が画像枠をまたぐバナー","scope":"web-ui","regions":[{"evidence_id":"e1","box":[1009,509,1202,694]},{"evidence_id":"e2","box":[215,404,358,539]}],"features":[{"aspect":"typography","statement":"丸みのある水色とピンクの太い字が白く縁取られ、下の長方形のイラスト枠上辺にはみ出す。"},{"aspect":"decoration","statement":"表題の背後に紫の曲線面と白い点列があり、白地の人物の周囲には赤と緑の十字が散る。底辺は水色の帯に白い短文を置く。"}],"nuance":"柔らかな表題が外側へ跳ね出す一方、底辺の帯で視線が落ち着き、雑誌の小さな表紙のように見える。","application":"連載バナーでは白い絵の面を細枠で囲み、表題だけを上辺から出す。表題に二色と白フチを、読む入口に水平な単色帯を割り当てる。","constraints":"張り出した文字は隣のバナーと取り合いになる。狭幅でも表題と下帯の間に顔が見える高さを残す。"},{"id":"comic-cutout","name":"漫画のコマ窓と黒縁の泡文字","scope":"web-ui","regions":[{"evidence_id":"e1","box":[1204,507,1440,695]},{"evidence_id":"e2","box":[213,539,385,675]}],"features":[{"aspect":"surface","statement":"シアンの膨らんだ字に細かな明暗と暗い縁があり、黄色い小さな星が字の中に見える。右上に人物の頭が枠から出る。"},{"aspect":"imagery","statement":"題字の下は白地の漫画コマで、小さな人物と吹き出しが見える。底辺の水色帯は濃く縁取った白文字で締める。"}],"nuance":"青い字の遊びと白黒で細かなコマの密度が切り替わり、画像の種類が小さい表示でも分かる構成に見える。","application":"漫画やコミュニティ投稿の入口に、実際のコマを明るい四角い窓で見せる。その上に暗い縁の短い色文字、端に頭や吹き出しの一部を重ね、下辺に一行の入口ラベルを置く。","constraints":"コマとラベルの両方を読ませようとすると縮小時に競合する。サムネイルの段階ではコマの区切りとラベルの字形が残る密度に抑える。"}],"responsive":"Desktopでは街と大きなロゴを中心に、三つの読み物が右下で横に並ぶ。Mobileでは人物の背後に街が残り、同じ読み物が右に縦積みで、左下の入手群と比べて大きい。空・網点・シアンの反復は両方に見える。人物の有無や構図の差が幅・取得時点・素材の違いのどれに由来するかは確定できない。","keywords":["青い網点","軌道線のロゴ","縦書きコピー","切り抜きバナー","シアンの縁取り"],"limitations":["保存PNGはDesktop 1440×900、Mobile 390×844の各1枚。中間幅、Mobile右上コピーの見えない上部、クリック領域と遷移先は未確認。"]},"derived":[{"kind":"crop","path":"assets/analysis-r02-01-nav-strip-e1.png","evidence_id":"e1","element_id":"nav-strip","source_path":"assets/desktop.png","source_sha256":"1dbfc1139e18a051155e90e65de07fc946ab1a7edfc97014464a1676b73b7e35","box":[65,0,507,58],"sha256":"325182e188d545c3badbe257521e519621a24d5a9ce5e6d91972a2fbc9909a17"},{"kind":"crop","path":"assets/analysis-r02-02-sky-screen-e1.png","evidence_id":"e1","element_id":"sky-screen","source_path":"assets/desktop.png","source_sha256":"1dbfc1139e18a051155e90e65de07fc946ab1a7edfc97014464a1676b73b7e35","box":[26,66,281,321],"sha256":"821e026e3afca3939576549e976b1081294f01582fb0868b4c33a088c66225ed"},{"kind":"crop","path":"assets/analysis-r02-03-wordmark-e1.png","evidence_id":"e1","element_id":"wordmark","source_path":"assets/desktop.png","source_sha256":"1dbfc1139e18a051155e90e65de07fc946ab1a7edfc97014464a1676b73b7e35","box":[488,333,956,491],"sha256":"0828f8646e7efc38bfde31032278e06126357b095608f665ab4b2f098395ccf7"},{"kind":"crop","path":"assets/analysis-r02-05-vertical-copy-e1.png","evidence_id":"e1","element_id":"vertical-copy","source_path":"assets/desktop.png","source_sha256":"1dbfc1139e18a051155e90e65de07fc946ab1a7edfc97014464a1676b73b7e35","box":[1194,136,1440,510],"sha256":"c142e3a38428e751b823fb0e7e884db4a28d80565321890985ca653aab1a3a10"},{"kind":"crop","path":"assets/analysis-r02-06-store-stack-e1.png","evidence_id":"e1","element_id":"store-stack","source_path":"assets/desktop.png","source_sha256":"1dbfc1139e18a051155e90e65de07fc946ab1a7edfc97014464a1676b73b7e35","box":[27,448,379,698],"sha256":"024cb1174e653fd7ad32cde74ea97b035639e337ed2d19cd8d2a25affa2bde81"},{"kind":"crop","path":"assets/analysis-r02-07-notebook-sticker-e1.png","evidence_id":"e1","element_id":"notebook-sticker","source_path":"assets/desktop.png","source_sha256":"1dbfc1139e18a051155e90e65de07fc946ab1a7edfc97014464a1676b73b7e35","box":[775,551,1006,689],"sha256":"8e1687d0ff148715ff1e1e9559e778e2baa7fdd949f9b4f62aed3b74ffd6cc22"},{"kind":"crop","path":"assets/analysis-r02-08-record-cover-e1.png","evidence_id":"e1","element_id":"record-cover","source_path":"assets/desktop.png","source_sha256":"1dbfc1139e18a051155e90e65de07fc946ab1a7edfc97014464a1676b73b7e35","box":[1009,509,1202,694],"sha256":"1dd88d4a8d4a839b5670c3bd53fadccd291ae9268efcc22d1ca6d453ae285d8f"},{"kind":"crop","path":"assets/analysis-r02-09-comic-cutout-e1.png","evidence_id":"e1","element_id":"comic-cutout","source_path":"assets/desktop.png","source_sha256":"1dbfc1139e18a051155e90e65de07fc946ab1a7edfc97014464a1676b73b7e35","box":[1204,507,1440,695],"sha256":"79aace019e437e36ace227af0de5c7c257ee7be9da6227860a0632950df531c3"},{"kind":"map","path":"assets/analysis-r02-e1-map.png","evidence_id":"e1","source_path":"assets/desktop.png","source_sha256":"1dbfc1139e18a051155e90e65de07fc946ab1a7edfc97014464a1676b73b7e35","sha256":"42763514d6a793e86945682678942d708dc5bd64dee9db72f8d34bf3fb3f3736"},{"kind":"crop","path":"assets/analysis-r02-01-nav-strip-e2.png","evidence_id":"e2","element_id":"nav-strip","source_path":"assets/mobile.png","source_sha256":"23bb6faca7d94739f25659f30171dc27e436eec906051f68eba77ad6f88ef52c","box":[11,0,278,65],"sha256":"9af85dcead8508c03a7d4492e955694b5f8a1aef9b70981f3d57d6257d006094"},{"kind":"crop","path":"assets/analysis-r02-02-sky-screen-e2.png","evidence_id":"e2","element_id":"sky-screen","source_path":"assets/mobile.png","source_sha256":"23bb6faca7d94739f25659f30171dc27e436eec906051f68eba77ad6f88ef52c","box":[1,69,125,254],"sha256":"29bfdd77a147d578fb92dd2aeb26b229e33cc0e77d70175aed0b4858e33c5919"},{"kind":"crop","path":"assets/analysis-r02-03-wordmark-e2.png","evidence_id":"e2","element_id":"wordmark","source_path":"assets/mobile.png","source_sha256":"23bb6faca7d94739f25659f30171dc27e436eec906051f68eba77ad6f88ef52c","box":[130,340,239,373],"sha256":"6fa4ce06c6d7b7fa03b0802cd24370b1eccf395c721d63457da6d7aad3f7e1e7"},{"kind":"crop","path":"assets/analysis-r02-04-portrait-halo-e2.png","evidence_id":"e2","element_id":"portrait-halo","source_path":"assets/mobile.png","source_sha256":"23bb6faca7d94739f25659f30171dc27e436eec906051f68eba77ad6f88ef52c","box":[127,76,338,323],"sha256":"48aa0d49ab6cb7464704d702cc66123c3cfd38587be7dce43d6e324a64544ff2"},{"kind":"crop","path":"assets/analysis-r02-05-vertical-copy-e2.png","evidence_id":"e2","element_id":"vertical-copy","source_path":"assets/mobile.png","source_sha256":"23bb6faca7d94739f25659f30171dc27e436eec906051f68eba77ad6f88ef52c","box":[320,56,373,153],"sha256":"598c3f733f07579b6dcdf77205792e38087649f385b8b7e8f518d0dc97c8552f"},{"kind":"crop","path":"assets/analysis-r02-06-store-stack-e2.png","evidence_id":"e2","element_id":"store-stack","source_path":"assets/mobile.png","source_sha256":"23bb6faca7d94739f25659f30171dc27e436eec906051f68eba77ad6f88ef52c","box":[4,591,108,675],"sha256":"e3e4ee443c2c44670cc14a45f2928bc0b9610106aafd70cd1eedd69f53c36cc3"},{"kind":"crop","path":"assets/analysis-r02-07-notebook-sticker-e2.png","evidence_id":"e2","element_id":"notebook-sticker","source_path":"assets/mobile.png","source_sha256":"23bb6faca7d94739f25659f30171dc27e436eec906051f68eba77ad6f88ef52c","box":[215,314,373,405],"sha256":"50ab75c1d85c085c16cf058caf0298ebb382de9fa41b80fdf770b5a09b85220a"},{"kind":"crop","path":"assets/analysis-r02-08-record-cover-e2.png","evidence_id":"e2","element_id":"record-cover","source_path":"assets/mobile.png","source_sha256":"23bb6faca7d94739f25659f30171dc27e436eec906051f68eba77ad6f88ef52c","box":[215,404,358,539],"sha256":"cd282ef71fb2be3a57d6ddfe404a8c75566e3a260181bfd77875244d5eca98ba"},{"kind":"crop","path":"assets/analysis-r02-09-comic-cutout-e2.png","evidence_id":"e2","element_id":"comic-cutout","source_path":"assets/mobile.png","source_sha256":"23bb6faca7d94739f25659f30171dc27e436eec906051f68eba77ad6f88ef52c","box":[213,539,385,675],"sha256":"c209ef71eb883fe9da566fe8f258e4949efa67bafa61935fcea7f4976f12f40b"},{"kind":"map","path":"assets/analysis-r02-e2-map.png","evidence_id":"e2","source_path":"assets/mobile.png","source_sha256":"23bb6faca7d94739f25659f30171dc27e436eec906051f68eba77ad6f88ef52c","sha256":"ea1ab4d08176a86508f698e92dd0749331e90671a864a8ebb18d543e75125d50"}]}]` |

</details>
