# ゼンレスゾーンゼロ — UI

[サイト一覧](zenless_index.md) / MOBILE 日本語版の各項目に示す画面に限定。録画の番号は映像内のフレームで、操作時計との同期や音声は評価対象外。

## 隣の候補を暗く切り残し、現在の幅を示す

![設定ファイル 隣の候補を暗く切り残し、現在の幅を示す](m-ja-jp-world/assets/analysis-r01-02-control-e2.png)

![ビリー 隣の候補を暗く切り残し、現在の幅を示す](m-ja-jp-character-5df8a916f85e0d95/assets/analysis-r01-02-control-e2.png)

### 観測した特徴

設定ファイルは約277pxの中央表紙の左右に短い暗色面が残る。ビリーの顔の小窓では左端に赤い縁が付き、右に次の一部が見える。

### 抽出した技法（解釈）

候補の断片は列の続きを、明暗や縁は現在地を示す。中央と先頭のどちらを選ぶ構成にも使える。

### 応用方法

装備一覧で隣の境界線と絵の一部が同時に見える余白を取る。末尾に達した状態でも存在しない候補を示さないか確認する。

### 適用上の注意

静止画での手掛かりに限る。スワイプ対応、循環、端での停止は未確認。切れた領域を唯一の操作手段にしない。

### 根拠

- [設定ファイル Run 1](m-ja-jp-world/zenless_m-ja-jp-world_analysis_index.md#run-1)
- [ビリー Run 1](m-ja-jp-character-5df8a916f85e0d95/zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1)

## 閲覧中の入口と登録の確定操作を別の帯に置く

![Home 閲覧中の入口と登録の確定操作を別の帯に置く](m-ja-jp-main/assets/analysis-r02-02-control-e2.png)

![ニュース 閲覧中の入口と登録の確定操作を別の帯に置く](m-ja-jp-news/assets/analysis-r02-02-signup-e1.png)

### 観測した特徴

Homeの下端は黄緑の角丸ボタンが二つ並ぶ。ニュース末尾は入力欄と同意文の下に横長の黄緑ボタンが一つある。

### 抽出した技法（解釈）

同じ強い色でも、並列の行き先には等幅の二択、手順の最後には入力幅に沿った一択を使い分けられる。

### 応用方法

資料サイトなら閲覧時の二つの配布形式を横並びにし、通知登録は説明と入力欄を一組として最後に全幅の送信ボタンを置く。

### 適用上の注意

登録操作は実行していない。同意の有効状態や送信結果は不明。翻訳で二択の文字が欠ける場合は縦に積む。

### 根拠

- [Home Run 2](m-ja-jp-main/zenless_m-ja-jp-main_analysis_index.md#run-2)
- [ニュース Run 2](m-ja-jp-news/zenless_m-ja-jp-news_analysis_index.md#run-2)

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"design-knowledge"` |
| source_id | `"90ac7ef7-ec7f-48f9-9cf2-c1a305e2d427"` |
| genre | `"ui"` |
| title | `"ゼンレスゾーンゼロ — UI"` |
| items | `[{"id":"edge-continuation","name":"隣の候補を暗く切り残し、現在の幅を示す","scope":"cross-page","evidence":[{"page":"m-ja-jp-world","resource_id":"4029e82b-189d-4b07-84b0-6e2e40468df1","run_id":"6b17143a-aa43-4c85-93e5-c41fee24c5ee","path":"assets/analysis-r01-02-control-e2.png","sha256":"109d567f78f863859d13629effdeb24722adf5a2a3894c9e6bb9ed75604683ae"},{"page":"m-ja-jp-character-5df8a916f85e0d95","resource_id":"93f39dd7-0bf0-4c27-b053-72eb6216fa3a","run_id":"1fe09659-9e8e-41aa-88bc-77ec49cf63cf","path":"assets/analysis-r01-02-control-e2.png","sha256":"120f08c6f9c26422c658dec0d22b2a39b26cb464e658d5c6f833a2a1f50bff28"}]},{"id":"two-action-bands","name":"閲覧中の入口と登録の確定操作を別の帯に置く","scope":"cross-page","evidence":[{"page":"m-ja-jp-main","resource_id":"0e9f269f-0bc2-4811-9e24-3b5306f98874","run_id":"e6c5e3f9-25ca-4af6-aa2a-91009a1787d6","path":"assets/analysis-r02-02-control-e2.png","sha256":"bd632551b1be3ed430ee92ccf9eac3bbc619905efd13200235467053c0ff8465"},{"page":"m-ja-jp-news","resource_id":"0d85e130-a581-417e-87a1-0b49aeb41b7d","run_id":"869ab923-a127-4220-9b30-d990ea540aae","path":"assets/analysis-r02-02-signup-e1.png","sha256":"28829a6d81f48008d61bb2150f0e802f783b9c4088ecef6f60782c1f9d8fa8a1"}]}]` |

</details>
