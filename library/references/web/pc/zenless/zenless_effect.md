# ゼンレスゾーンゼロ — Effect

[サイト一覧](zenless_index.md) / PC 日本語版の各項目に示す画面に限定。録画の番号は映像内のフレームで、操作時計との同期や音声は評価対象外。

## 章の位置を先に確定し、人物と名前を順番に見せる

![Home 185](ja-jp-main/assets/analysis-r01-frame-0185.png)

![Home 205](ja-jp-main/assets/analysis-r01-frame-0205.png)

![Home 230](ja-jp-main/assets/analysis-r01-frame-0230.png)

![Home 315](ja-jp-main/assets/analysis-r01-frame-0315.png)

![ホーム フレーム196](ja-jp-main/assets/analysis-r04-frame-0196.png)

![ホーム フレーム394](ja-jp-main/assets/analysis-r04-frame-0394.png)

### 観測した特徴

185フレームで車が残る間に右端は02を示す。205で人物、230で右端に名前の一部、315では二行の名前全体が見える。

ホイール一入力でも02、人物、右の氏名の順に揃う。230フレーム目では名前の右が切れ、394では末尾まで見える。

### 抽出した技法（解釈）

章番号を先に読める状態にすると、異なる距離を動く像と文字に共通の行き先を示せる。

本文の移動終了と読み取り可能な時点を別に評価すると、章移動の終点を見誤りにくい。

### 応用方法

章送りのある作品集で章の印、主役、説明の順に静止位置を決める。早送りや動きの軽減時は最終位置だけでも読めるようにする。

見出しの最後の文字、頭部、候補列の三点が残るところまで確認する。

### 適用上の注意

01から02への移動のみ。初回ロードとは異なる。合成全長画像から時間や固定表示の回数を推定しない。

今回の移動量は1440×900の先頭からのみ有効。他の画面には転用しない。

### 根拠

- [Home Run 1](ja-jp-main/zenless_ja-jp-main_analysis_index.md#run-1) / [時系列](ja-jp-main/zenless_ja-jp-main_effect.md#run-1-item-1) / [元動画](ja-jp-main/assets/analysis-r01-recording.mp4)

- [ホーム Run 4](ja-jp-main/zenless_ja-jp-main_analysis_index.md#run-4) / [時系列](ja-jp-main/zenless_ja-jp-main_effect.md#run-4-item-1) / [元動画](ja-jp-main/assets/analysis-r04-recording.mp4)

## 表紙の開示を閉じてから明度で次の主役を渡す

![設定ファイル 217](ja-jp-world/assets/analysis-r01-frame-0217.png)

![設定ファイル 285](ja-jp-world/assets/analysis-r01-frame-0285.png)

![設定ファイル 390](ja-jp-world/assets/analysis-r01-frame-0390.png)

![設定ファイル 415](ja-jp-world/assets/analysis-r01-frame-0415.png)

![設定ファイル フレーム366](ja-jp-world/assets/analysis-r04-frame-0366.png)

![設定ファイル フレーム493](ja-jp-world/assets/analysis-r04-frame-0493.png)

### 観測した特徴

217ではカセットの黄緑ラベルがのぞき、285では細くなる。390で大きな旧表紙は暗く、右の小さい表紙は既に明るい。415で新表紙が中央に近づく。

366フレーム目では大きい左の旧表紙より小さな右の新表紙が明るい。493で中央と最大の明度が再び揃う。

### 抽出した技法（解釈）

一枚の内部を見せる変化と、選択対象を変える移動を分ける。移動中は明度を手掛かりに次の対象を追える。

見るべき相手を位置に先立って知らせると、入れ替わる二冊を追いやすい。

### 応用方法

アルバム選択で試し見を閉じ、次の題字を明るくしてから拡大する。中間状態でどちらの題字を読めるかを確認する。

旧項目の縮小途中で新しい題名の明度を先に上げる。

### 適用上の注意

一方向の録画のみ。明度と大きさが逆転する間のクリック先や連打時の挙動は未確認。音による補助は評価外。

重ねた装飾が文字の前に残らないことを描画環境ごとに点検する。

### 根拠

- [設定ファイル Run 1](ja-jp-world/zenless_ja-jp-world_analysis_index.md#run-1) / [時系列](ja-jp-world/zenless_ja-jp-world_effect.md#run-1-item-1) / [元動画](ja-jp-world/assets/analysis-r01-recording.mp4)

- [設定ファイル Run 4](ja-jp-world/zenless_ja-jp-world_analysis_index.md#run-4) / [時系列](ja-jp-world/zenless_ja-jp-world_effect.md#run-4-item-1) / [元動画](ja-jp-world/assets/analysis-r04-recording.mp4)

## 反転する札では中間色でも文字を残す

![ニュース情報 フレーム174](ja-jp-news/assets/analysis-r04-frame-0174.png)

![映像資料 フレーム174](ja-jp-video/assets/analysis-r03-frame-0174.png)

![映像資料 フレーム210](ja-jp-video/assets/analysis-r03-frame-0210.png)

### 観測した特徴

両方の174フレーム目では二番目の地が灰色。ニュースの字は見えるが映像の分類名は判別しにくい。後者は210で黒い字が読める。

### 抽出した技法（解釈）

地と文字を同時に反転すると、中間で明度が接近することがある。始点と終点だけでは途中の読みやすさを判断できない。

### 応用方法

高い頻度で行き来する分類では、文字と地の切替時点をずらす案を比較し、中間色でも語形が残るか確認する。

### 適用上の注意

番号は各動画内の標本。入力から同じ時間後とは限らず、読みにくい状態の継続時間は未測定。

### 根拠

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
| genre | `"effect"` |
| title | `"ゼンレスゾーンゼロ — Effect"` |
| items | `[{"id":"chapter-first","name":"章の位置を先に確定し、人物と名前を順番に見せる","scope":"page","evidence":[{"page":"ja-jp-main","resource_id":"b8c5bc96-d413-424e-8b61-70eb919dd9d6","run_id":"0c58ecff-3e94-4000-a5c6-a56be0baf18c","path":"assets/analysis-r01-frame-0185.png","sha256":"5b5fef93f15bd80eaa8b6c35ef68e42e0e6668245b3b65a14bc7f32ba8200cb5"},{"page":"ja-jp-main","resource_id":"b8c5bc96-d413-424e-8b61-70eb919dd9d6","run_id":"0c58ecff-3e94-4000-a5c6-a56be0baf18c","path":"assets/analysis-r01-frame-0205.png","sha256":"cdba3b12821bac0d3bc6cadc54fd4ed903077c1ba40ed1a3d071f04711b4e6fb"},{"page":"ja-jp-main","resource_id":"b8c5bc96-d413-424e-8b61-70eb919dd9d6","run_id":"0c58ecff-3e94-4000-a5c6-a56be0baf18c","path":"assets/analysis-r01-frame-0230.png","sha256":"64bc363a9e9f8b8ffeb80bb97714e94e11e96a0c559738e3d535a69cc659f550"},{"page":"ja-jp-main","resource_id":"b8c5bc96-d413-424e-8b61-70eb919dd9d6","run_id":"0c58ecff-3e94-4000-a5c6-a56be0baf18c","path":"assets/analysis-r01-frame-0315.png","sha256":"321affc0dae4cf40c3a788dcaaf720b36cf95b034f968112edff7786fa7ddff2"},{"page":"ja-jp-main","resource_id":"b8c5bc96-d413-424e-8b61-70eb919dd9d6","run_id":"8c5f9cdc-5a93-4ad0-8a89-35652b233919","path":"assets/analysis-r04-frame-0196.png","sha256":"09e11ab6d1f7471c6bd924e481cb231e6e65132013a16e3296b2c8967844be92"},{"page":"ja-jp-main","resource_id":"b8c5bc96-d413-424e-8b61-70eb919dd9d6","run_id":"8c5f9cdc-5a93-4ad0-8a89-35652b233919","path":"assets/analysis-r04-frame-0394.png","sha256":"840301660469d50196dd81f47ec96f1993ae0dde2203ad83a672b90c8069b63d"}]},{"id":"preview-handover","name":"表紙の開示を閉じてから明度で次の主役を渡す","scope":"page","evidence":[{"page":"ja-jp-world","resource_id":"47bc1563-0848-4a79-b5e7-aff16e6ab8d7","run_id":"3ea16d63-cfa4-4a9e-9a36-81ebd367f946","path":"assets/analysis-r01-frame-0217.png","sha256":"5e83e5609c28ab2ae6278a00ccc0be36531881ead242b3379c95ff6f696ee876"},{"page":"ja-jp-world","resource_id":"47bc1563-0848-4a79-b5e7-aff16e6ab8d7","run_id":"3ea16d63-cfa4-4a9e-9a36-81ebd367f946","path":"assets/analysis-r01-frame-0285.png","sha256":"f1f3e99e05a531020331a0154c1dce2b059e74f42147652f1493acfefbea4939"},{"page":"ja-jp-world","resource_id":"47bc1563-0848-4a79-b5e7-aff16e6ab8d7","run_id":"3ea16d63-cfa4-4a9e-9a36-81ebd367f946","path":"assets/analysis-r01-frame-0390.png","sha256":"df01327b36628adee6a006f1aa4ae065cc74e3ddbf35c1e3d028dd40de675fce"},{"page":"ja-jp-world","resource_id":"47bc1563-0848-4a79-b5e7-aff16e6ab8d7","run_id":"3ea16d63-cfa4-4a9e-9a36-81ebd367f946","path":"assets/analysis-r01-frame-0415.png","sha256":"377abc2e90c03b18a1a57f94a0c026ba45ce51299fc9748fc27f43225dcbd57f"},{"page":"ja-jp-world","resource_id":"47bc1563-0848-4a79-b5e7-aff16e6ab8d7","run_id":"0af85230-68e4-4ab0-88ba-2cca0b5c152f","path":"assets/analysis-r04-frame-0366.png","sha256":"6710aa86c9f06187a27960b9a7347935fb30f96f5c1cb0f113835cff20bb7110"},{"page":"ja-jp-world","resource_id":"47bc1563-0848-4a79-b5e7-aff16e6ab8d7","run_id":"0af85230-68e4-4ab0-88ba-2cca0b5c152f","path":"assets/analysis-r04-frame-0493.png","sha256":"f331858ae04cb8d94f7606bdd8ea1ea4dcde4e12ec2c9dbf87e24bd8f335af34"}]},{"id":"tab-transition-legibility","name":"反転する札では中間色でも文字を残す","scope":"cross-page","evidence":[{"page":"ja-jp-news","resource_id":"ba9c2f75-be89-4a07-983d-15c9075c3045","run_id":"08ad6423-a5ae-4f83-88b9-e176381dba24","path":"assets/analysis-r04-frame-0174.png","sha256":"94cc295b98bb10982c1f33c5893225b6578c8fdf507708090377d879c4c2949d"},{"page":"ja-jp-video","resource_id":"485bef03-229e-40bf-8462-a0924ff97928","run_id":"373567a7-b1ff-417c-bc85-dbfd1409c549","path":"assets/analysis-r03-frame-0174.png","sha256":"a915f0b9d204e7415e2697efb8be9d76bef367ae98f28f125e5091a79d5ce74c"},{"page":"ja-jp-video","resource_id":"485bef03-229e-40bf-8462-a0924ff97928","run_id":"373567a7-b1ff-417c-bc85-dbfd1409c549","path":"assets/analysis-r03-frame-0210.png","sha256":"88322dec39ebddeba14360bf32a73dbb9ef9bc686a2345d87c4465d6f587b54f"}]}]` |

</details>
