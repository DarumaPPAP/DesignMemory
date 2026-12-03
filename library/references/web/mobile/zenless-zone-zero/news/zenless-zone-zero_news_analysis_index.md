# ゼンレスゾーンゼロ — ニュース情報：デザイン分析

[登録資料](zenless-zone-zero_news.md)

ジャンルと分析対象から参照できます。素材は既存assets/を使用します。

## ジャンル別分析

| ジャンル | 分析対象 |
|---|---|
| [Layout](zenless-zone-zero_news_layout.md) | 4件 · 1 Run |
| [UI](zenless-zone-zero_news_ui.md) | 2件 · 1 Run |
| [Visual Design](zenless-zone-zero_news_visual-design.md) | 2件 · 1 Run |

## Run一覧

| Run | 分析ジャンル | 観測素材 |
|---|---|---|
| [1](#run-1) | [Layout](zenless-zone-zero_news_layout.md#run-1) / [UI](zenless-zone-zero_news_ui.md#run-1) / [Visual Design](zenless-zone-zero_news_visual-design.md#run-1) | [mobile-full.png](assets/mobile-full.png) / [mobile.png](assets/mobile.png) |

## 分析マップ・観測範囲

<a name="run-1"></a>

<details>
<summary>Run 1 — 根拠・制約</summary>

[e1 — Element Map](assets/analysis-r01-e1-map.png) / [e2 — Element Map](assets/analysis-r01-e2-map.png)

#### 検索語

斜め章番号, カテゴリタブ, 1列記事

#### 未観測・限界

- 静止画像のみ。時間変化・操作・内部実装は未観測。
- 静止画のみ。操作・時系列・音声・内部実装・作者意図は未観測。
- Full PageをMacro、選択したDetailをMeso/Microの根拠とする。その他の登録Detailは通常画面の確認のみ。色値・フォント名は未計測。

</details>

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"analysis"` |
| resource_id | `"7139c37f-bbdc-4035-b613-e1e70c40f460"` |
| title | `"ゼンレスゾーンゼロ — ニュース情報：デザイン分析"` |
| runs | `[{"run_id":"a54f54a8-9d7e-4ac5-8380-813bcc6b7f31","analyzed_at":"2026-12-03T10:22:41.601336+00:00","analyst":"ChatGPT","model":"GPT-6.2","source_commit":"c5da2fff69d3c23f8ed3df8d686145c18497afb1f19a567b8e8008e28f311847","input_sha256":"d6dc134d60e1d0c5c6f3a846686e0a3e5e5e12ce30746c964d7c2d2cf3dd2e18","derived":[{"kind":"crop","path":"assets/analysis-r01-01-chapter-label-e1.png","evidence_id":"e1","element_id":"chapter-label","source_path":"assets/mobile-full.png","source_sha256":"19ae097f742ba41294a2acb07e16e24b4484207e99d7eb565112b4eb761b9c16","box":[0,58,390,232],"sha256":"433d68b3d6311b85ea3728c531cf9a0d7f53474cc788bf29facde81efb1324de"},{"kind":"map","path":"assets/analysis-r01-e1-map.png","evidence_id":"e1","source_path":"assets/mobile-full.png","source_sha256":"19ae097f742ba41294a2acb07e16e24b4484207e99d7eb565112b4eb761b9c16","sha256":"0b19a26f77195e506263aa493c1d3c157807c6618f511f81e8c17d587629420c"},{"kind":"crop","path":"assets/analysis-r01-02-list-card-e2.png","evidence_id":"e2","element_id":"list-card","source_path":"assets/mobile.png","source_sha256":"35f2719f9adf8355c0d6bf74b5f7e1dadc4440eb963e697ab61bf320aae9eb1d","box":[16,270,375,585],"sha256":"f7dcdaa95524e99a09e5a76a468a3579aafd354f28f34de863e92e201a50e0b2"},{"kind":"crop","path":"assets/analysis-r01-03-category-tabs-e2.png","evidence_id":"e2","element_id":"category-tabs","source_path":"assets/mobile.png","source_sha256":"35f2719f9adf8355c0d6bf74b5f7e1dadc4440eb963e697ab61bf320aae9eb1d","box":[12,232,390,273],"sha256":"3136d8aae8490d3ae484cd277a479b013f5fff968ce418f8b405ac8372097cd8"},{"kind":"map","path":"assets/analysis-r01-e2-map.png","evidence_id":"e2","source_path":"assets/mobile.png","source_sha256":"35f2719f9adf8355c0d6bf74b5f7e1dadc4440eb963e697ab61bf320aae9eb1d","sha256":"5744e1282176fccd3a6f332952b2f6b815d72fd7e24412ffc014c30ddfd433ed"},{"kind":"layout-map","path":"assets/analysis-r01-e1-layout-map.png","evidence_id":"e1","source_path":"assets/mobile-full.png","source_sha256":"19ae097f742ba41294a2acb07e16e24b4484207e99d7eb565112b4eb761b9c16","regions":[{"id":"heading","name":"ニュースの章見出し・分類","kind":"heading","box":[0,58,390,285]},{"id":"feed","name":"縦一列のニュース一覧","kind":"content","box":[12,285,378,3910]},{"id":"end","name":"さらに表示","kind":"navigation","box":[0,3910,390,4010]},{"id":"footer","name":"SNS・権利表記フッター","kind":"navigation","box":[0,4010,390,4732]},{"id":"header","name":"ロゴ・ダウンロードの黒いヘッダー","kind":"navigation","box":[0,0,390,58]}],"sha256":"33b404a7c9bf835ef1be781fc7a8086b19255b65579468f29dd0b57769a81d0e"},{"kind":"wireframe","path":"assets/analysis-r01-e1-wireframe.png","evidence_id":"e1","source_path":"assets/mobile-full.png","source_sha256":"19ae097f742ba41294a2acb07e16e24b4484207e99d7eb565112b4eb761b9c16","regions":[{"id":"heading","name":"ニュースの章見出し・分類","kind":"heading","box":[0,58,390,285]},{"id":"feed","name":"縦一列のニュース一覧","kind":"content","box":[12,285,378,3910]},{"id":"end","name":"さらに表示","kind":"navigation","box":[0,3910,390,4010]},{"id":"footer","name":"SNS・権利表記フッター","kind":"navigation","box":[0,4010,390,4732]},{"id":"header","name":"ロゴ・ダウンロードの黒いヘッダー","kind":"navigation","box":[0,0,390,58]}],"sha256":"a3ede11bcf70c441381b3e0f1c83fe9167bdae303a17a69836ddaa37393cca23"},{"kind":"layout-map","path":"assets/analysis-r01-e2-layout-map.png","evidence_id":"e2","source_path":"assets/mobile.png","source_sha256":"35f2719f9adf8355c0d6bf74b5f7e1dadc4440eb963e697ab61bf320aae9eb1d","regions":[{"id":"heading","name":"斜めの章見出し","kind":"heading","box":[0,58,390,240]},{"id":"filter","name":"分類タブ","kind":"navigation","box":[15,235,390,270]},{"id":"feed","name":"先頭の縦長記事列","kind":"content","box":[12,270,378,844]},{"id":"header","name":"ロゴ・ダウンロードの黒いヘッダー","kind":"navigation","box":[0,0,390,58]}],"sha256":"faf7d7a6b99889262670f2964dad7c84284955d2ea5f974b2e2c08322bfb85b1"},{"kind":"wireframe","path":"assets/analysis-r01-e2-wireframe.png","evidence_id":"e2","source_path":"assets/mobile.png","source_sha256":"35f2719f9adf8355c0d6bf74b5f7e1dadc4440eb963e697ab61bf320aae9eb1d","regions":[{"id":"heading","name":"斜めの章見出し","kind":"heading","box":[0,58,390,240]},{"id":"filter","name":"分類タブ","kind":"navigation","box":[15,235,390,270]},{"id":"feed","name":"先頭の縦長記事列","kind":"content","box":[12,270,378,844]},{"id":"header","name":"ロゴ・ダウンロードの黒いヘッダー","kind":"navigation","box":[0,0,390,58]}],"sha256":"6c128b67ac9817802ac9f7ecfc6326d77f06f208aad390c3a1f15e4edd835e6d"}],"coverage":"static-image","evidence":[{"id":"e1","path":"assets/mobile-full.png","sha256":"19ae097f742ba41294a2acb07e16e24b4484207e99d7eb565112b4eb761b9c16"},{"id":"e2","path":"assets/mobile.png","sha256":"35f2719f9adf8355c0d6bf74b5f7e1dadc4440eb963e697ab61bf320aae9eb1d"}],"analysis_version":3,"recipe_version":4,"element_manifest":{"analysis_version":3,"resource_id":"7139c37f-bbdc-4035-b613-e1e70c40f460","source_commit":"c5da2fff69d3c23f8ed3df8d686145c18497afb1f19a567b8e8008e28f311847","analyst":"ChatGPT","model":"GPT-6.2","evidence":[{"id":"e1","path":"assets/mobile-full.png","sha256":"19ae097f742ba41294a2acb07e16e24b4484207e99d7eb565112b4eb761b9c16"},{"id":"e2","path":"assets/mobile.png","sha256":"35f2719f9adf8355c0d6bf74b5f7e1dadc4440eb963e697ab61bf320aae9eb1d"}],"overview":"黒いヘッダー、斜めの章番号04、明灰の一覧面を保ちながら、1列の大きな記事カードに構成する。末尾は言語切替と黒地の権利表記へ連続する。","layout":{"views":[{"evidence_id":"e1","regions":[{"id":"heading","name":"ニュースの章見出し・分類","kind":"heading","box":[0,58,390,285]},{"id":"feed","name":"縦一列のニュース一覧","kind":"content","box":[12,285,378,3910]},{"id":"end","name":"さらに表示","kind":"navigation","box":[0,3910,390,4010]},{"id":"footer","name":"SNS・権利表記フッター","kind":"navigation","box":[0,4010,390,4732]},{"id":"header","name":"ロゴ・ダウンロードの黒いヘッダー","kind":"navigation","box":[0,0,390,58]}],"observations":[{"aspect":"structure","statement":"章見出しの下に横幅に近い1列カードを長く反復し、末尾の操作からSNS・言語・フッターに続く。","regions":["heading","feed","end","footer","header"]},{"aspect":"rhythm","statement":"大きい横長画像と文章の小ブロックの繰返しが縦スクロールのリズムを作る。","regions":["heading","feed","end","footer","header"]}],"interpretation":"幅が限られた画面で情報の閲覧単位を一定にし、章ラベルと一覧を分けていると考えられる。","application":"ニュースなど文章を伴う項目は横幅を広く取り、画像→日付→見出し→補足の順で縦に並べる。","constraints":"Full Pageの小さな文字はDetailを根拠にする。下層の追加一覧・操作結果は未確認。","limitations":["矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。"]},{"evidence_id":"e2","regions":[{"id":"heading","name":"斜めの章見出し","kind":"heading","box":[0,58,390,240]},{"id":"filter","name":"分類タブ","kind":"navigation","box":[15,235,390,270]},{"id":"feed","name":"先頭の縦長記事列","kind":"content","box":[12,270,378,844]},{"id":"header","name":"ロゴ・ダウンロードの黒いヘッダー","kind":"navigation","box":[0,0,390,58]}],"observations":[{"aspect":"structure","statement":"上部に章見出し・分類タブ、下に画像と文章が縦に連なる記事が表示される。","regions":["heading","filter","feed","header"]},{"aspect":"grid","statement":"画像は左右に小さい余白を残してほぼ全幅、各カード間の垂直余白が区切りとなる。","regions":["heading","filter","feed","header"]}],"interpretation":"縦の閲覧リズムが画像の違いを整理する。","application":"見出しと画像の整列軸を統一し、列数をコンテンツの文字量に応じて選ぶ。","constraints":"タブやカードの操作・追加読み込みは未観測。","limitations":["矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。"]}],"groups":[{"id":"group-1","name":"mobile-full：主要領域の関係","members":[{"evidence_id":"e1","region_id":"heading"},{"evidence_id":"e1","region_id":"feed"},{"evidence_id":"e1","region_id":"end"}],"element_ids":["chapter-label"],"observation":"大きい横長画像と文章の小ブロックの繰返しが縦スクロールのリズムを作る。","interpretation":"幅が限られた画面で情報の閲覧単位を一定にし、章ラベルと一覧を分けていると考えられる。","application":"ニュースなど文章を伴う項目は横幅を広く取り、画像→日付→見出し→補足の順で縦に並べる。","constraints":"Full Pageの小さな文字はDetailを根拠にする。下層の追加一覧・操作結果は未確認。"},{"id":"group-2","name":"mobile：主要領域の関係","members":[{"evidence_id":"e2","region_id":"heading"},{"evidence_id":"e2","region_id":"filter"},{"evidence_id":"e2","region_id":"feed"}],"element_ids":["list-card","category-tabs"],"observation":"画像は左右に小さい余白を残してほぼ全幅、各カード間の垂直余白が区切りとなる。","interpretation":"縦の閲覧リズムが画像の違いを整理する。","application":"見出しと画像の整列軸を統一し、列数をコンテンツの文字量に応じて選ぶ。","constraints":"タブやカードの操作・追加読み込みは未観測。"}]},"elements":[{"id":"chapter-label","name":"黒斜面と蛍光の章ラベル04","scope":"layout","genre":"visual-design","features":[{"aspect":"shape","statement":"左の黒い斜め領域と蛍光黄緑の番号面、右の淡い大文字が対角方向に組み合わさる。"},{"aspect":"color","statement":"淡灰地の大文字と、強い黄緑の章番号で階層差を作る。"}],"nuance":"小画面でもコンテンツの種別が強いシルエットで残る。","application":"章見出しを左右の斜面と短い番号で構成し、本文の文字量と切り離す。","constraints":"文字を斜面の切断位置に置かない。小画面で読めるサイズを確認する。","regions":[{"evidence_id":"e1","box":[0,58,390,232]}]},{"id":"list-card","name":"1列の記事カード","scope":"web-ui","genre":"ui","features":[{"aspect":"shape","statement":"角を部分的に丸めた横長画像と、その直下の黒いタイトル・小さな補足文字。"},{"aspect":"composition","statement":"日付・分類と見出しが画像の左端に揃い、明灰地に独立した記事単位を作る。"}],"nuance":"画像の印象を損ねずに情報の単位を明確にする。","application":"共通の画像比率、文字の左揃え、行間を採用して視覚的な反復を作る。","constraints":"長い文字の省略・読み上げやタッチ領域は別途確認する。","regions":[{"evidence_id":"e2","box":[16,270,375,585]}]},{"id":"category-tabs","name":"斜辺を使ったカテゴリタブ","scope":"web-ui","genre":"ui","features":[{"aspect":"shape","statement":"黒い連続帯の中に白い斜め端の選択面がある。"},{"aspect":"color","statement":"黒白の反転で選択面を区別する。"}],"nuance":"狭い横幅でも同じ方向の斜面がサイトの統一感を保つ。","application":"タブの形とラベル位置を統一し、選択面の配色だけを切り替える。","constraints":"はみ出しやタブの操作は実測していない。","regions":[{"evidence_id":"e2","box":[12,232,390,273]}]}],"keywords":["斜め章番号","カテゴリタブ","1列記事"],"limitations":["静止画のみ。操作・時系列・音声・内部実装・作者意図は未観測。","Full PageをMacro、選択したDetailをMeso/Microの根拠とする。その他の登録Detailは通常画面の確認のみ。色値・フォント名は未計測。"]}}]` |
| document_format | `"genre-v2"` |
| genre_overrides | `{}` |

</details>
