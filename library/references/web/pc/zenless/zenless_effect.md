# ゼンレスゾーンゼロ — Effect

[サイト一覧](zenless_index.md) / PC 日本語版の各項目に示す画面に限定。録画の番号は映像内のフレームで、操作時計との同期や音声は評価対象外。

## 章の位置を先に確定し、人物と名前を順番に見せる

![Home 185](ja-jp-main/assets/analysis-r01-frame-0185.png)

![Home 205](ja-jp-main/assets/analysis-r01-frame-0205.png)

![Home 230](ja-jp-main/assets/analysis-r01-frame-0230.png)

![Home 315](ja-jp-main/assets/analysis-r01-frame-0315.png)

### 観測した特徴

185フレームで車が残る間に右端は02を示す。205で人物、230で右端に名前の一部、315では二行の名前全体が見える。

### 抽出した技法（解釈）

章番号を先に読める状態にすると、異なる距離を動く像と文字に共通の行き先を示せる。

### 応用方法

章送りのある作品集で章の印、主役、説明の順に静止位置を決める。早送りや動きの軽減時は最終位置だけでも読めるようにする。

### 適用上の注意

01から02への移動のみ。初回ロードとは異なる。合成全長画像から時間や固定表示の回数を推定しない。

### 根拠

- [Homeの操作動画（2026-12-17）](ja-jp-main/zenless_ja-jp-main_analysis_index.md#run-1) / [時系列](ja-jp-main/zenless_ja-jp-main_effect.md#run-1-item-1) / [元動画](ja-jp-main/assets/analysis-r01-recording.mp4)

## 表紙の開示を閉じてから明度で次の主役を渡す

![設定ファイル 217](ja-jp-world/assets/analysis-r01-frame-0217.png)

![設定ファイル 285](ja-jp-world/assets/analysis-r01-frame-0285.png)

![設定ファイル 390](ja-jp-world/assets/analysis-r01-frame-0390.png)

![設定ファイル 415](ja-jp-world/assets/analysis-r01-frame-0415.png)

### 観測した特徴

217ではカセットの黄緑ラベルがのぞき、285では細くなる。390で大きな旧表紙は暗く、右の小さい表紙は既に明るい。415で新表紙が中央に近づく。

### 抽出した技法（解釈）

一枚の内部を見せる変化と、選択対象を変える移動を分ける。移動中は明度を手掛かりに次の対象を追える。

### 応用方法

アルバム選択で試し見を閉じ、次の題字を明るくしてから拡大する。中間状態でどちらの題字を読めるかを確認する。

### 適用上の注意

一方向の録画のみ。明度と大きさが逆転する間のクリック先や連打時の挙動は未確認。音による補助は評価外。

### 根拠

- [設定ファイルの操作動画（2026-12-17）](ja-jp-world/zenless_ja-jp-world_analysis_index.md#run-1) / [時系列](ja-jp-world/zenless_ja-jp-world_effect.md#run-1-item-1) / [元動画](ja-jp-world/assets/analysis-r01-recording.mp4)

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
| items | `[{"id":"chapter-first","name":"章の位置を先に確定し、人物と名前を順番に見せる","scope":"page","evidence":[{"page":"ja-jp-main","resource_id":"b8c5bc96-d413-424e-8b61-70eb919dd9d6","run_id":"0c58ecff-3e94-4000-a5c6-a56be0baf18c","path":"assets/analysis-r01-frame-0185.png","sha256":"5b5fef93f15bd80eaa8b6c35ef68e42e0e6668245b3b65a14bc7f32ba8200cb5"},{"page":"ja-jp-main","resource_id":"b8c5bc96-d413-424e-8b61-70eb919dd9d6","run_id":"0c58ecff-3e94-4000-a5c6-a56be0baf18c","path":"assets/analysis-r01-frame-0205.png","sha256":"cdba3b12821bac0d3bc6cadc54fd4ed903077c1ba40ed1a3d071f04711b4e6fb"},{"page":"ja-jp-main","resource_id":"b8c5bc96-d413-424e-8b61-70eb919dd9d6","run_id":"0c58ecff-3e94-4000-a5c6-a56be0baf18c","path":"assets/analysis-r01-frame-0230.png","sha256":"64bc363a9e9f8b8ffeb80bb97714e94e11e96a0c559738e3d535a69cc659f550"},{"page":"ja-jp-main","resource_id":"b8c5bc96-d413-424e-8b61-70eb919dd9d6","run_id":"0c58ecff-3e94-4000-a5c6-a56be0baf18c","path":"assets/analysis-r01-frame-0315.png","sha256":"321affc0dae4cf40c3a788dcaaf720b36cf95b034f968112edff7786fa7ddff2"}]},{"id":"preview-handover","name":"表紙の開示を閉じてから明度で次の主役を渡す","scope":"page","evidence":[{"page":"ja-jp-world","resource_id":"47bc1563-0848-4a79-b5e7-aff16e6ab8d7","run_id":"3ea16d63-cfa4-4a9e-9a36-81ebd367f946","path":"assets/analysis-r01-frame-0217.png","sha256":"5e83e5609c28ab2ae6278a00ccc0be36531881ead242b3379c95ff6f696ee876"},{"page":"ja-jp-world","resource_id":"47bc1563-0848-4a79-b5e7-aff16e6ab8d7","run_id":"3ea16d63-cfa4-4a9e-9a36-81ebd367f946","path":"assets/analysis-r01-frame-0285.png","sha256":"f1f3e99e05a531020331a0154c1dce2b059e74f42147652f1493acfefbea4939"},{"page":"ja-jp-world","resource_id":"47bc1563-0848-4a79-b5e7-aff16e6ab8d7","run_id":"3ea16d63-cfa4-4a9e-9a36-81ebd367f946","path":"assets/analysis-r01-frame-0390.png","sha256":"df01327b36628adee6a006f1aa4ae065cc74e3ddbf35c1e3d028dd40de675fce"},{"page":"ja-jp-world","resource_id":"47bc1563-0848-4a79-b5e7-aff16e6ab8d7","run_id":"3ea16d63-cfa4-4a9e-9a36-81ebd367f946","path":"assets/analysis-r01-frame-0415.png","sha256":"377abc2e90c03b18a1a57f94a0c026ba45ce51299fc9748fc27f43225dcbd57f"}]}]` |

</details>
