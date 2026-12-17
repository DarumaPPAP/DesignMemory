# Capture Plan — 書式見本（Agent運用）

[テンプレート一覧](readme.md) / [Discovery運用規約](../docs/design-discovery.md)

> 人間向けの収集計画のMarkdown例。正式な機械検証用JSONは [Capture Plan v1](../docs/capture-plan.md) と [JSON例](capture-plan-template.json) を参照。Markdown自体はManifestではない。以下は合成例。ユーザーが実際の計画を確定するまではDRAFT。

## 計画と承認

| 項目 | 記録例 |
|---|---|
| Plan ID / revision | example-plan / 1 |
| Status | DRAFT |
| 対象URL・端末 | https://example.invalid/ / pc |
| 許可操作・範囲 | 公開Homeの通常UI、再訪 |
| Discovery Log | design-discovery-log.md（作業領域の記録を参照） |
| 承認記録・計画参照/Hash | 未承認 |

## 収集タスク

| Task ID | 必須/任意 | 対象・目的 | 資料種別 | Capture Set ID | Discovery ID |
|---|---|---|---|---|---|
| home-full | 必須候補 | Home通常画面・全体構成 | full_page | home-normal | — |
| home-detail | 必須候補 | Home通常画面・個別要素 | detail | home-normal | — |
| task-variant | 必須候補 | フッターの観測済み表示差（合成例：Variant A） | variant_image | footer-variant | discovery-001 |

各実タスクに対象URL・Device・領域・状態/Variant・前提条件・Locator/操作経路・開始/終了条件・取得すべきEvidence・品質条件を記録する。同一取得一式の静的タスクには同じcapture_set_idを指定し、取得条件を一致させる。recordingとobservationはnullとする。録画はLocal Codex / OBS WGCのみ。静止画のみとする場合は動画が不要な理由と取得前の確定記録を記録する。予想したVariantが取得できない場合は未取得として扱い、実観測にないVariantを創作しない。

## 候補のDisposition

| Discovery ID | 判定 | 理由 | 対応Task |
|---|---|---|---|
| discovery-001 | 採用候補 | 再訪差を比較する価値があるという仮説 | task-variant |

保留・不採用・重複・範囲外も理由と対応を記録する。新規発見時は既存確定計画への影響、改訂理由・確定記録・不足資料を明示する。

## Material Gate（収集後）

| Task ID | 実ファイル / SHA-256 | URL・端末・状態・品質確認 | 判定 |
|---|---|---|---|
| home-full | 未取得 | 未確認 | BLOCKED |
| home-detail | 未取得 | 未確認 | BLOCKED |
| task-variant | 未取得 | 未確認 | BLOCKED |

必須タスクの全資料と品質確認が揃った場合のみREADY_TO_ANALYZE。既存role/Runで扱えない資料は偽装登録しない。発見記録・診断Screenshot・計画承認だけで正式分析を開始しない。
