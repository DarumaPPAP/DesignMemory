# 学園アイドルマスター — Texture &amp; Material

[タイトル一覧](gakuen-idolmaster_index.md)

確認範囲：Home（告知表示中）・System（保存されたDesktop/Mobile）。既存v3分析に基づくAIの知識整理。通常Homeや未分析ページの共通仕様は断定しない。

[関連：UI Design](gakuen-idolmaster_ui-design.md)

## 細い内外の境界線と明色の間隔

![細い内外の境界線と明色の間隔](home/assets/analysis-r03-01-double-frame-e1.png)

**観測した特徴**

Home告知の橙の内外罫の間に明色の帯があり、Systemのカードでも外罫と画像境界の間に白い間隔がある。Homeは直角の告知額、Systemは段差と星のある枠で形状は異なる。

**抽出した技法（解釈）**

太いベタ面の縁ではなく、細線・抜いた明色の間隔・絵の境界を組み合わせると、画像の色を残しながら軽やかな額縁感を出せる可能性がある。両ページで確認した共通の表面技法であって同一UIの断定ではない。

**応用方法**

色の強いイラストや写真の外周に細いアクセント罫を置き、内側の画像境界と分離する。テーマに合わせた外形はUI Designで決める。

**適用上の注意**

小サイズで線と間隔が潰れる場合は線を太くするより、余白を優先する。金属などの物理材質・実際の線幅は断定しない。

**根拠**

- [Homeの分析](home/gakuen-idolmaster_home_analysis.md) / [根拠画像](home/assets/analysis-r03-01-double-frame-e1.png)
- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-03-card-frame-e1.png)

## 暗色の面に弱い菱格子と淡い細線

![暗色の面に弱い菱格子と淡い細線](home/assets/analysis-r03-05-diamond-cta-e1.png)

**観測した特徴**

Home告知内のカプセルは深緑地より暗い面、交差する細い斜線、二本の淡色輪郭、端の小装飾を持つ。白い文字は格子より強く見える。

**抽出した技法（解釈）**

暗い均一面に低コントラストのパターンを重ね、細い明色境界と文字の明度差で装飾と情報を分離する。

**応用方法**

深色テーマのボタンや装飾パネルでは格子を文字より弱くし、中央の可読域を確保する。細線と端飾りで面に細工感を付ける。

**適用上の注意**

縮小すると格子と二重線は見分けにくい。文字の可読性を優先し、必要なら格子を省く。素材や描画技法は未確認。

**根拠**

- [Homeの分析](home/gakuen-idolmaster_home_analysis.md) / [根拠画像](home/assets/analysis-r03-05-diamond-cta-e1.png)
- [Homeの分析](home/gakuen-idolmaster_home_analysis.md) / [根拠画像](home/assets/analysis-r03-05-diamond-cta-e2.png)

## 白い余白に低コントラストの幾何罫

![白い余白に低コントラストの幾何罫](system/assets/analysis-r03-09-plain-geometry-e1.png)

**観測した特徴**

Systemの白地に明るい灰色の区画、円弧、斜めの線があり、画面端で一部が切れる。強い橙の帯や画像より明暗差が小さい。

**抽出した技法（解釈）**

広い明色面の上で弱い幾何学の細線だけを見せ、情報を増やさず背景の表情を付ける。誌面を想起させるフラットな表面処理である。

**応用方法**

白基調のガイド画面や情報パネルの外周に、大きめの格子・円弧・対角線を配置し、端で裁つ。文字領域に入る線は地色に近づける。

**適用上の注意**

文字の画線やカード罫と重なる位置を確認する。紙の物理的な素材やテクスチャ実装は未確認。

**根拠**

- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-09-plain-geometry-e1.png)

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"design-knowledge"` |
| source_id | `"ae416716-c8a8-4227-989e-82b9692487ec"` |
| genre | `"texture-material"` |
| title | `"学園アイドルマスター — Texture \u0026 Material"` |
| items | `[{"id":"fine-double-boundary","name":"細い内外の境界線と明色の間隔","scope":"cross-page","evidence":[{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"3092bf67-fb1c-44f4-8a19-fc928cb8b476","path":"assets/analysis-r03-01-double-frame-e1.png","sha256":"8bc238c15a3a26566a51680dc758b4477f410ab8ceb4020e7d8bb8cd4b3f0e91"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-03-card-frame-e1.png","sha256":"6b9efb13a1df241543ab65588b671069aaa771c786d302ad9bff45504cee45e4"}]},{"id":"dark-lattice-on-capsule","name":"暗色の面に弱い菱格子と淡い細線","scope":"page","evidence":[{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"3092bf67-fb1c-44f4-8a19-fc928cb8b476","path":"assets/analysis-r03-05-diamond-cta-e1.png","sha256":"255bcecf350554035701f696afdf63104076bdf7bc72456de524f3a23093f4a4"},{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"3092bf67-fb1c-44f4-8a19-fc928cb8b476","path":"assets/analysis-r03-05-diamond-cta-e2.png","sha256":"7ccad2f724f1f66329bff9a30d4eabafd70b9c7957344fabe1a23d426ddc937c"}]},{"id":"low-contrast-geometric-paper","name":"白い余白に低コントラストの幾何罫","scope":"page","evidence":[{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-09-plain-geometry-e1.png","sha256":"39e08ef354d9852de0379969d647697d155398e0eef1cbe43315f6ef2144aa37"}]}]` |

</details>
