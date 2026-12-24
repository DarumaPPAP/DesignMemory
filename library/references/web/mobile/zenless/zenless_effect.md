# ゼンレスゾーンゼロ — Effect

[サイト一覧](zenless_index.md) / MOBILE 日本語版の各項目に示す画面に限定。録画の番号は映像内のフレームで、操作時計との同期や音声は評価対象外。

## 縦移動中にロゴ縮小とメニュー出現を段階に分ける

![Home 178](m-ja-jp-main/assets/analysis-r01-frame-0178.png)

![Home 192](m-ja-jp-main/assets/analysis-r01-frame-0192.png)

![Home 225](m-ja-jp-main/assets/analysis-r01-frame-0225.png)

### 観測した特徴

Homeの縦移動で178フレームでは大小のロゴが重なり、下端に二つのボタンが残る。192では横組みの小型ロゴになり下端の二択が消え、225では右上に三本線が見える。

### 抽出した技法（解釈）

先にブランドの表示を小さくしてから移動用の印を出すと、閲覧領域を広げながら上辺に同じ目印を残せる。

### 応用方法

縦長の作品集で表紙、章の境目、本文の三状態を設計する。途中で指を止め、ロゴの重なりやボタンの消失中も行き先が分かるか調べる。

### 適用上の注意

一度の下方向移動のみ。入力と録画は非同期で、各番号は映像内の標本。逆方向や時間閾値、音の反応は判断できない。

### 根拠

- [Home Run 1](m-ja-jp-main/zenless_m-ja-jp-main_analysis_index.md#run-1) / [時系列](m-ja-jp-main/zenless_m-ja-jp-main_ui.md#run-1-item-1) / [元動画](m-ja-jp-main/assets/analysis-r01-recording.mp4)

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"design-knowledge"` |
| source_id | `"90ac7ef7-ec7f-48f9-9cf2-c1a305e2d427"` |
| genre | `"effect"` |
| title | `"ゼンレスゾーンゼロ — Effect"` |
| items | `[{"id":"header-handoff","name":"縦移動中にロゴ縮小とメニュー出現を段階に分ける","scope":"page","evidence":[{"page":"m-ja-jp-main","resource_id":"0e9f269f-0bc2-4811-9e24-3b5306f98874","run_id":"1db0751e-6dd1-47fb-b2f7-5dd067917c9a","path":"assets/analysis-r01-frame-0178.png","sha256":"605f769d717c55b510574c5137e61bfd796f99a914026fbdc23a96f320333b40"},{"page":"m-ja-jp-main","resource_id":"0e9f269f-0bc2-4811-9e24-3b5306f98874","run_id":"1db0751e-6dd1-47fb-b2f7-5dd067917c9a","path":"assets/analysis-r01-frame-0192.png","sha256":"da8cb106906af7a98307d1de35de06732684834c1be0d4c72f0128d176ff49b2"},{"page":"m-ja-jp-main","resource_id":"0e9f269f-0bc2-4811-9e24-3b5306f98874","run_id":"1db0751e-6dd1-47fb-b2f7-5dd067917c9a","path":"assets/analysis-r01-frame-0225.png","sha256":"dc56845cb2002ac7774350e92e949999697b5edb2f16f2011a69fc049550726b"}]}]` |

</details>
