# 学園アイドルマスター — Layout

[タイトル一覧](gakuen-idolmaster_index.md)

確認範囲は学園アイドルマスター公式サイト5ページの通常状態と、本文で明示した過去の初回告知。技法ごとの適用範囲は根拠に示す。

## 左の章導入と中央の説明帯・カード列

![左の章導入と中央の説明帯・カード列](system/assets/analysis-r03-e1-wireframe.png)

**観測した特徴**

SystemのDesktopでは左の章名、中央の短文帯、四列の紹介カードが続く。帯は幅約66%、カード列は約86%。カード上端と列間がそろい、帯の下に約61 pxの空きがある。

**抽出した技法（解釈）**

章名の整列軸とコンテンツ群の整列軸を分ける。説明帯とカード群は同じ中央軸で結び、余白で情報密度を切り替える。

**応用方法**

機能紹介やチュートリアルでは左に章名、中央に要旨、下に同じ外枠の機能カードを配置し、画像ごとの色や構図は変えられるようにする。

**適用上の注意**

旧MobileではCookie案内で遮蔽されていた。通常画面の再取得で、左の章名、中央2段の橙帯、2列のカード群まで確認した。切替幅とCSSは未観測。

**根拠**

- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-e1-wireframe.png)
- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-e1-layout-map.png)
- [systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r04-e1-wireframe.png)
- [systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r04-e3-wireframe.png)

## 列数を変更してもカードの基準を保つ

![列数を変更してもカードの基準を保つ](system/assets/analysis-r03-e1-wireframe.png)

**観測した特徴**

Systemの四種類の紹介画像はDesktop一行四列からMobile二行二列へ変わる。外接幅は画幅の約86%から約92%、列間は約30 pxから約16 pxに変化。Mobile上段の橙の短文帯は同じ高さに並ぶ。

**抽出した技法（解釈）**

カード群は列数を変更しても外枠・列軸・内側の見出し基準を保持すると、反復する情報単位を追いやすくなると考えられる。

**応用方法**

キャラクター一覧や機能タイルの狭幅版では列を減らし、行ごとに見出しの高さを揃える。カード上に重なる共通操作の位置も別途検討する。

**適用上の注意**

新しいSystemの通常画面で下段を確認した。Mediaの動画一覧も3列から1列へ変わり、枠と脚注の位置を保つ。切替幅や内部実装は未観測。

**根拠**

- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-e1-wireframe.png)
- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-e2-wireframe.png)
- [systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r04-e3-wireframe.png)
- [mediaの分析](media/gakuen-idolmaster_media_analysis.md) / [根拠画像](media/assets/analysis-r01-e1-wireframe.png)
- [mediaの分析](media/gakuen-idolmaster_media_analysis.md) / [根拠画像](media/assets/analysis-r01-e3-wireframe.png)

## 中央の告知と別目的の案内を分離する

![中央の告知と別目的の案内を分離する](home/assets/analysis-r03-e1-wireframe.png)

**観測した特徴**

Homeの保存状態は通常画面ではなく告知表示中。Desktopは人物左・文言右の横長告知が中央にあり、上端Cookie帯との間に102 pxの空き。MobileではCookie帯が保存高の約39%を占め、告知の上端が隠れる。

**抽出した技法（解釈）**

絵・文言・行動を一つの告知枠内にまとめ、システム通知や閉じる操作を別の領域に置く。目的の異なる操作を混同させないための構成として利用できる。

**応用方法**

ゲーム内イベント告知では人物と文言の左右関係、文言側の縦整列を維持する。狭幅で通知が重なる場合は、告知の境界と閉じる操作の所属が見える状態を設計する。

**適用上の注意**

初回告知を表示した旧状態に限る。通常Homeには別のヒーローと常設のショップ・配信導線がある。重なり順の実装と中間幅は未確認。

**根拠**

- [Homeの分析](home/gakuen-idolmaster_home_analysis.md) / [根拠画像](home/assets/analysis-r03-e1-wireframe.png)
- [Homeの分析](home/gakuen-idolmaster_home_analysis.md) / [根拠画像](home/assets/analysis-r03-e2-wireframe.png)

## ヒーローの側面から下へ移すコピー

![ヒーローの側面から下へ移すコピー](home/assets/analysis-r04-e1-wireframe.png)

**観測した特徴**

通常HomeのDesktopでは縦書きのコピーを映像左の白地に置く。Mobileでは映像の下で横組みに変え、見出しの位置に従う。

**抽出した技法（解釈）**

コピーに独立した余白を与えると、映像の外形を保ちながら読む方向と配置を組み替えられる。

**応用方法**

キービジュアルに合わせて広幅では側面、狭幅では直下に文章枠を設け、強調字と本文の読み順を両方の組版で確認する。

**適用上の注意**

Homeの通常画面のみ。左下の固定帯にかかる場所と、横組みでの折り返しに注意する。

**根拠**

- [homeの分析](home/gakuen-idolmaster_home_analysis.md) / [根拠画像](home/assets/analysis-r04-e1-wireframe.png)
- [homeの分析](home/gakuen-idolmaster_home_analysis.md) / [根拠画像](home/assets/analysis-r04-e4-wireframe.png)

## 人物と製品情報の並列から縦順への切替

![人物と製品情報の並列から縦順への切替](home/assets/analysis-r06-e3-wireframe.png)

**観測した特徴**

Home・Systemでは、Desktopの末尾で配信・仕様面と人物窓が横に並ぶ。Mobileでは人物、配信、仕様・関連先の順に分かれる。

**抽出した技法（解釈）**

見せ場の窓と高密度の仕様面を独立した領域にすると、横並びから縦並びへ移すときに読む順を選べる。

**応用方法**

作品サイトの末尾は人物紹介を狭幅で先に置き、仕様・ストアの余白や位置を作品情報用に固定する。

**適用上の注意**

人物の選択ルールは未観測。人物素材の違いに関係なく、縦名札と欄の位置から比較した。

**根拠**

- [homeの分析](home/gakuen-idolmaster_home_analysis.md) / [根拠画像](home/assets/analysis-r06-e3-wireframe.png)
- [homeの分析](home/gakuen-idolmaster_home_analysis.md) / [根拠画像](home/assets/analysis-r06-e7-wireframe.png)
- [systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r06-e5-wireframe.png)

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"design-knowledge"` |
| source_id | `"ae416716-c8a8-4227-989e-82b9692487ec"` |
| genre | `"layout"` |
| title | `"学園アイドルマスター — Layout"` |
| items | `[{"id":"asymmetric-intro-centered-grid","name":"左の章導入と中央の説明帯・カード列","scope":"page","evidence":[{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-e1-wireframe.png","sha256":"a738f8b83831116be449e7862f58a21ab0ea4cc187a6423c7203f364623c7674"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-e1-layout-map.png","sha256":"50fb15925b91028f6f2c9c573f98947edc2977eb477c684cdbe2e7f8218433d1"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"81d248f3-8372-40a7-aa06-f13e08987747","path":"assets/analysis-r04-e1-wireframe.png","sha256":"cfe8963d1c6e3cc5394f5b38c0e9d4eb34da90e4d3dafba93375b1fc5f3e1e89"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"81d248f3-8372-40a7-aa06-f13e08987747","path":"assets/analysis-r04-e3-wireframe.png","sha256":"bc7958913d0a8da8afa8d1268bf92d7b566153eea27369b7aeea8e8ab0db3260"}]},{"id":"reflow-grid-with-shared-frame","name":"列数を変更してもカードの基準を保つ","scope":"cross-page","evidence":[{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-e1-wireframe.png","sha256":"a738f8b83831116be449e7862f58a21ab0ea4cc187a6423c7203f364623c7674"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-e2-wireframe.png","sha256":"3ad048cbb3248215f6218c0cc685813460acbaf54b794c0eb34c8a7fc357ea4a"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"81d248f3-8372-40a7-aa06-f13e08987747","path":"assets/analysis-r04-e3-wireframe.png","sha256":"bc7958913d0a8da8afa8d1268bf92d7b566153eea27369b7aeea8e8ab0db3260"},{"page":"media","resource_id":"d3c8fadd-01e7-4e97-b153-a61ddb83f469","run_id":"3d126546-daa6-4acf-8e74-781263e55d50","path":"assets/analysis-r01-e1-wireframe.png","sha256":"dac858e042af2a471f9c0e5c3cfdcac660761df32ac363b2fde63dc2a6596262"},{"page":"media","resource_id":"d3c8fadd-01e7-4e97-b153-a61ddb83f469","run_id":"3d126546-daa6-4acf-8e74-781263e55d50","path":"assets/analysis-r01-e3-wireframe.png","sha256":"77c515c70e18c3138b3b9d46acb9f8769b8eb9727a7fdf5cfb42aa0457c7b576"}]},{"id":"central-promo-with-independent-notice","name":"中央の告知と別目的の案内を分離する","scope":"page","evidence":[{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"3092bf67-fb1c-44f4-8a19-fc928cb8b476","path":"assets/analysis-r03-e1-wireframe.png","sha256":"8a13f21df16c0239e78c02518da443b9eb034a6f6c99f1137fbb79dd131d9c09"},{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"3092bf67-fb1c-44f4-8a19-fc928cb8b476","path":"assets/analysis-r03-e2-wireframe.png","sha256":"c6d8086a7500bf21a370fbbf9fb003bf147a879c3801285987da052b5abffcf2"}]},{"id":"hero-caption-axis-change","name":"ヒーローの側面から下へ移すコピー","scope":"page","evidence":[{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"0eb0ec00-6ae7-4b23-9cf9-92184413c060","path":"assets/analysis-r04-e1-wireframe.png","sha256":"f838834b5f4d46e4d539034a9f3f62d409aff3f353ab98519b8aa8bdb699d544"},{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"0eb0ec00-6ae7-4b23-9cf9-92184413c060","path":"assets/analysis-r04-e4-wireframe.png","sha256":"649a68c8584e284e5908d1140fd8ab3e0514b6821b7fb0bc6e54196b9568e720"}]},{"id":"paired-product-and-portrait","name":"人物と製品情報の並列から縦順への切替","scope":"cross-page","evidence":[{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"887747fb-03ed-46cb-b705-04f1820f3de0","path":"assets/analysis-r06-e3-wireframe.png","sha256":"eb8508904565e0525610a1b7f718cc7562de3592f57d5b14c1a596aba474e976"},{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"887747fb-03ed-46cb-b705-04f1820f3de0","path":"assets/analysis-r06-e7-wireframe.png","sha256":"fab20f0498c8186b5fb1f7238a0f3f0d2cf4739ffc71a6d5780b89eac43254dd"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"21c31a02-8797-4d39-8e4b-090abcdd86d3","path":"assets/analysis-r06-e5-wireframe.png","sha256":"57170c168d661ffa3094aa6de3922536d27fe734e377fe114fcbb7121d85356d"}]}]` |

</details>
