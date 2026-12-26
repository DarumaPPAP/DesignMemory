# Effect — ゼンレスゾーンゼロ — ホーム：デザイン分析

[ページ概要](zenless_ja-jp-main.md) / [デザイン分析一覧](zenless_ja-jp-main_analysis_index.md)

## 概要

![章番号を先に見せてから人物と名前を入れる](assets/analysis-r01-frame-0315.png)

右の名前が二行で収まり、人物と候補列がともに見える。

| 分析対象 | 観測資料 |
|---|---|
| [章番号を先に見せてから人物と名前を入れる](#run-1-item-1) | [操作動画（2026-12-17）](zenless_ja-jp-main_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 章番号を先に見せてから人物と名前を入れる

[分析の根拠と確認範囲](zenless_ja-jp-main_analysis_index.md#run-1)

[元動画](assets/analysis-r01-recording.mp4) · desktop · 5733 ms

連続再生確認済み。

遷移元URL：https://zenless.hoyoverse.com/ja-jp/main

録画終了時URL：https://zenless.hoyoverse.com/ja-jp/main

### 発火条件・操作記録

未記録。因果関係は断定しない。

### 時系列観測（動画先頭フレーム基準）

観測区間：2000–5250 ms（差 3250 ms。実装Durationではない）

#### 2000 ms / frame 120

![章番号を先に見せてから人物と名前を入れる](assets/analysis-r01-frame-0120.png)

車の前景と配信先の列。右の現在位置は01。

#### 2833 ms / frame 170

![章番号を先に見せてから人物と名前を入れる](assets/analysis-r01-frame-0170.png)

車と配信先はまだ同じ構図。

#### 3083 ms / frame 185

![章番号を先に見せてから人物と名前を入れる](assets/analysis-r01-frame-0185.png)

上端に車の一部が残る。右端は02、黄緑の面に候補列と詳細ボタンが見える。

#### 3417 ms / frame 205

![章番号を先に見せてから人物と名前を入れる](assets/analysis-r01-frame-0205.png)

左に02、白い帯の中央から右に人物。名前の黒い文字はまだ見えない。

#### 3833 ms / frame 230

![章番号を先に見せてから人物と名前を入れる](assets/analysis-r01-frame-0230.png)

人物が左へ寄り、右端で名前の一部が切れている。

#### 5250 ms / frame 315

![章番号を先に見せてから人物と名前を入れる](assets/analysis-r01-frame-0315.png)

右の名前が二行で収まり、人物と候補列がともに見える。

### 解釈（仮説）

場面の手掛かりが先に置かれるので、人物の移入中にも到着先を識別できる。右に残す余白が後続の文字を受ける。

### 応用方法

章移動では番号と操作列の置き場を先に確保する。主役が左へ寄って空けた領域で固有名を読ませる。フレーム185と315の両方で移動先を判別できるか確認する。

### 適用上の注意

長い名前は最終状態の折返しを先に決める。途中の切れた文字を唯一の手掛かりにせず、動きを減らす場合は最終配置を直接示す。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"b8c5bc96-d413-424e-8b61-70eb919dd9d6"` |
| genre | `"effect"` |
| title | `"Effect — ゼンレスゾーンゼロ — ホーム：デザイン分析"` |
| run_ids | `["0c58ecff-3e94-4000-a5c6-a56be0baf18c"]` |

</details>
