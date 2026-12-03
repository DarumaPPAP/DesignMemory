# ゼンレスゾーンゼロ — 設定ファイル：デザイン分析

[登録資料](zenless-zone-zero_world.md)

ジャンルと分析対象から参照できます。素材は既存assets/を使用します。

## ジャンル別分析

| ジャンル | 分析対象 |
|---|---|
| [Layout](zenless-zone-zero_world_layout.md) | 4件 · 1 Run |
| [UI](zenless-zone-zero_world_ui.md) | 1件 · 1 Run |
| [Visual Design](zenless-zone-zero_world_visual-design.md) | 3件 · 1 Run |

## Run一覧

| Run | 分析ジャンル | 観測素材 |
|---|---|---|
| [1](#run-1) | [Layout](zenless-zone-zero_world_layout.md#run-1) / [UI](zenless-zone-zero_world_ui.md#run-1) / [Visual Design](zenless-zone-zero_world_visual-design.md#run-1) | [desktop-full.png](assets/desktop-full.png) / [desktop.png](assets/desktop.png) |

## 分析マップ・観測範囲

<a name="run-1"></a>

<details>
<summary>Run 1 — 根拠・制約</summary>

[e1 — Element Map](assets/analysis-r01-e1-map.png) / [e2 — Element Map](assets/analysis-r01-e2-map.png)

#### 検索語

縦長カード, 斜め画像帯, ぼかし背景, BANGBOO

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
| resource_id | `"08888a6d-50c7-4e77-9e83-e3a786dadafe"` |
| title | `"ゼンレスゾーンゼロ — 設定ファイル：デザイン分析"` |
| runs | `[{"run_id":"baf34539-85eb-4431-857b-c7b80f782b1e","analyzed_at":"2026-12-03T10:23:03.153779+00:00","analyst":"ChatGPT","model":"GPT-6.2","source_commit":"c5da2fff69d3c23f8ed3df8d686145c18497afb1f19a567b8e8008e28f311847","input_sha256":"09340c193b41b5bb16863c8643eb85cebd9fe73762b5d2861310b7aa0864662d","derived":[{"kind":"crop","path":"assets/analysis-r01-01-chapter-05-e1.png","evidence_id":"e1","element_id":"chapter-05","source_path":"assets/desktop-full.png","source_sha256":"65a137f0f91911458769a5d2d9e68a7a0da9375ad85f36434754405b16b8f3c5","box":[0,80,505,690],"sha256":"cc2686183e170c8f8cfd26c1b1dc84f53fe0cf841b4476d27e89c5a2c0552b07"},{"kind":"map","path":"assets/analysis-r01-e1-map.png","evidence_id":"e1","source_path":"assets/desktop-full.png","source_sha256":"65a137f0f91911458769a5d2d9e68a7a0da9375ad85f36434754405b16b8f3c5","sha256":"e0f8475f8d0084c1cb93087ff1742b96720bcd09ed3990d13c23a5e562afabd4"},{"kind":"crop","path":"assets/analysis-r01-02-bangboo-card-e2.png","evidence_id":"e2","element_id":"bangboo-card","source_path":"assets/desktop.png","source_sha256":"7555e6f8b3f6f974a656a3f51c0479b01306d7919fdbef9c6d86e34917efb620","box":[565,145,875,700],"sha256":"6dc195e31de9947687edd0a61c8130128d98a61e830c4cdef06bf176db386805"},{"kind":"crop","path":"assets/analysis-r01-03-blurred-background-e2.png","evidence_id":"e2","element_id":"blurred-background","source_path":"assets/desktop.png","source_sha256":"7555e6f8b3f6f974a656a3f51c0479b01306d7919fdbef9c6d86e34917efb620","box":[880,450,1380,870],"sha256":"d6f55b3fbdf2423f08c3ddefea49e02b429ef90ab7740383659f1b5c9b8c3490"},{"kind":"map","path":"assets/analysis-r01-e2-map.png","evidence_id":"e2","source_path":"assets/desktop.png","source_sha256":"7555e6f8b3f6f974a656a3f51c0479b01306d7919fdbef9c6d86e34917efb620","sha256":"6fba06ff13effcb908eea82fc7744cf90ad886a51e1f8da3722e5c3563fbb1bf"},{"kind":"layout-map","path":"assets/analysis-r01-e1-layout-map.png","evidence_id":"e1","source_path":"assets/desktop-full.png","source_sha256":"65a137f0f91911458769a5d2d9e68a7a0da9375ad85f36434754405b16b8f3c5","regions":[{"id":"back","name":"ぼかされた街の背景","kind":"background","box":[0,55,1440,900]},{"id":"heading","name":"設定ファイル05","kind":"heading","box":[0,55,510,740]},{"id":"side","name":"左右の暗いカード断片","kind":"content","box":[315,215,1125,720]},{"id":"focus","name":"中央BANGBOOカード","kind":"content","box":[570,145,875,700]},{"id":"footer","name":"SNS・権利表記フッター","kind":"navigation","box":[0,900,1440,1324]},{"id":"header","name":"黒い横長ヘッダー","kind":"navigation","box":[0,0,1440,55]}],"sha256":"7072f7d9d543132b0b32f20f14ce4837d58cfa129e5b8310f734e6d2b2364c69"},{"kind":"wireframe","path":"assets/analysis-r01-e1-wireframe.png","evidence_id":"e1","source_path":"assets/desktop-full.png","source_sha256":"65a137f0f91911458769a5d2d9e68a7a0da9375ad85f36434754405b16b8f3c5","regions":[{"id":"back","name":"ぼかされた街の背景","kind":"background","box":[0,55,1440,900]},{"id":"heading","name":"設定ファイル05","kind":"heading","box":[0,55,510,740]},{"id":"side","name":"左右の暗いカード断片","kind":"content","box":[315,215,1125,720]},{"id":"focus","name":"中央BANGBOOカード","kind":"content","box":[570,145,875,700]},{"id":"footer","name":"SNS・権利表記フッター","kind":"navigation","box":[0,900,1440,1324]},{"id":"header","name":"黒い横長ヘッダー","kind":"navigation","box":[0,0,1440,55]}],"sha256":"ecd43a11156486b1cabbdd9766c54413124c9bc0f979b53ceec6b68b848558fd"},{"kind":"layout-map","path":"assets/analysis-r01-e2-layout-map.png","evidence_id":"e2","source_path":"assets/desktop.png","source_sha256":"7555e6f8b3f6f974a656a3f51c0479b01306d7919fdbef9c6d86e34917efb620","regions":[{"id":"back","name":"街の背景","kind":"background","box":[0,58,1440,900]},{"id":"side","name":"左右のカード","kind":"content","box":[310,220,1130,730]},{"id":"focus","name":"中央カード","kind":"content","box":[565,145,875,700]},{"id":"heading","name":"章見出し","kind":"heading","box":[0,90,490,620]},{"id":"header","name":"黒い横長ヘッダー","kind":"navigation","box":[0,0,1440,55]}],"sha256":"92cde895dfaaea72cc9b8d4c5429b7bf9c4cac703a76011b7e3c3b93d1108200"},{"kind":"wireframe","path":"assets/analysis-r01-e2-wireframe.png","evidence_id":"e2","source_path":"assets/desktop.png","source_sha256":"7555e6f8b3f6f974a656a3f51c0479b01306d7919fdbef9c6d86e34917efb620","regions":[{"id":"back","name":"街の背景","kind":"background","box":[0,58,1440,900]},{"id":"side","name":"左右のカード","kind":"content","box":[310,220,1130,730]},{"id":"focus","name":"中央カード","kind":"content","box":[565,145,875,700]},{"id":"heading","name":"章見出し","kind":"heading","box":[0,90,490,620]},{"id":"header","name":"黒い横長ヘッダー","kind":"navigation","box":[0,0,1440,55]}],"sha256":"58ce3edffce2ddad4430594203cc26791a3e0612d85290f2a469b8d0a3c6bc48"}],"coverage":"static-image","evidence":[{"id":"e1","path":"assets/desktop-full.png","sha256":"65a137f0f91911458769a5d2d9e68a7a0da9375ad85f36434754405b16b8f3c5"},{"id":"e2","path":"assets/desktop.png","sha256":"7555e6f8b3f6f974a656a3f51c0479b01306d7919fdbef9c6d86e34917efb620"}],"analysis_version":3,"recipe_version":3,"element_manifest":{"analysis_version":3,"resource_id":"08888a6d-50c7-4e77-9e83-e3a786dadafe","source_commit":"c5da2fff69d3c23f8ed3df8d686145c18497afb1f19a567b8e8008e28f311847","analyst":"ChatGPT","model":"GPT-6.2","evidence":[{"id":"e1","path":"assets/desktop-full.png","sha256":"65a137f0f91911458769a5d2d9e68a7a0da9375ad85f36434754405b16b8f3c5"},{"id":"e2","path":"assets/desktop.png","sha256":"7555e6f8b3f6f974a656a3f51c0479b01306d7919fdbef9c6d86e34917efb620"}],"overview":"黒い斜面と蛍光の05、街をぼかした背景、斜めに切り抜いた画像を持つ黒いカード群。中央のBANGBOOカードは隣より大きく明るく、背景との差が明確。","layout":{"views":[{"evidence_id":"e1","regions":[{"id":"back","name":"ぼかされた街の背景","kind":"background","box":[0,55,1440,900]},{"id":"heading","name":"設定ファイル05","kind":"heading","box":[0,55,510,740]},{"id":"side","name":"左右の暗いカード断片","kind":"content","box":[315,215,1125,720]},{"id":"focus","name":"中央BANGBOOカード","kind":"content","box":[570,145,875,700]},{"id":"footer","name":"SNS・権利表記フッター","kind":"navigation","box":[0,900,1440,1324]},{"id":"header","name":"黒い横長ヘッダー","kind":"navigation","box":[0,0,1440,55]}],"observations":[{"aspect":"structure","statement":"背景の上に章見出しとカード群を置き、中央の大きいカードを主役にする。下は黒地のフッターに切り替わる。","regions":["back","heading","side","focus","footer","header"]},{"aspect":"layers","statement":"中央カードの高さ・明るさが左右カードより目立ち、背景にはぼかしと暗い斜面がある。","regions":["back","heading","side","focus","footer","header"]}],"interpretation":"背景は世界観を伝えつつ、文字を持つ黒いカードの読みやすさを優先する階層と考えられる。","application":"背景の細部を弱め、中央の黒い面・見出し・斜め画像帯に視線を集約する。","constraints":"カード遷移・ぼかしの実装方法・他カードの全内容は未確認。","limitations":["矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。"]},{"evidence_id":"e2","regions":[{"id":"back","name":"街の背景","kind":"background","box":[0,58,1440,900]},{"id":"side","name":"左右のカード","kind":"content","box":[310,220,1130,730]},{"id":"focus","name":"中央カード","kind":"content","box":[565,145,875,700]},{"id":"heading","name":"章見出し","kind":"heading","box":[0,90,490,620]},{"id":"header","name":"黒い横長ヘッダー","kind":"navigation","box":[0,0,1440,55]}],"observations":[{"aspect":"structure","statement":"中央の黒いBANGBOOカードに対して左右のカードが小さく暗い。","regions":["back","side","focus","heading","header"]},{"aspect":"hierarchy","statement":"中央だけ大きく、白いタイトルと斜めの画像帯が強い。隣は黒い面積が多く読ませ方が異なる。","regions":["back","side","focus","heading","header"]}],"interpretation":"サイズと明暗差で現在の注目対象を示すと解釈できる。","application":"カードの外形を統一しつつ、中央カードのみ大きさと明度を強める。","constraints":"選択状態やスライド操作・実際のZ順は静止画から断定しない。","limitations":["矩形は実画像を縮小表示して観測した概算の外接範囲。CSS寸法・未表示部分は断定しない。"]}],"groups":[{"id":"group-1","name":"desktop-full：主要領域の関係","members":[{"evidence_id":"e1","region_id":"back"},{"evidence_id":"e1","region_id":"heading"},{"evidence_id":"e1","region_id":"side"},{"evidence_id":"e1","region_id":"focus"}],"element_ids":["chapter-05"],"observation":"中央カードの高さ・明るさが左右カードより目立ち、背景にはぼかしと暗い斜面がある。","interpretation":"背景は世界観を伝えつつ、文字を持つ黒いカードの読みやすさを優先する階層と考えられる。","application":"背景の細部を弱め、中央の黒い面・見出し・斜め画像帯に視線を集約する。","constraints":"カード遷移・ぼかしの実装方法・他カードの全内容は未確認。"},{"id":"group-2","name":"desktop：主要領域の関係","members":[{"evidence_id":"e2","region_id":"back"},{"evidence_id":"e2","region_id":"side"},{"evidence_id":"e2","region_id":"focus"},{"evidence_id":"e2","region_id":"heading"}],"element_ids":["bangboo-card","blurred-background"],"observation":"中央だけ大きく、白いタイトルと斜めの画像帯が強い。隣は黒い面積が多く読ませ方が異なる。","interpretation":"サイズと明暗差で現在の注目対象を示すと解釈できる。","application":"カードの外形を統一しつつ、中央カードのみ大きさと明度を強める。","constraints":"選択状態やスライド操作・実際のZ順は静止画から断定しない。"}]},"elements":[{"id":"chapter-05","name":"暗い斜面と設定ファイル05","scope":"layout","genre":"visual-design","features":[{"aspect":"shape","statement":"黒い大きな斜面に蛍光色の番号面が重なる。"},{"aspect":"depth","statement":"背景はボケた街並みで、見出しの黒い面は前景にある。"}],"nuance":"街の案内標識と資料ファイルが混ざる印象。","application":"章ラベルの強い形を背景のトーンから分離して固定する。","constraints":"背景の情報量が大きい場合は文字の明暗差を確保する。","regions":[{"evidence_id":"e1","box":[0,80,505,690]}]},{"id":"bangboo-card","name":"斜め画像帯のBANGBOOカード","scope":"web-ui","genre":"ui","features":[{"aspect":"shape","statement":"縦長の丸角黒い矩形に、右下から左上方向へ切り込む斜めの画像帯。"},{"aspect":"typography","statement":"白い太い英字の見出しと黄緑の短い日本語ラベル。"},{"aspect":"surface","statement":"黒地の中に複数の細い斜め線で画像を分節する。"}],"nuance":"ファイルの表紙や街頭広告のような資料性がある。","application":"黒いカード面に斜めマスクした画像を重ね、タイトルとアクセント色は画像帯の外に配置する。","constraints":"背景画像の主役が帯の外に隠れないようトリミングを確認する。","regions":[{"evidence_id":"e2","box":[565,145,875,700]}]},{"id":"blurred-background","name":"街のぼかし背景","scope":"background","genre":"visual-design","features":[{"aspect":"depth","statement":"背景の街並みは輪郭がぼやけ、前景カードは輪郭と文字が明瞭。"},{"aspect":"color","statement":"背景は青灰・黄系の色が広く混ざり、黒いカードの色面と対照になる。"}],"nuance":"前景と背景の情報密度に差があり、中央に視線を誘導しやすいと考えられる。","application":"カードの背後のイラストだけ細部を弱め、前景の輪郭を保つ。","constraints":"実際のぼかし処理や動的な深度表現は未観測。","regions":[{"evidence_id":"e2","box":[880,450,1380,870]}]}],"keywords":["縦長カード","斜め画像帯","ぼかし背景","BANGBOO"],"limitations":["静止画のみ。操作・時系列・音声・内部実装・作者意図は未観測。","Full PageをMacro、選択したDetailをMeso/Microの根拠とする。その他の登録Detailは通常画面の確認のみ。色値・フォント名は未計測。"]}}]` |
| document_format | `"genre-v2"` |
| genre_overrides | `{}` |

</details>
