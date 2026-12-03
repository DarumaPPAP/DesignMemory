# ゼンレスゾーンゼロ — 映像資料：デザイン分析

[登録資料](zenless-zone-zero_video.md)

ジャンルと分析対象から参照できます。素材は既存assets/を使用します。

## ジャンル別分析

| ジャンル | 分析対象 |
|---|---|
| [Layout](zenless-zone-zero_video_layout.md) | 4件 · 1 Run |
| [UI](zenless-zone-zero_video_ui.md) | 2件 · 1 Run |
| [Visual Design](zenless-zone-zero_video_visual-design.md) | 2件 · 1 Run |

## Run一覧

| Run | 分析ジャンル | 観測素材 |
|---|---|---|
| [1](#run-1) | [Layout](zenless-zone-zero_video_layout.md#run-1) / [UI](zenless-zone-zero_video_ui.md#run-1) / [Visual Design](zenless-zone-zero_video_visual-design.md#run-1) | [mobile-full.png](assets/mobile-full.png) / [mobile.png](assets/mobile.png) |

## 分析マップ・観測範囲

<a name="run-1"></a>

<details>
<summary>Run 1 — 根拠・制約</summary>

[e1 — Element Map](assets/analysis-r01-e1-map.png) / [e2 — Element Map](assets/analysis-r01-e2-map.png)

#### 検索語

斜め章番号, カテゴリタブ, 2列映像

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
| resource_id | `"0cdf5e26-2e2a-4e66-8413-76ab56264b99"` |
| title | `"ゼンレスゾーンゼロ — 映像資料：デザイン分析"` |
| runs | `[{"run_id":"dc168e11-f48d-4978-9c00-5e20bbd48cac","analyzed_at":"2026-12-03T10:22:42.883329+00:00","analyst":"ChatGPT","model":"GPT-6.2","source_commit":"c5da2fff69d3c23f8ed3df8d686145c18497afb1f19a567b8e8008e28f311847","input_sha256":"cf7bbfc0f4d075a3c56664a9391ff597eb6a4dd9b46ba472714f2dc4ef97ddde","derived":[{"kind":"crop","path":"assets/analysis-r01-01-chapter-label-e1.png","evidence_id":"e1","element_id":"chapter-label","source_path":"assets/mobile-full.png","source_sha256":"9a2ef9e30ea807fb06706f3c84da3cf92d652f3696941c9ebd67f108d85e1bb2","box":[0,58,390,250],"sha256":"3c1e199e9c9827ebf72c083b6adfa23e8f998da3ba907896f0aabccb33234895"},{"kind":"map","path":"assets/analysis-r01-e1-map.png","evidence_id":"e1","source_path":"assets/mobile-full.png","source_sha256":"9a2ef9e30ea807fb06706f3c84da3cf92d652f3696941c9ebd67f108d85e1bb2","sha256":"033bf345873e1b65583a3a12f8b6718dfb47dedecf30c063e7491191e6ca5a5d"},{"kind":"crop","path":"assets/analysis-r01-02-list-card-e2.png","evidence_id":"e2","element_id":"list-card","source_path":"assets/mobile.png","source_sha256":"347186c2df453887c75a4de7533e534beb9572a6ce8560bde842175f3b8fca58","box":[17,285,190,468],"sha256":"14725ad918e2b3dd5df12b08cb145de376b7f8f972b3838bfc5b5c5d82fba24a"},{"kind":"crop","path":"assets/analysis-r01-03-category-tabs-e2.png","evidence_id":"e2","element_id":"category-tabs","source_path":"assets/mobile.png","source_sha256":"347186c2df453887c75a4de7533e534beb9572a6ce8560bde842175f3b8fca58","box":[12,232,390,273],"sha256":"3b61fced7b19d7e7f426dfbc4eb19ee13202949fc8ec8d131d2d0a3351f21656"},{"kind":"map","path":"assets/analysis-r01-e2-map.png","evidence_id":"e2","source_path":"assets/mobile.png","source_sha256":"347186c2df453887c75a4de7533e534beb9572a6ce8560bde842175f3b8fca58","sha256":"4586f3ca9d85e025a162fc9a98685d540cda2ea93160864258e109ad068e19fb"},{"kind":"layout-map","path":"assets/analysis-r01-e1-layout-map.png","evidence_id":"e1","source_path":"assets/mobile-full.png","source_sha256":"9a2ef9e30ea807fb06706f3c84da3cf92d652f3696941c9ebd67f108d85e1bb2","regions":[{"id":"heading","name":"映像の章見出し・分類","kind":"heading","box":[0,58,390,285]},{"id":"feed","name":"2列の映像一覧","kind":"content","box":[12,285,378,1040]},{"id":"end","name":"ページ番号とトップに戻る","kind":"navigation","box":[0,1040,390,1220]},{"id":"footer","name":"SNS・権利表記フッター","kind":"navigation","box":[0,1220,390,1946]},{"id":"header","name":"ロゴ・ダウンロードの黒いヘッダー","kind":"navigation","box":[0,0,390,58]}],"sha256":"04619aa7564260bd833ff67462cbbe321ecf5dc34263f5fa18eff9f00b15674d"},{"kind":"wireframe","path":"assets/analysis-r01-e1-wireframe.png","evidence_id":"e1","source_path":"assets/mobile-full.png","source_sha256":"9a2ef9e30ea807fb06706f3c84da3cf92d652f3696941c9ebd67f108d85e1bb2","regions":[{"id":"heading","name":"映像の章見出し・分類","kind":"heading","box":[0,58,390,285]},{"id":"feed","name":"2列の映像一覧","kind":"content","box":[12,285,378,1040]},{"id":"end","name":"ページ番号とトップに戻る","kind":"navigation","box":[0,1040,390,1220]},{"id":"footer","name":"SNS・権利表記フッター","kind":"navigation","box":[0,1220,390,1946]},{"id":"header","name":"ロゴ・ダウンロードの黒いヘッダー","kind":"navigation","box":[0,0,390,58]}],"sha256":"2a50964b48ac43cea8f2098043186cec224afd8543890c3526a9879c1c2d0af5"},{"kind":"layout-map","path":"assets/analysis-r01-e2-layout-map.png","evidence_id":"e2","source_path":"assets/mobile.png","source_sha256":"347186c2df453887c75a4de7533e534beb9572a6ce8560bde842175f3b8fca58","regions":[{"id":"heading","name":"斜めの章見出し","kind":"heading","box":[0,58,390,240]},{"id":"filter","name":"分類タブ","kind":"navigation","box":[15,235,390,270]},{"id":"feed","name":"先頭の2列映像カード","kind":"content","box":[12,270,378,844]},{"id":"header","name":"ロゴ・ダウンロードの黒いヘッダー","kind":"navigation","box":[0,0,390,58]}],"sha256":"d5f53bfd86e5a0e46b44c4bb013d5015101d12d6bf4cae513170c5a614f21007"},{"kind":"wireframe","path":"assets/analysis-r01-e2-wireframe.png","evidence_id":"e2","source_path":"assets/mobile.png","source_sha256":"347186c2df453887c75a4de7533e534beb9572a6ce8560bde842175f3b8fca58","regions":[{"id":"heading","name":"斜めの章見出し","kind":"heading","box":[0,58,390,240]},{"id":"filter","name":"分類タブ","kind":"navigation","box":[15,235,390,270]},{"id":"feed","name":"先頭の2列映像カード","kind":"content","box":[12,270,378,844]},{"id":"header","name":"ロゴ・ダウンロードの黒いヘッダー","kind":"navigation","box":[0,0,390,58]}],"sha256":"a0a923b8853d1b6f350bee0d91cfb5fd5748c7c84869d08139b33b61b6f13d50"}],"coverage":"static-image","evidence":[{"id":"e1","path":"assets/mobile-full.png","sha256":"9a2ef9e30ea807fb06706f3c84da3cf92d652f3696941c9ebd67f108d85e1bb2"},{"id":"e2","path":"assets/mobile.png","sha256":"347186c2df453887c75a4de7533e534beb9572a6ce8560bde842175f3b8fca58"}],"analysis_version":3,"recipe_version":3,"element_manifest":{"analysis_version":3,"resource_id":"0cdf5e26-2e2a-4e66-8413-76ab56264b99","source_commit":"c5da2fff69d3c23f8ed3df8d686145c18497afb1f19a567b8e8008e28f311847","analyst":"ChatGPT","model":"GPT-6.2","evidence":[{"id":"e1","path":"assets/mobile-full.png","sha256":"9a2ef9e30ea807fb06706f3c84da3cf92d652f3696941c9ebd67f108d85e1bb2"},{"id":"e2","path":"assets/mobile.png","sha256":"347186c2df453887c75a4de7533e534beb9572a6ce8560bde842175f3b8fca58"}],"overview":"黒いヘッダー、斜めの章番号03、明灰の一覧面を保ちながら、2列の映像サムネイルに構成する。末尾は言語切替と黒地の権利表記へ連続する。","layout":{"views":[{"evidence_id":"e1","regions":[{"id":"heading","name":"映像の章見出し・分類","kind":"heading","box":[0,58,390,285]},{"id":"feed","name":"2列の映像一覧","kind":"content","box":[12,285,378,1040]},{"id":"end","name":"ページ番号とトップに戻る","kind":"navigation","box":[0,1040,390,1220]},{"id":"footer","name":"SNS・権利表記フッター","kind":"navigation","box":[0,1220,390,1946]},{"id":"header","name":"ロゴ・ダウンロードの黒いヘッダー","kind":"navigation","box":[0,0,390,58]}],"observations":[{"aspect":"structure","statement":"章見出しの下に2列のサムネイルを4段反復し、末尾の操作からSNS・言語・フッターに続く。","regions":["heading","feed","end","footer","header"]},{"aspect":"rhythm","statement":"同幅の2列・行間の余白を反復し、ページ番号帯で一覧の終了を明示する。","regions":["heading","feed","end","footer","header"]}],"interpretation":"幅が限られた画面で情報の閲覧単位を一定にし、章ラベルと一覧を分けていると考えられる。","application":"映像一覧では画像の比率と列幅を固定して、複数サムネイルを比較できるようにする。","constraints":"Full Pageの小さな文字はDetailを根拠にする。下層の追加一覧・操作結果は未確認。","limitations":["矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。"]},{"evidence_id":"e2","regions":[{"id":"heading","name":"斜めの章見出し","kind":"heading","box":[0,58,390,240]},{"id":"filter","name":"分類タブ","kind":"navigation","box":[15,235,390,270]},{"id":"feed","name":"先頭の2列映像カード","kind":"content","box":[12,270,378,844]},{"id":"header","name":"ロゴ・ダウンロードの黒いヘッダー","kind":"navigation","box":[0,0,390,58]}],"observations":[{"aspect":"structure","statement":"上部に章見出し・分類タブ、下にサムネイルと見出しの2列が表示される。","regions":["heading","filter","feed","header"]},{"aspect":"grid","statement":"画像は左右同じ幅、2列間に細い余白、タイトルと日付を画像の下に揃える。","regions":["heading","filter","feed","header"]}],"interpretation":"縦の閲覧リズムが画像の違いを整理する。","application":"見出しと画像の整列軸を統一し、列数をコンテンツの文字量に応じて選ぶ。","constraints":"タブやカードの操作・追加読み込みは未観測。","limitations":["矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。"]}],"groups":[{"id":"group-1","name":"mobile-full：主要領域の関係","members":[{"evidence_id":"e1","region_id":"heading"},{"evidence_id":"e1","region_id":"feed"},{"evidence_id":"e1","region_id":"end"}],"element_ids":["chapter-label"],"observation":"同幅の2列・行間の余白を反復し、ページ番号帯で一覧の終了を明示する。","interpretation":"幅が限られた画面で情報の閲覧単位を一定にし、章ラベルと一覧を分けていると考えられる。","application":"映像一覧では画像の比率と列幅を固定して、複数サムネイルを比較できるようにする。","constraints":"Full Pageの小さな文字はDetailを根拠にする。下層の追加一覧・操作結果は未確認。"},{"id":"group-2","name":"mobile：主要領域の関係","members":[{"evidence_id":"e2","region_id":"heading"},{"evidence_id":"e2","region_id":"filter"},{"evidence_id":"e2","region_id":"feed"}],"element_ids":["list-card","category-tabs"],"observation":"画像は左右同じ幅、2列間に細い余白、タイトルと日付を画像の下に揃える。","interpretation":"縦の閲覧リズムが画像の違いを整理する。","application":"見出しと画像の整列軸を統一し、列数をコンテンツの文字量に応じて選ぶ。","constraints":"タブやカードの操作・追加読み込みは未観測。"}]},"elements":[{"id":"chapter-label","name":"黒斜面と蛍光の章ラベル03","scope":"layout","genre":"visual-design","features":[{"aspect":"shape","statement":"左の黒い斜め領域と蛍光黄緑の番号面、右の淡い大文字が対角方向に組み合わさる。"},{"aspect":"color","statement":"淡灰地の大文字と、強い黄緑の章番号で階層差を作る。"}],"nuance":"小画面でもコンテンツの種別が強いシルエットで残る。","application":"章見出しを左右の斜面と短い番号で構成し、本文の文字量と切り離す。","constraints":"文字を斜面の切断位置に置かない。小画面で読めるサイズを確認する。","regions":[{"evidence_id":"e1","box":[0,58,390,250]}]},{"id":"list-card","name":"2列の映像カード","scope":"web-ui","genre":"ui","features":[{"aspect":"shape","statement":"角を部分的に丸めた横長画像と、その直下の黒いタイトル・小さな補足文字。"},{"aspect":"composition","statement":"画像の下に短く折り返されたタイトルと日付、隣のカードと揃う幅。"}],"nuance":"画像の印象を損ねずに情報の単位を明確にする。","application":"共通の画像比率、文字の左揃え、行間を採用して視覚的な反復を作る。","constraints":"長い文字の省略・読み上げやタッチ領域は別途確認する。","regions":[{"evidence_id":"e2","box":[17,285,190,468]}]},{"id":"category-tabs","name":"斜辺を使ったカテゴリタブ","scope":"web-ui","genre":"ui","features":[{"aspect":"shape","statement":"黄緑の斜辺付き選択面と灰色の同形面が横並び。"},{"aspect":"color","statement":"選択中の黄緑と他の灰色で強弱を付ける。"}],"nuance":"狭い横幅でも同じ方向の斜面がサイトの統一感を保つ。","application":"タブの形とラベル位置を統一し、選択面の配色だけを切り替える。","constraints":"はみ出しやタブの操作は実測していない。","regions":[{"evidence_id":"e2","box":[12,232,390,273]}]}],"keywords":["斜め章番号","カテゴリタブ","2列映像"],"limitations":["静止画のみ。操作・時系列・音声・内部実装・作者意図は未観測。","Full PageをMacro、選択したDetailをMeso/Microの根拠とする。その他の登録Detailは通常画面の確認のみ。色値・フォント名は未計測。"]}}]` |
| document_format | `"genre-v2"` |
| genre_overrides | `{}` |

</details>
