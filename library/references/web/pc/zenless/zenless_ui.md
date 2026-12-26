# ゼンレスゾーンゼロ — UI

[サイト一覧](zenless_index.md) / PC 日本語版の各項目に示す画面に限定。録画の番号は映像内のフレームで、操作時計との同期や音声は評価対象外。

## 候補を探す操作と表示中の人物の変更を分ける

![ビリー 170](ja-jp-character-b80d86903413d303/assets/analysis-r01-frame-0170.png)

![ビリー 192](ja-jp-character-b80d86903413d303/assets/analysis-r01-frame-0192.png)

![ビリー 299](ja-jp-character-b80d86903413d303/assets/analysis-r01-frame-0299.png)

![ニコ 210](ja-jp-character/assets/analysis-r01-frame-0210.png)

![ニコ 286](ja-jp-character/assets/analysis-r01-frame-0286.png)

![ニコ 421](ja-jp-character/assets/analysis-r01-frame-0421.png)

![スターライト・ビリー フレーム183](ja-jp-character-b80d86903413d303/assets/analysis-r04-frame-0183.png)

![スターライト・ビリー フレーム314](ja-jp-character-b80d86903413d303/assets/analysis-r04-frame-0314.png)

![ニコ・デマラ フレーム258](ja-jp-character/assets/analysis-r04-frame-0258.png)

### 観測した特徴

ビリーは右矢印を操作すると候補と矢印の向きが変わり、大きな名前は残る。ニコは陣営一覧で紋章の格子が人物を覆い、戻るとニコと選択枠が再び見える。

ビリーの赤枠が途中まで見える時点で左矢印が出る。ニコから開いた一覧は右側の所属を黄緑の枠で示す。

### 抽出した技法（解釈）

同じ階層では候補列だけを動かし、広い一覧を開くときは元の選択が分かる復帰先を用意できる。

閲覧位置と選択値を分けるには、選択枠が隠れる前に復帰方法を見せるとよい。

### 応用方法

装備比較で一覧送りと装備確定を別操作にする。選択中の品が列外に出たときも詳細名を残し、一覧を閉じた時の枠と名前の一致を確認する。

選択中の顔が半分切れた時点も検査し、戻れる辺と現在の大判を同時に残す。

### 適用上の注意

この録画では別人物への確定切替の時間順、音声、フォーカス復帰は未検証。現在の顔が列外にある場合は選択解除との混同に注意する。

大判の名前も同時に入れ替えると候補の閲覧と決定を区別しにくい。

### 根拠

- [ビリー Run 1](ja-jp-character-b80d86903413d303/zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-1) / [時系列](ja-jp-character-b80d86903413d303/zenless_ja-jp-character-b80d86903413d303_ui.md#run-1-item-1) / [元動画](ja-jp-character-b80d86903413d303/assets/analysis-r01-recording.mp4)
- [ニコ Run 1](ja-jp-character/zenless_ja-jp-character_analysis_index.md#run-1) / [時系列](ja-jp-character/zenless_ja-jp-character_ui.md#run-1-item-1) / [元動画](ja-jp-character/assets/analysis-r01-recording.mp4)

- [スターライト・ビリー Run 4](ja-jp-character-b80d86903413d303/zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-4) / [時系列](ja-jp-character-b80d86903413d303/zenless_ja-jp-character-b80d86903413d303_ui.md#run-4-item-1) / [元動画](ja-jp-character-b80d86903413d303/assets/analysis-r04-recording.mp4)
- [ニコ・デマラ Run 4](ja-jp-character/zenless_ja-jp-character_analysis_index.md#run-4) / [時系列](ja-jp-character/zenless_ja-jp-character_ui.md#run-4-item-1) / [元動画](ja-jp-character/assets/analysis-r04-recording.mp4)

## 分類の現在地を残して隣の候補を一時的に強調する

![ニュース 120](ja-jp-news/assets/analysis-r01-frame-0120.png)

![ニュース 201](ja-jp-news/assets/analysis-r01-frame-0201.png)

![ニュース 375](ja-jp-news/assets/analysis-r01-frame-0375.png)

![ニュース情報 フレーム210](ja-jp-news/assets/analysis-r04-frame-0210.png)

![映像資料 フレーム210](ja-jp-video/assets/analysis-r03-frame-0210.png)

### 観測した特徴

「最新」の白地は維持され、ポインターが隣にある間は「ニュース」にも斜めの白面が出る。離脱後に後者だけ黒へ戻り、記事の順は変わらない。

四分類のニュースと五分類の映像の双方で、隣に白い札が増えても最新の白は残る。

### 抽出した技法（解釈）

現在地の印を消さずに応答すると、一覧を切り替える前に候補の範囲を示せる。

幅の違いよりも、二枚の間に残る黒い切れ目が別候補を区別する。

### 応用方法

カテゴリ帯で現在地、隣に重ねた時、離脱後を並べて試作する。二つの白面が同時に出ても区別できるよう現在地に下線を加える案を検証する。

二枚の札が接する場合は一方の両端に地色の隙間を残す。

### 適用上の注意

下線は応用案。クリック後の結果やタッチ時の反応、入力遅延は未確認。

白面だけで現在値を判別できるのは退出後。滞在中にも必要なら選択済みの札に印を加える。

### 根拠

- [ニュース Run 1](ja-jp-news/zenless_ja-jp-news_analysis_index.md#run-1) / [時系列](ja-jp-news/zenless_ja-jp-news_ui.md#run-1-item-1) / [元動画](ja-jp-news/assets/analysis-r01-recording.mp4)

- [ニュース情報 Run 4](ja-jp-news/zenless_ja-jp-news_analysis_index.md#run-4) / [時系列](ja-jp-news/zenless_ja-jp-news_ui.md#run-4-item-1) / [元動画](ja-jp-news/assets/analysis-r04-recording.mp4)
- [映像資料 Run 3](ja-jp-video/zenless_ja-jp-video_analysis_index.md#run-3) / [時系列](ja-jp-video/zenless_ja-jp-video_effect.md#run-3-item-1) / [元動画](ja-jp-video/assets/analysis-r03-recording.mp4)

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"design-knowledge"` |
| source_id | `"4e943526-36b5-442c-b55a-947846400bd7"` |
| genre | `"ui"` |
| title | `"ゼンレスゾーンゼロ — UI"` |
| items | `[{"id":"browse-without-commit","name":"候補を探す操作と表示中の人物の変更を分ける","scope":"cross-page","evidence":[{"page":"ja-jp-character-b80d86903413d303","resource_id":"4c3cb172-c307-4a29-a146-129ea33b92ab","run_id":"e4de7230-faaf-4174-9cf5-101481e367dc","path":"assets/analysis-r01-frame-0170.png","sha256":"cec2643c5cdd96d9d97fc5d7e9950cf5780a0c63e6fa3e1941c90a78be0af400"},{"page":"ja-jp-character-b80d86903413d303","resource_id":"4c3cb172-c307-4a29-a146-129ea33b92ab","run_id":"e4de7230-faaf-4174-9cf5-101481e367dc","path":"assets/analysis-r01-frame-0192.png","sha256":"bf40df4f5b8d51bd23838af30e8b3656592ddd8c249758d7847484f6e75c524f"},{"page":"ja-jp-character-b80d86903413d303","resource_id":"4c3cb172-c307-4a29-a146-129ea33b92ab","run_id":"e4de7230-faaf-4174-9cf5-101481e367dc","path":"assets/analysis-r01-frame-0299.png","sha256":"d2933176995afff8753c8217153d8f801249327ac43036352bb12f616bfaed33"},{"page":"ja-jp-character","resource_id":"cfa02c53-4d36-4059-808f-fa4fc0469b95","run_id":"12a45d60-d04f-4b5c-a5fa-0ff4063d75d3","path":"assets/analysis-r01-frame-0210.png","sha256":"d16bf8be0d8722b96b40d564992a66003eec9a38b3d75117fc6b7a7f1bb15da9"},{"page":"ja-jp-character","resource_id":"cfa02c53-4d36-4059-808f-fa4fc0469b95","run_id":"12a45d60-d04f-4b5c-a5fa-0ff4063d75d3","path":"assets/analysis-r01-frame-0286.png","sha256":"299644d964fea857f1fbe012d4a06cb98d9d8c620a944d39ac02729b0eafc06b"},{"page":"ja-jp-character","resource_id":"cfa02c53-4d36-4059-808f-fa4fc0469b95","run_id":"12a45d60-d04f-4b5c-a5fa-0ff4063d75d3","path":"assets/analysis-r01-frame-0421.png","sha256":"ed31d37351805c63502fe6745856b5d8bddb150f3bf88a75eff3b65b05444a0c"},{"page":"ja-jp-character-b80d86903413d303","resource_id":"4c3cb172-c307-4a29-a146-129ea33b92ab","run_id":"f33021a5-5a9a-4a56-ab9e-f49195b96002","path":"assets/analysis-r04-frame-0183.png","sha256":"c70af037da5c46d469877a93fa30d4753717dfa3d68d9fed83b87bb8c9ab10f3"},{"page":"ja-jp-character-b80d86903413d303","resource_id":"4c3cb172-c307-4a29-a146-129ea33b92ab","run_id":"f33021a5-5a9a-4a56-ab9e-f49195b96002","path":"assets/analysis-r04-frame-0314.png","sha256":"83f77d3e60172c785ee2de095561aa0196470be1a17000309dc1b411ba786486"},{"page":"ja-jp-character","resource_id":"cfa02c53-4d36-4059-808f-fa4fc0469b95","run_id":"7d4c4aca-c1f5-4b53-a3f5-5cc79c31dcde","path":"assets/analysis-r04-frame-0258.png","sha256":"d97863e60c7fdc84c0aee80c1e3a7a577fa8b45afbf8eee17adcee09185155d9"}]},{"id":"hover-vs-current","name":"分類の現在地を残して隣の候補を一時的に強調する","scope":"cross-page","evidence":[{"page":"ja-jp-news","resource_id":"ba9c2f75-be89-4a07-983d-15c9075c3045","run_id":"2fae7fd2-3f89-4f32-b19d-95220b7681e4","path":"assets/analysis-r01-frame-0120.png","sha256":"0d81271d4843d7338c895c621e3480fcbd31bb6fe02459fc0ff92b9946a974b5"},{"page":"ja-jp-news","resource_id":"ba9c2f75-be89-4a07-983d-15c9075c3045","run_id":"2fae7fd2-3f89-4f32-b19d-95220b7681e4","path":"assets/analysis-r01-frame-0201.png","sha256":"2b0c80492ae1fbf300e56d2efbb4760614e1fda7f01a081826923136d4e88146"},{"page":"ja-jp-news","resource_id":"ba9c2f75-be89-4a07-983d-15c9075c3045","run_id":"2fae7fd2-3f89-4f32-b19d-95220b7681e4","path":"assets/analysis-r01-frame-0375.png","sha256":"4fcb61dcfcbee946f06c990bb94e863d56aefa8ea93751850aac0f40a16ef409"},{"page":"ja-jp-news","resource_id":"ba9c2f75-be89-4a07-983d-15c9075c3045","run_id":"08ad6423-a5ae-4f83-88b9-e176381dba24","path":"assets/analysis-r04-frame-0210.png","sha256":"7d53916c411cb9ac5591d7c3956eba2b5c515d95901c1d3105d796c05c224bdb"},{"page":"ja-jp-video","resource_id":"485bef03-229e-40bf-8462-a0924ff97928","run_id":"373567a7-b1ff-417c-bc85-dbfd1409c549","path":"assets/analysis-r03-frame-0210.png","sha256":"88322dec39ebddeba14360bf32a73dbb9ef9bc686a2345d87c4465d6f587b54f"}]}]` |

</details>
