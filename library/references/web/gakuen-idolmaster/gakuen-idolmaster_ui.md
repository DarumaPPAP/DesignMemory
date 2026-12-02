# 学園アイドルマスター — UI

[タイトル一覧](gakuen-idolmaster_index.md)

確認範囲は学園アイドルマスター公式サイト5ページの通常状態と、本文で明示した過去の初回告知。技法ごとの適用範囲は根拠に示す。静止PNGの観測に限る。

## 段差と星を持つ共通カードフレーム

![段差と星を持つ共通カードフレーム](system/assets/analysis-r07-03-four-frames-e1.png)

**観測した特徴**

Systemのカード外枠は上辺の一部がせり上がり、中央に四方向の星が付く。絵の境界は外罫の内側にあり、Mobileでも段差と星が反復する。

通常画面のDetailでは異なる絵の上に、同じ細金線・段差・小さな菱形と白い内側余白が反復する。Mobileの2段目まで確認した。

**抽出した技法（解釈）**

カードの形状と中央の目印を共通化し、中に入る画像の構成を独立させる。表面の線・余白の処理はTexture & Material側で扱う。

**応用方法**

キャラクターカード、機能紹介、アイテムサムネイルの共通外形として使う。画像のみを変え、外形と目印の位置は保つ。

**適用上の注意**

狭幅では段差や星が判別できるサイズを確保する。Homeの告知枠と同じ形状だとは断定しない。

**根拠**

- [Systemの分析](system/gakuen-idolmaster_system_analysis_index.md) / [根拠画像](system/assets/analysis-r03-03-card-frame-e1.png)
- [Systemの分析](system/gakuen-idolmaster_system_analysis_index.md) / [根拠画像](system/assets/analysis-r03-03-card-frame-e2.png)
- [systemの分析](system/gakuen-idolmaster_system_analysis_index.md) / [根拠画像](system/assets/analysis-r04-03-four-frames-e1.png)
- [systemの分析](system/gakuen-idolmaster_system_analysis_index.md) / [根拠画像](system/assets/analysis-r04-03-four-frames-e3.png)
- [Systemの分析](system/gakuen-idolmaster_system_analysis_index.md) / [根拠画像](system/assets/analysis-r07-03-four-frames-e1.png)

## 対角だけを丸める短文帯

![対角だけを丸める短文帯](system/assets/analysis-r03-02-orange-benefit-strip-e1.png)

**観測した特徴**

Systemの橙の横長帯は左上・右下だけが丸く、反対の角は直角。中央に白い短文が置かれる。

**抽出した技法（解釈）**

四隅を一様に丸めず、対角の形状差を使って横長の情報帯に方向性を持たせる。

**応用方法**

機能説明、章の要旨、短いコピーに用い、外形を共通にして文章を差し替える。

**適用上の注意**

長い翻訳で文字が角に接しないこと、明るい背景でも白文字が判別できることを確認する。クリック可能なUIかは未観測。

**根拠**

- [Systemの分析](system/gakuen-idolmaster_system_analysis_index.md) / [根拠画像](system/assets/analysis-r03-02-orange-benefit-strip-e1.png)
- [systemの分析](system/gakuen-idolmaster_system_analysis_index.md) / [根拠画像](system/assets/analysis-r04-02-lead-ribbon-e3.png)
- [road-to-a-plusの分析](road-to-a-plus/gakuen-idolmaster_road-to-a-plus_analysis_index.md) / [根拠画像](road-to-a-plus/assets/analysis-r01-06-accordion-e2.png)

## 告知内の行動と枠外の閉じる操作

![告知内の行動と枠外の閉じる操作](home/assets/analysis-r03-05-diamond-cta-e1.png)

**観測した特徴**

旧Homeの初回告知の右半面に暗緑のカプセル形の案内がある。Mobileでは枠外のCLOSEと細線の×が横に並び、囲う塗り面はない。

**抽出した技法（解釈）**

告知内容に属する行動は文言の近くにまとめ、閉じる操作は告知の外周と区別する。形と所属の差を設ける。

**応用方法**

イベント告知やキャンペーンパネルの案内先と閉じる操作を別部品とする。閉じるラベルと記号は一組にし、押下領域は見た目と別に確保する。

**適用上の注意**

操作結果は未確認。実際の操作領域やアクセシビリティは実装後に検証する。

**根拠**

- [Homeの分析](home/gakuen-idolmaster_home_analysis_index.md) / [根拠画像](home/assets/analysis-r03-05-diamond-cta-e1.png)
- [Homeの分析](home/gakuen-idolmaster_home_analysis_index.md) / [根拠画像](home/assets/analysis-r03-06-close-cross-e2.png)

## 画像上でも境界を読める円形補助操作

![画像上でも境界を読める円形補助操作](system/assets/analysis-r03-10-triangle-roundel-e1.png)

**観測した特徴**

Systemの右下の橙色の円には白い内周線と上向き三角がある。Desktopではカード列外、Mobileではカードの絵と枠に重なる。

**抽出した技法（解釈）**

複数背景にまたがる補助操作は単純なシルエットと一つの記号で識別させる。背景とは曲率と境界線で区別する。

**応用方法**

画面端に置く補助操作を円形にし、内側に明色の境界と単純な記号を置く。主要コンテンツを避ける配置を用意する。

**適用上の注意**

三角の移動先、固定配置、操作挙動は未観測。顔や短文を隠さない位置を選ぶ。

**根拠**

- [Systemの分析](system/gakuen-idolmaster_system_analysis_index.md) / [根拠画像](system/assets/analysis-r03-10-triangle-roundel-e1.png)
- [Systemの分析](system/gakuen-idolmaster_system_analysis_index.md) / [根拠画像](system/assets/analysis-r03-10-triangle-roundel-e2.png)

## 章カードの形を保ち面で現在地を示す

![章カードの形を保ち面で現在地を示す](system/assets/analysis-r08-04-section-nav-e3.png)

**観測した特徴**

Homeでは橙の章カードを並べる。Idol・Media・Road to A+では、該当する和文ラベルを残して現在地だけが暗い写真面になる。Desktopの2列はMobileで1列となる。

再取得ではSystemも現在地カードを暗い写真面にする。Homeには該当する暗いカードがなく、5枚が橙。内ページで状態表示を加えても外枠は揃う。

**抽出した技法（解釈）**

外形と和文の位置を共通にして、写真の明暗を状態差に使うと、一覧内の位置を保ちながら現在地を示せる。

**応用方法**

サイト内ハブではカード色だけでなく、馴染みのある短い名前、同じ外枠、明暗差を合わせて現在地を表す。

**適用上の注意**

選択状態のコントラストは写真によって変わる。現在地の意味を色でしか伝えない設計は避ける。

**根拠**

- [homeの分析](home/gakuen-idolmaster_home_analysis_index.md) / [根拠画像](home/assets/analysis-r06-02-section-nav-e2.png)
- [idolの分析](idol/gakuen-idolmaster_idol_analysis_index.md) / [根拠画像](idol/assets/analysis-r02-03-section-nav-e3.png)
- [mediaの分析](media/gakuen-idolmaster_media_analysis_index.md) / [根拠画像](media/assets/analysis-r03-03-section-nav-e2.png)
- [road-to-a-plusの分析](road-to-a-plus/gakuen-idolmaster_road-to-a-plus_analysis_index.md) / [根拠画像](road-to-a-plus/assets/analysis-r01-07-section-nav-e3.png)
- [Systemの分析](system/gakuen-idolmaster_system_analysis_index.md) / [根拠画像](system/assets/analysis-r08-04-section-nav-e3.png)
- [Idolの分析](idol/gakuen-idolmaster_idol_analysis_index.md) / [根拠画像](idol/assets/analysis-r05-03-section-nav-e3.png)
- [Homeの分析](home/gakuen-idolmaster_home_analysis_index.md) / [根拠画像](home/assets/analysis-r09-02-section-nav-e2.png)

## 映像カードの中央操作と脚注を分ける

![映像カードの中央操作と脚注を分ける](media/assets/analysis-r05-04-play-glyph-e1.png)

**観測した特徴**

Mediaの章動画・360度動画・PVは画像中央に淡い円と橙の三角を置き、絵の外に小さな灰色の脚注が並ぶ。

アニメの場面絵と360度の施設画像にも同じ中央の淡い円と橙三角が置かれ、画像に重なる文字・背景のコントラストは素材ごとに異なる。

**抽出した技法（解釈）**

絵、操作、説明を別の面に固定すると、内容も列数も異なる動画を共通の単位で読める。

**応用方法**

サムネイルの明暗から切り離した円形操作を中央に置き、画像の下で回次や種類を左揃えにする。

**適用上の注意**

MediaのMovie初期状態が根拠。動画の再生と画像上の文字との衝突は別途確認する。

**根拠**

- [mediaの分析](media/gakuen-idolmaster_media_analysis_index.md) / [根拠画像](media/assets/analysis-r01-03-media-grid-e1.png)
- [mediaの分析](media/gakuen-idolmaster_media_analysis_index.md) / [根拠画像](media/assets/analysis-r02-03-play-glyph-e2.png)
- [Mediaの分析](media/gakuen-idolmaster_media_analysis_index.md) / [根拠画像](media/assets/analysis-r05-04-play-glyph-e1.png)
- [Mediaの分析](media/gakuen-idolmaster_media_analysis_index.md) / [根拠画像](media/assets/analysis-r06-03-play-glyph-e4.png)

## 開閉と別ページ移動に異なる端の目印を置く

![開閉と別ページ移動に異なる端の目印を置く](road-to-a-plus/assets/analysis-r03-06-accordion-e2.png)

**観測した特徴**

Road to A+の閉じたガイド行は短文を左、＋を右に揃える。下の章カードは同じ橙に日本語の札と大きな英字を重ね、右に細い矢印を使う。

**抽出した技法（解釈）**

同系色の操作が続いても、端の記号と一行に載せる情報量を対応させると相互に見分けやすい。

**応用方法**

開閉は一行の形と＋の位置を軸にする。別ページへの移動は補足ラベルと矢印を組にし、両者の境界に明確な間隔を入れる。

**適用上の注意**

閉じた状態の視覚表現。実際の開閉後、キーボード操作、支援技術への意味付けは未確認。

**根拠**

- [Road to A+の分析](road-to-a-plus/gakuen-idolmaster_road-to-a-plus_analysis_index.md) / [根拠画像](road-to-a-plus/assets/analysis-r03-06-accordion-e2.png)
- [Road to A+の分析](road-to-a-plus/gakuen-idolmaster_road-to-a-plus_analysis_index.md) / [根拠画像](road-to-a-plus/assets/analysis-r03-07-section-nav-e3.png)

## 暗色の面に弱い菱格子と淡い細線

![暗色の面に弱い菱格子と淡い細線](home/assets/analysis-r03-05-diamond-cta-e1.png)

**観測した特徴**

旧Homeの初回告知内に限って見えるカプセルは深緑地より暗い面、交差する細い斜線、二本の淡色輪郭、端の小装飾を持つ。白い文字は格子より強く見える。

**抽出した技法（解釈）**

暗い均一面に低コントラストのパターンを重ね、細い明色境界と文字の明度差で装飾と情報を分離する。

**応用方法**

深色テーマのボタンや装飾パネルでは格子を文字より弱くし、中央の可読域を確保する。細線と端飾りで面に細工感を付ける。

**適用上の注意**

縮小すると格子と二重線は見分けにくい。文字の可読性を優先し、必要なら格子を省く。素材や描画技法は未確認。

**根拠**

- [Homeの分析](home/gakuen-idolmaster_home_analysis_index.md) / [根拠画像](home/assets/analysis-r03-05-diamond-cta-e1.png)
- [Homeの分析](home/gakuen-idolmaster_home_analysis_index.md) / [根拠画像](home/assets/analysis-r03-05-diamond-cta-e2.png)

## 名簿帳票の輪郭・細罫・綴じ穴

![名簿帳票の輪郭・細罫・綴じ穴](idol/assets/analysis-r04-04-profile-sheet-e4.png)

**観測した特徴**

Idolの白いプロフィールに細い横罫、左縁の穴を模した淡い円、末尾に折り角のような形が見える。

再取得でもDesktopの右列とMobileの肖像後の列に綴じ穴風の丸と細罫が残る。図の縮小表示から判定せず、帳票を切り抜いた根拠で確認した。

**抽出した技法（解釈）**

紙を思わせる要素を面の周囲に集め、属性の読み筋を平坦に保つ。

**応用方法**

世界観に即した人物資料は余白と見出しで読ませ、素材感は穴や折り角の少数の形で示す。

**適用上の注意**

実際の紙質やその再現方式は未確認。小さな字と細罫を同程度の濃さにしない。

**根拠**

- [idolの分析](idol/gakuen-idolmaster_idol_analysis_index.md) / [根拠画像](idol/assets/analysis-r01-04-profile-sheet-e4.png)
- [idolの分析](idol/gakuen-idolmaster_idol_analysis_index.md) / [根拠画像](idol/assets/analysis-r01-04-profile-sheet-e2.png)
- [Idolの分析](idol/gakuen-idolmaster_idol_analysis_index.md) / [根拠画像](idol/assets/analysis-r04-04-profile-sheet-e4.png)
- [Idolの分析](idol/gakuen-idolmaster_idol_analysis_index.md) / [根拠画像](idol/assets/analysis-r04-04-profile-sheet-e2.png)
---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"design-knowledge"` |
| source_id | `"ae416716-c8a8-4227-989e-82b9692487ec"` |
| genre | `"ui"` |
| title | `"学園アイドルマスター — UI"` |
| items | `[{"id":"framed-pictorial-card","name":"段差と星を持つ共通カードフレーム","scope":"page","evidence":[{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-03-card-frame-e1.png","sha256":"6b9efb13a1df241543ab65588b671069aaa771c786d302ad9bff45504cee45e4"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-03-card-frame-e2.png","sha256":"33d80dffa707360cb7b9c95ee54cb7146d08fc40fc3c9363da408cb9b6ba3cd0"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"81d248f3-8372-40a7-aa06-f13e08987747","path":"assets/analysis-r04-03-four-frames-e1.png","sha256":"34f26ce04be435cc32e8338d7d626daa454f4b596e4482a9ab4f5c98d0175a48"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"81d248f3-8372-40a7-aa06-f13e08987747","path":"assets/analysis-r04-03-four-frames-e3.png","sha256":"744aa7314bcbe9f1c7b8174d04a7f3c31f4da7a626d37151ff58ef7eac9fe618"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"a55ebd3e-bb4c-482b-9604-07e3f2a58355","path":"assets/analysis-r07-03-four-frames-e1.png","sha256":"34f26ce04be435cc32e8338d7d626daa454f4b596e4482a9ab4f5c98d0175a48"}]},{"id":"diagonal-corner-banner","name":"対角だけを丸める短文帯","scope":"cross-page","evidence":[{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-02-orange-benefit-strip-e1.png","sha256":"180a12be5eae595e3b4e6e963f184dfef1c216b97d8ccb7762808c03f841519c"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"81d248f3-8372-40a7-aa06-f13e08987747","path":"assets/analysis-r04-02-lead-ribbon-e3.png","sha256":"98fe2e768a52a6cab06d54321b077d9b7487925209ba044c6a0505900a9304ee"},{"page":"road-to-a-plus","resource_id":"98231942-4023-4c9e-a8fa-e3c56cb10c2d","run_id":"e26ac6d0-c2c4-4734-8b23-16d440bce294","path":"assets/analysis-r01-06-accordion-e2.png","sha256":"a44d79838e1ac421ef5549e197de906a33d71e15e9c73b2245d2522b405a40f1"}]},{"id":"in-frame-action-outside-dismiss","name":"告知内の行動と枠外の閉じる操作","scope":"page","evidence":[{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"3092bf67-fb1c-44f4-8a19-fc928cb8b476","path":"assets/analysis-r03-05-diamond-cta-e1.png","sha256":"255bcecf350554035701f696afdf63104076bdf7bc72456de524f3a23093f4a4"},{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"3092bf67-fb1c-44f4-8a19-fc928cb8b476","path":"assets/analysis-r03-06-close-cross-e2.png","sha256":"e476d904146202b8556faae565929bde60e0631a9bf2214e6b26b4b351d78d5f"}]},{"id":"roundel-over-image","name":"画像上でも境界を読める円形補助操作","scope":"page","evidence":[{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-10-triangle-roundel-e1.png","sha256":"df989e47686cc2a8f4fdaadb59d00a63fe1687b687cc7c492e98af42b199a1af"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-10-triangle-roundel-e2.png","sha256":"6278397c3717d319cef359046fdee74e42c777c22ff78984f3df17ba471e44ba"}]},{"id":"section-card-current-state","name":"章カードの形を保ち面で現在地を示す","scope":"cross-page","evidence":[{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"887747fb-03ed-46cb-b705-04f1820f3de0","path":"assets/analysis-r06-02-section-nav-e2.png","sha256":"73319d0ce9b3a6d1d3fa8fe651e5b74358799362e71a3d384cb0151cf1c76a4a"},{"page":"idol","resource_id":"556064eb-9a1a-42ff-988b-bf63cf3445ac","run_id":"581f2e79-3b69-4129-8236-6b8dd488332b","path":"assets/analysis-r02-03-section-nav-e3.png","sha256":"5929b6b3782a3bf2a8c4804dcf0ab9c661c9009efe9ae79790e5b29acf0a9777"},{"page":"media","resource_id":"d3c8fadd-01e7-4e97-b153-a61ddb83f469","run_id":"a81e65e9-dfae-4e6d-8535-1fe46f49aa1a","path":"assets/analysis-r03-03-section-nav-e2.png","sha256":"bac05c492d6422e0a4d8ca6dc7eacdf32f60d29bce4b95970e86742e461f1777"},{"page":"road-to-a-plus","resource_id":"98231942-4023-4c9e-a8fa-e3c56cb10c2d","run_id":"e26ac6d0-c2c4-4734-8b23-16d440bce294","path":"assets/analysis-r01-07-section-nav-e3.png","sha256":"1d3cc7e2b4e86f1a99f0e23c489cee12eb74d58566cb6e9d28dd107cacc2ac5a"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"385e98af-2d81-4247-b1bd-eae732d42075","path":"assets/analysis-r08-04-section-nav-e3.png","sha256":"cfc67ab05eccaa04089c77003630462f586f1c9d2969351a542696d81747e867"},{"page":"idol","resource_id":"556064eb-9a1a-42ff-988b-bf63cf3445ac","run_id":"8fe694aa-ac47-4891-887c-eb41ee644a84","path":"assets/analysis-r05-03-section-nav-e3.png","sha256":"5929b6b3782a3bf2a8c4804dcf0ab9c661c9009efe9ae79790e5b29acf0a9777"},{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"84f23a6e-403c-4b11-ade0-6b8623d1f647","path":"assets/analysis-r09-02-section-nav-e2.png","sha256":"73319d0ce9b3a6d1d3fa8fe651e5b74358799362e71a3d384cb0151cf1c76a4a"}]},{"id":"media-posters-with-center-play","name":"映像カードの中央操作と脚注を分ける","scope":"page","evidence":[{"page":"media","resource_id":"d3c8fadd-01e7-4e97-b153-a61ddb83f469","run_id":"3d126546-daa6-4acf-8e74-781263e55d50","path":"assets/analysis-r01-03-media-grid-e1.png","sha256":"c558ee4463f779736ff33d80ee33b2455d38cbfe6071b1ef7c0b941bb4165a5f"},{"page":"media","resource_id":"d3c8fadd-01e7-4e97-b153-a61ddb83f469","run_id":"cf953778-c151-4ff1-b3e1-e24ea6887eef","path":"assets/analysis-r02-03-play-glyph-e2.png","sha256":"f11df672419987c3eeda42566390e4ba61de2af526f11a767cb2ec540dbb35ad"},{"page":"media","resource_id":"d3c8fadd-01e7-4e97-b153-a61ddb83f469","run_id":"d4dcf120-eae1-45a6-be28-5dfff2151cfa","path":"assets/analysis-r05-04-play-glyph-e1.png","sha256":"349465dc67070c3762e01c09b7defb70a142adc5d82801ad47bfea8f50b968ad"},{"page":"media","resource_id":"d3c8fadd-01e7-4e97-b153-a61ddb83f469","run_id":"93fc3b9f-2f3e-4fd8-ab64-9fb997574af4","path":"assets/analysis-r06-03-play-glyph-e4.png","sha256":"5a409071b5608940245c4efec401d613d296a8957fd0129df365f8447d5ff011"}]},{"id":"accordion-versus-chapter-card-affordance","name":"開閉と別ページ移動に異なる端の目印を置く","scope":"page","evidence":[{"page":"road-to-a-plus","resource_id":"98231942-4023-4c9e-a8fa-e3c56cb10c2d","run_id":"9c5e06c5-e33d-4662-93b2-7dca96391894","path":"assets/analysis-r03-06-accordion-e2.png","sha256":"a44d79838e1ac421ef5549e197de906a33d71e15e9c73b2245d2522b405a40f1"},{"page":"road-to-a-plus","resource_id":"98231942-4023-4c9e-a8fa-e3c56cb10c2d","run_id":"9c5e06c5-e33d-4662-93b2-7dca96391894","path":"assets/analysis-r03-07-section-nav-e3.png","sha256":"1d3cc7e2b4e86f1a99f0e23c489cee12eb74d58566cb6e9d28dd107cacc2ac5a"}]},{"id":"dark-lattice-on-capsule","name":"暗色の面に弱い菱格子と淡い細線","scope":"page","evidence":[{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"3092bf67-fb1c-44f4-8a19-fc928cb8b476","path":"assets/analysis-r03-05-diamond-cta-e1.png","sha256":"255bcecf350554035701f696afdf63104076bdf7bc72456de524f3a23093f4a4"},{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"3092bf67-fb1c-44f4-8a19-fc928cb8b476","path":"assets/analysis-r03-05-diamond-cta-e2.png","sha256":"7ccad2f724f1f66329bff9a30d4eabafd70b9c7957344fabe1a23d426ddc937c"}]},{"id":"ruled-paper-profile-with-perforations","name":"名簿帳票の輪郭・細罫・綴じ穴","scope":"page","evidence":[{"page":"idol","resource_id":"556064eb-9a1a-42ff-988b-bf63cf3445ac","run_id":"225713a0-2106-443e-82ac-6f928e7c6495","path":"assets/analysis-r01-04-profile-sheet-e4.png","sha256":"4d82b2bed15c6e8460a769007db093ae401e3b547f8232ac6cae0e0447fe1f58"},{"page":"idol","resource_id":"556064eb-9a1a-42ff-988b-bf63cf3445ac","run_id":"225713a0-2106-443e-82ac-6f928e7c6495","path":"assets/analysis-r01-04-profile-sheet-e2.png","sha256":"9f7fd5790234d195de9eed9095a8097e462f89ec06d7f7fc432291e5b611ac5a"},{"page":"idol","resource_id":"556064eb-9a1a-42ff-988b-bf63cf3445ac","run_id":"67417822-3791-4212-8622-53156aa56793","path":"assets/analysis-r04-04-profile-sheet-e4.png","sha256":"4d82b2bed15c6e8460a769007db093ae401e3b547f8232ac6cae0e0447fe1f58"},{"page":"idol","resource_id":"556064eb-9a1a-42ff-988b-bf63cf3445ac","run_id":"67417822-3791-4212-8622-53156aa56793","path":"assets/analysis-r04-04-profile-sheet-e2.png","sha256":"9f7fd5790234d195de9eed9095a8097e462f89ec06d7f7fc432291e5b611ac5a"}]}]` |

</details>
