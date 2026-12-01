# 学園アイドルマスター — Layout

[タイトル一覧](gakuen-idolmaster_index.md)

確認範囲：Home（告知表示中）・System（保存されたDesktop/Mobile）。既存v3分析に基づくAIの知識整理。通常Homeや未分析ページの共通仕様は断定しない。

## 左の章導入と中央の説明帯・カード列

![左の章導入と中央の説明帯・カード列](system/assets/analysis-r03-e1-wireframe.png)

**観測した特徴**

SystemのDesktopでは左の章名、中央の短文帯、四列の紹介カードが続く。帯は幅約66%、カード列は約86%。カード上端と列間がそろい、帯の下に約61 pxの空きがある。

**抽出した技法（解釈）**

章名の整列軸とコンテンツ群の整列軸を分ける。説明帯とカード群は同じ中央軸で結び、余白で情報密度を切り替える。

**応用方法**

機能紹介やチュートリアルでは左に章名、中央に要旨、下に同じ外枠の機能カードを配置し、画像ごとの色や構図は変えられるようにする。

**適用上の注意**

保存範囲の構成であり、正確なCSSやスクロール後は不明。Mobileの章名・帯はCookie案内で遮蔽されるため表示有無を断定しない。

**根拠**

- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-e1-wireframe.png)
- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-e1-layout-map.png)

## 列数を変更してもカードの基準を保つ

![列数を変更してもカードの基準を保つ](system/assets/analysis-r03-e1-wireframe.png)

**観測した特徴**

Systemの四種類の紹介画像はDesktop一行四列からMobile二行二列へ変わる。外接幅は画幅の約86%から約92%、列間は約30 pxから約16 pxに変化。Mobile上段の橙の短文帯は同じ高さに並ぶ。

**抽出した技法（解釈）**

カード群は列数を変更しても外枠・列軸・内側の見出し基準を保持すると、反復する情報単位を追いやすくなると考えられる。

**応用方法**

キャラクター一覧や機能タイルの狭幅版では列を減らし、行ごとに見出しの高さを揃える。カード上に重なる共通操作の位置も別途検討する。

**適用上の注意**

二つの保存幅での観測であり、切替幅や自動レイアウトの実装は未観測。下段の画面外を補完しない。

**根拠**

- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-e1-wireframe.png)
- [Systemの分析](system/gakuen-idolmaster_system_analysis.md) / [根拠画像](system/assets/analysis-r03-e2-wireframe.png)

## 中央の告知と別目的の案内を分離する

![中央の告知と別目的の案内を分離する](home/assets/analysis-r03-e1-wireframe.png)

**観測した特徴**

Homeの保存状態は通常画面ではなく告知表示中。Desktopは人物左・文言右の横長告知が中央にあり、上端Cookie帯との間に102 pxの空き。MobileではCookie帯が保存高の約39%を占め、告知の上端が隠れる。

**抽出した技法（解釈）**

絵・文言・行動を一つの告知枠内にまとめ、システム通知や閉じる操作を別の領域に置く。目的の異なる操作を混同させないための構成として利用できる。

**応用方法**

ゲーム内イベント告知では人物と文言の左右関係、文言側の縦整列を維持する。狭幅で通知が重なる場合は、告知の境界と閉じる操作の所属が見える状態を設計する。

**適用上の注意**

通常Homeの構造、告知を閉じる操作、正確な重なり順や中間幅は未確認。告知状態をサイト全体のLayoutとして扱わない。

**根拠**

- [Homeの分析](home/gakuen-idolmaster_home_analysis.md) / [根拠画像](home/assets/analysis-r03-e1-wireframe.png)
- [Homeの分析](home/gakuen-idolmaster_home_analysis.md) / [根拠画像](home/assets/analysis-r03-e2-wireframe.png)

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
| items | `[{"id":"asymmetric-intro-centered-grid","name":"左の章導入と中央の説明帯・カード列","scope":"page","evidence":[{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-e1-wireframe.png","sha256":"a738f8b83831116be449e7862f58a21ab0ea4cc187a6423c7203f364623c7674"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-e1-layout-map.png","sha256":"50fb15925b91028f6f2c9c573f98947edc2977eb477c684cdbe2e7f8218433d1"}]},{"id":"reflow-grid-with-shared-frame","name":"列数を変更してもカードの基準を保つ","scope":"page","evidence":[{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-e1-wireframe.png","sha256":"a738f8b83831116be449e7862f58a21ab0ea4cc187a6423c7203f364623c7674"},{"page":"system","resource_id":"ef21d5ec-f4c6-4195-b25c-92f9d2bd66e5","run_id":"1c1da573-0378-482f-bef9-d100c90db1de","path":"assets/analysis-r03-e2-wireframe.png","sha256":"3ad048cbb3248215f6218c0cc685813460acbaf54b794c0eb34c8a7fc357ea4a"}]},{"id":"central-promo-with-independent-notice","name":"中央の告知と別目的の案内を分離する","scope":"page","evidence":[{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"3092bf67-fb1c-44f4-8a19-fc928cb8b476","path":"assets/analysis-r03-e1-wireframe.png","sha256":"8a13f21df16c0239e78c02518da443b9eb034a6f6c99f1137fbb79dd131d9c09"},{"page":"home","resource_id":"d5aeb09c-7fc9-492d-af4b-1af972f43cf4","run_id":"3092bf67-fb1c-44f4-8a19-fc928cb8b476","path":"assets/analysis-r03-e2-wireframe.png","sha256":"c6d8086a7500bf21a370fbbf9fb003bf147a879c3801285987da052b5abffcf2"}]}]` |

</details>
