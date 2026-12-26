# ゼンレスゾーンゼロ — Visual Design

[サイト一覧](zenless_index.md) / PC 日本語版の各項目に示す画面に限定。録画の番号は映像内のフレームで、操作時計との同期や音声は評価対象外。

## 背景写真の終端を主役の輪郭だけが越える

![Home 背景写真の終端を主役の輪郭だけが越える](ja-jp-main/assets/analysis-r02-03-motif-e2.png)

![ニコ 背景写真の終端を主役の輪郭だけが越える](ja-jp-character/assets/analysis-r02-03-motif-e2.png)

![ホーム 背景写真の終端を主役の輪郭だけが越える](ja-jp-main/assets/analysis-r03-03-motif-e2.png)

![ニコ・デマラ 背景写真の終端を主役の輪郭だけが越える](ja-jp-character/assets/analysis-r03-03-motif-e2.png)

### 観測した特徴

Homeでは車輪や車体が角丸の写真から白地へ続く。ニコでは髪とケースが暗い斜線面と明るい背景の境界をまたぐ。

車の先端とニコの髪・ケースは、背景の幾何学的な切れ目をまたぐ。

### 抽出した技法（解釈）

背景の切れ目を残すと、輪郭の一部だけでも前後の差を示せる。

地の境界を一部残すと、飛び出した量を背景との関係で読み取れる。

### 応用方法

製品紹介でまず写真の終端を決める。識別に役立つ部品だけを余白側へ出し、コピーと重ならない縮小幅を決める。

斜線が輪郭に沿って一体化しない角度を選ぶ。

### 適用上の注意

切り抜きの実装は不明。淡い輪郭を白地に置く場合は境界のコントラストを実寸で確認する。

外周が白地に消える場合には切り抜く場所を変える。

### 根拠

- [Home Run 2](ja-jp-main/zenless_ja-jp-main_analysis_index.md#run-2)
- [ニコ Run 2](ja-jp-character/zenless_ja-jp-character_analysis_index.md#run-2)

- [ホーム Run 3](ja-jp-main/zenless_ja-jp-main_analysis_index.md#run-3)
- [ニコ・デマラ Run 3](ja-jp-character/zenless_ja-jp-character_analysis_index.md#run-3)

## 人物色を章札に返し、間に無彩色を置く

![ニコ・デマラ 人物色を章札に返し、間に無彩色を置く](ja-jp-character/assets/analysis-r03-03-motif-e2.png)

![スターライト・ビリー 人物色を章札に返し、間に無彩色を置く](ja-jp-character-b80d86903413d303/assets/analysis-r03-03-motif-e2.png)

### 観測した特徴

ニコの桃色とビリーの赤は衣装や髪から章札にも現れる。ニコでは右下の三角にも同色がある。ビリーの布と左の札には黒い斜面が挟まる。

### 抽出した技法（解釈）

絵と案内を色で結びながら、間の無彩色で異なる輪郭を保つ。

### 応用方法

人物ごとに一色を選び、章の識別面へ戻す。布や髪と接しそうな箇所では黒か白の隙間を取る。

### 適用上の注意

髪色が似る場合や色の判別が難しい場合にも、名前と顔で見分けられることを条件とする。

### 根拠

- [ニコ・デマラ Run 3](ja-jp-character/zenless_ja-jp-character_analysis_index.md#run-3)
- [スターライト・ビリー Run 3](ja-jp-character-b80d86903413d303/zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-3)

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"design-knowledge"` |
| source_id | `"4e943526-36b5-442c-b55a-947846400bd7"` |
| genre | `"visual-design"` |
| title | `"ゼンレスゾーンゼロ — Visual Design"` |
| items | `[{"id":"cutout-edge","name":"背景写真の終端を主役の輪郭だけが越える","scope":"cross-page","evidence":[{"page":"ja-jp-main","resource_id":"b8c5bc96-d413-424e-8b61-70eb919dd9d6","run_id":"d5c13b41-267d-4df6-8570-ea1df0851514","path":"assets/analysis-r02-03-motif-e2.png","sha256":"3e6049be5faceccadab17fef8a0c7177cb39ecd0a0a01d5e75d791a69035209b"},{"page":"ja-jp-character","resource_id":"cfa02c53-4d36-4059-808f-fa4fc0469b95","run_id":"38b314a4-a132-46c7-9590-e62f06ac00e7","path":"assets/analysis-r02-03-motif-e2.png","sha256":"1a06d5db142b71e53debbcaba0116832980ebc5f8df76f06c6bc6ffd423dd794"},{"page":"ja-jp-main","resource_id":"b8c5bc96-d413-424e-8b61-70eb919dd9d6","run_id":"2f77d515-2ae7-47b9-86c8-73a025d90e0e","path":"assets/analysis-r03-03-motif-e2.png","sha256":"5c79c3a1273197412fab9ad79069ef80e9f3bd6a2960a5aeeb5f7f4234cfc6ca"},{"page":"ja-jp-character","resource_id":"cfa02c53-4d36-4059-808f-fa4fc0469b95","run_id":"4c56a6ea-0b65-4f5a-a86f-4f5b2b679a47","path":"assets/analysis-r03-03-motif-e2.png","sha256":"6629c2b6e3e6c97664471e3e53ac0956659bbd674fe284b69f7763cd2f851a8a"}]},{"id":"character-accent-gap","name":"人物色を章札に返し、間に無彩色を置く","scope":"cross-page","evidence":[{"page":"ja-jp-character","resource_id":"cfa02c53-4d36-4059-808f-fa4fc0469b95","run_id":"4c56a6ea-0b65-4f5a-a86f-4f5b2b679a47","path":"assets/analysis-r03-03-motif-e2.png","sha256":"6629c2b6e3e6c97664471e3e53ac0956659bbd674fe284b69f7763cd2f851a8a"},{"page":"ja-jp-character-b80d86903413d303","resource_id":"4c3cb172-c307-4a29-a146-129ea33b92ab","run_id":"8f10c21c-4a02-42fc-b356-84236fa10f7b","path":"assets/analysis-r03-03-motif-e2.png","sha256":"3776460a7a0fb60fb58621ebde10ce2573ef3740de691946e253dd5fd3a6c57b"}]}]` |

</details>
