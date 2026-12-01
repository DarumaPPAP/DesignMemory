# 学園アイドルマスター — UI Design

[タイトル一覧](gakuen-idolmaster_index.md)

確認範囲：Home（告知表示中）・System（保存されたDesktop/Mobile）。既存v3分析に基づくAIの知識整理。通常Homeや未分析ページの共通仕様は断定しない。

[関連：Texture & Material](gakuen-idolmaster_texture-material.md)

## 段差と星を持つ共通カードフレーム

![段差と星を持つ共通カードフレーム](system/assets/analysis-r03-03-card-frame-e1.png)

**観測した特徴**

Systemのカード外枠は上辺の一部がせり上がり、中央に四方向の星が付く。絵の境界は外罫の内側にあり、Mobileでも段差と星が反復する。

**抽出した技法（解釈）**

カードの形状と中央の目印を共通化し、中に入る画像の構成を独立させる。表面の線・余白の処理はTexture & Material側で扱う。

**応用方法**

キャラクターカード、機能紹介、アイテムサムネイルの共通外形として使う。画像のみを変え、外形と目印の位置は保つ。

**適用上の注意**

狭幅では段差や星が判別できるサイズを確保する。Homeの告知枠と同じ形状だとは断定しない。

**根拠**

- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-03-card-frame-e1.png)
- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-03-card-frame-e2.png)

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

- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-02-orange-benefit-strip-e1.png)

## 告知内の行動と枠外の閉じる操作

![告知内の行動と枠外の閉じる操作](home/assets/analysis-r03-05-diamond-cta-e1.png)

**観測した特徴**

Home告知の右半面に暗緑のカプセル形の案内がある。Mobileでは枠外のCLOSEと細線の×が横に並び、囲う塗り面はない。

**抽出した技法（解釈）**

告知内容に属する行動は文言の近くにまとめ、閉じる操作は告知の外周と区別する。形と所属の差を設ける。

**応用方法**

イベント告知やキャンペーンパネルの案内先と閉じる操作を別部品とする。閉じるラベルと記号は一組にし、押下領域は見た目と別に確保する。

**適用上の注意**

操作結果は未確認。実際の操作領域やアクセシビリティは実装後に検証する。

**根拠**

- [Homeの分析](home/gakuen-idolmaster_home_analysis.md) / [根拠画像](home/assets/analysis-r03-05-diamond-cta-e1.png)
- [Homeの分析](home/gakuen-idolmaster_home_analysis.md) / [根拠画像](home/assets/analysis-r03-06-close-cross-e2.png)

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

- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-10-triangle-roundel-e1.png)
- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-10-triangle-roundel-e2.png)

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"design-knowledge"` |
| source_id | `"ae416716-c8a8-4227-989e-82b9692487ec"` |
| genre | `"ui-design"` |
| title | `"学園アイドルマスター — UI Design"` |
| items | `[{"id":"framed-pictorial-card","name":"段差と星を持つ共通カードフレーム","scope":"page","evidence":[{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-03-card-frame-e1.png","sha256":"6b9efb13a1df241543ab65588b671069aaa771c786d302ad9bff45504cee45e4"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-03-card-frame-e2.png","sha256":"33d80dffa707360cb7b9c95ee54cb7146d08fc40fc3c9363da408cb9b6ba3cd0"}]},{"id":"diagonal-corner-banner","name":"対角だけを丸める短文帯","scope":"page","evidence":[{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-02-orange-benefit-strip-e1.png","sha256":"180a12be5eae595e3b4e6e963f184dfef1c216b97d8ccb7762808c03f841519c"}]},{"id":"in-frame-action-outside-dismiss","name":"告知内の行動と枠外の閉じる操作","scope":"page","evidence":[{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"3092bf67-fb1c-44f4-8a19-fc928cb8b476","path":"assets/analysis-r03-05-diamond-cta-e1.png","sha256":"255bcecf350554035701f696afdf63104076bdf7bc72456de524f3a23093f4a4"},{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"3092bf67-fb1c-44f4-8a19-fc928cb8b476","path":"assets/analysis-r03-06-close-cross-e2.png","sha256":"e476d904146202b8556faae565929bde60e0631a9bf2214e6b26b4b351d78d5f"}]},{"id":"roundel-over-image","name":"画像上でも境界を読める円形補助操作","scope":"page","evidence":[{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-10-triangle-roundel-e1.png","sha256":"df989e47686cc2a8f4fdaadb59d00a63fe1687b687cc7c492e98af42b199a1af"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-10-triangle-roundel-e2.png","sha256":"6278397c3717d319cef359046fdee74e42c777c22ff78984f3df17ba471e44ba"}]}]` |

</details>
