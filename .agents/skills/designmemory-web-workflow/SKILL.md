---
name: designmemory-web-workflow
description: Coordinate the complete DesignMemory Web workflow from an authorized public site through State Explorer, Discovery Log, user-approved Capture Plans, collection, Material Gate, registration, analysis and title-level design knowledge. Use for end-to-end website design research or a request to continue that workflow; use the existing specialist skills for standalone registration, capture, recording, analysis or distillation.
---

# Webデザイン調査・知識化の統括

統括のみを担当する。既存CLIと専門Skillを使い、保存構造、録画方式、承認の権限を変更しない。詳細契約は [Web Workflow](../../../docs/web-workflow.md)。

## 手順

1. 最新main、対象HEAD、未Merge PR、AGENTS.md、登録規約、Evidence規約を確認する。既存作業があれば同じ作業領域とPRを継続し、Hash・結果・承認の有効性を照合する。対象URL、端末（指定なしはPC/Mobile別）、探索許可範囲、予算、実行環境を確定する。[素材利用規約](../../../docs/library-structure.md)に従い適用される禁止・制限を確認する。公開サイトの通常取得・非公開登録の依頼はその範囲の実行委任とする。個別許諾の記載がないことだけで停止せず、権利者・公式窓口への問い合わせを行わない。禁止・制約に該当する行為のみ除外し、他の作業を継続する。既存の計画や素材が適合する場合は再利用を検討する。
2. [State Explorer](../../../docs/state-explorer.md) で端末・originごとに許可されたURLを探索し、graph.json、design-discovery-log.md、capture-plan.jsonを生成する。通常描画の公開HTTPSリソースと同一originの初期自動遷移に個別承認を求めない。許可外の文書リンク・保護操作は範囲を拡大しない。未観測・不安定・保留候補を残し、観測結果を根拠に全対象計画と必須資料をレビューする。デザイン研究上の価値・重複・録画要否をAgentが判断し、動画不要の理由を記録する。
   scroll / swipe を含む録画は[スクロールを含む録画の確定](../../../docs/capture-plan.md#スクロールを含む録画の確定)に従い、予備観測で操作量と停止構図を決める。探索時の入力をそのまま正式な撮影指示とみなさない。

3. 全対象計画のURL・端末・必須/任意・未探索範囲・録画要否・保存契約をレビューする。[計画の確定契約](../../../docs/capture-plan.md)に従い、依頼範囲内ならAgentが確定し、approval_basis=delegated_request、実際のAgent名・元依頼参照・実バイトSHA-256をapproval.json（revisionも記録）と全対象scopeに記録して収集へ進む。範囲内の改訂も同様。本人の個別承認を捏造しない。ユーザーが事前レビューを明示した場合や重要な範囲拡大等に限りWAITING_APPROVALとし、該当範囲の承認を待つ。他の実行可能な作業は継続する。
4. [資料収集](../../../docs/material-collection.md) に従い、`tools/capture_execute.py` を計画単位で実行し、[静的取得Skill](../designmemory-web-capture/SKILL.md) で全PNG・状態・取得一式を確認する。自動化できない許可済み状態は正規UIで手動取得し、Trace・結果契約に記録する。録画は [録画Skill](../designmemory-web-record/SKILL.md) に従い、recording-handoff.jsonをLocal Codex / Windows / OBS WGCへ渡す。現在の環境に実録画手段がなければ必要な録画IDと引継ぎを返す。Chat/Workで録画しない。ZIP受領後は安全に展開し元動画・操作ログ・Hash・品質を照合する。実際に連続再生できないなら未確認のままにする。
5. 全対象scopeに `python tools/material_gate.py <scope.json>` を実行する。READY_TO_ANALYZE以外は正式登録・新規分析・知識化へ進まない。必須不足、権利、保存契約、画面状態、未承認変更を理由別に報告し、既存作業を保全して収集・計画改訂へ戻る。任意不足は区別する。Gateの出力は実資料確認の代替ではない。
6. [登録Skill](../designmemory-register-web/SKILL.md) でGateを通過した各静的Manifestと元PNGを既存CLIでdry-run/applyする。登録先URL・端末・元画像HashをGateの結果と照合。登録対象の範囲・所属・適用される保存制限を確認する。非公開Libraryへの登録と公開・再配布は区別し、禁止や不適合のある素材は偽装登録しない。次に [分析Skill](../designmemory-web-analyze/SKILL.md) で実素材を開き、Macro/Meso/Micro、必要な動的観測を既存Run形式へ記録する。analyze.py appendには同じ `--material-scope` を指定しdry-run/applyする。全対象の必要な分析を確認した後、[知識統合Skill](../designmemory-web-distill/SKILL.md) で既存4ジャンルの再利用可能な技法を整理する。既存Run・Metadata・元画像・本人評価を保持する。
7. 登録・分析Validator、実画像・動画・派生資料、根拠リンク、既存Run・差分を確認する。統括作業中は専門Skillの個別PR提出を最終PRにまとめ、登録・分析・知識化を一つのReview対象として提示する。通常の単独SkillのPR運用は変えない。実験は正式Libraryに入れずEvidence規約に従う。Mergeは別途本人承認。検証不能・未完了・失敗を完了と報告しない。

## 再開・停止

- 作業領域の計画・承認・Graph・Trace・元資料を正本とし、進捗だけを理由に作業を最初からやり直さない。Gateは再計算する。収集不足時は不足したcapture_set_id・recording task IDを特定する。
- ユーザーの要求が登録だけの場合は登録Skillの既存契約を使用する。既存Runの参照だけなら新規資料収集を強制しない。
- 完了は全対象の必須素材、正式Run、必要な技法整理、Validator、実物レビューが揃った場合のみ。外部実サイトの網羅、録画や意味判断の自動化は保証しない。
