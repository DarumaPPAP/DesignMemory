# ゼンレスゾーンゼロ — Layout

[サイト一覧](zenless_index.md) / MOBILE 日本語版の各項目に示す画面に限定。録画の番号は映像内のフレームで、操作時計との同期や音声は評価対象外。

## 一覧の列数を選択前に読む情報量で決める

![ニュース 一覧の列数を選択前に読む情報量で決める](m-ja-jp-news/assets/analysis-r02-e1-layout-map.png)

![映像資料 一覧の列数を選択前に読む情報量で決める](m-ja-jp-video/assets/analysis-r01-e1-layout-map.png)

### 観測した特徴

ニュースは約350pxの一列で写真の下に日付・分類と表題が続く。映像は同じ390px幅に二列で、短い表題が折り返され、日付は下に位置する。

### 抽出した技法（解釈）

記事では一件を読み切る幅を、映像では隣と絵柄を比較する幅を先に確保できる。

### 応用方法

攻略記事と予告編を扱うサイトなら、長い見出しと似た画像を入れた二種類の試作を作る。見出し末尾が識別に必要な一覧は一列に戻す。

### 適用上の注意

画像の差が乏しい場合や文字拡大時は、二列のまま行数制限すると手掛かりが消える。

### 根拠

- [ニュース Run 2](m-ja-jp-news/zenless_m-ja-jp-news_analysis_index.md#run-2)
- [映像資料 Run 1](m-ja-jp-video/zenless_m-ja-jp-video_analysis_index.md#run-1)

## 立ち絵の下に名前を読む帯を確保する

![ニコ 立ち絵の下に名前を読む帯を確保する](m-ja-jp-character/assets/analysis-r01-e1-layout-map.png)

![ビリー 立ち絵の下に名前を読む帯を確保する](m-ja-jp-character-5df8a916f85e0d95/assets/analysis-r01-e1-layout-map.png)

### 観測した特徴

ニコもビリーも上側に肖像があり、左揃えの名前の下に細い声優欄と説明が続く。ビリーの足先は名前の右側にかかる。

### 抽出した技法（解釈）

顔の位置と本文の開始側を揃えれば、衣装や武器の輪郭が違っても同じ順番で読める。

### 応用方法

人物図鑑では最長名と二行の訳名で文字領域を先に決め、余った右端だけを足や衣装が入れる領域にする。

### 適用上の注意

輪郭と字が重なる背景では名前の周囲を単色に戻す。二人以外の身長差は未確認。

### 根拠

- [ニコ Run 1](m-ja-jp-character/zenless_m-ja-jp-character_analysis_index.md#run-1)
- [ビリー Run 1](m-ja-jp-character-5df8a916f85e0d95/zenless_m-ja-jp-character-5df8a916f85e0d95_analysis_index.md#run-1)

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"design-knowledge"` |
| source_id | `"90ac7ef7-ec7f-48f9-9cf2-c1a305e2d427"` |
| genre | `"layout"` |
| title | `"ゼンレスゾーンゼロ — Layout"` |
| items | `[{"id":"reading-density","name":"一覧の列数を選択前に読む情報量で決める","scope":"cross-page","evidence":[{"page":"m-ja-jp-news","resource_id":"0d85e130-a581-417e-87a1-0b49aeb41b7d","run_id":"869ab923-a127-4220-9b30-d990ea540aae","path":"assets/analysis-r02-e1-layout-map.png","sha256":"461084500404641676d1150c234653fa1a2d41da498ec2f151c79b650642ca9a"},{"page":"m-ja-jp-video","resource_id":"15615526-28de-45b7-9eb3-534b1fd7bb6d","run_id":"b6aa273b-2c58-49b5-aa42-f010f426fe8d","path":"assets/analysis-r01-e1-layout-map.png","sha256":"1d32eb6533fda78e19a18f6b1fe19ebccbf397a908f51522a9015b5190032270"}]},{"id":"portrait-baseline","name":"立ち絵の下に名前を読む帯を確保する","scope":"cross-page","evidence":[{"page":"m-ja-jp-character","resource_id":"f92c8ff1-661c-47a7-971b-d70e0c6a73ae","run_id":"99e7214b-d6c6-40aa-a349-2a6850b5ccd4","path":"assets/analysis-r01-e1-layout-map.png","sha256":"f563c2e18ac09955ce5c3416d46cc3b17339f7b10c9e20abf94d92a6d66766cd"},{"page":"m-ja-jp-character-5df8a916f85e0d95","resource_id":"93f39dd7-0bf0-4c27-b053-72eb6216fa3a","run_id":"1fe09659-9e8e-41aa-88bc-77ec49cf63cf","path":"assets/analysis-r01-e1-layout-map.png","sha256":"0db66a947c4d31872793db221102bbbb95cdbe9ac192c8fcd93e589a198062c5"}]}]` |

</details>
