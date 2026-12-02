# サイト名 — ページ名：デザイン分析 — Effect

[分析Index](example_home_analysis_index.md) / [登録資料](example_home.md)

以下は構造例。実データではない。

## Run 1

### 画面切り替え時の演出

[元動画](assets/analysis-r01-recording.mp4) · 対象端末 · 実録画長

連続再生の確認状態。

**操作・開始条件（記録）**：実操作時刻、操作対象、根拠。

**時系列観測（動画先頭フレーム基準）**

観測区間：実測した開始・終了フレーム。

**開始フレームの実時刻 / frame 番号**

![開始状態](assets/analysis-r01-frame-0000.png)

実際に見える状態。

**終了フレームの実時刻 / frame 番号**

![終了状態](assets/analysis-r01-frame-0010.png)

実際に見える変化。

**音声の観測（試聴記録）**：試聴区間・実際に聞いた内容（試聴時のみ）。

**解釈（仮説）**：演出が状態変化を伝える方法。

**応用方法**：別画面の演出順序、重ね方。

**適用上の注意**：時間区間は実装Durationではない。

**Run共通の制約**

- 未観測・未試聴の範囲。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `null` |
| genre | `"effect"` |
| title | `"サイト名 — ページ名：デザイン分析 — Effect"` |
| run_ids | `[]` |

</details>
