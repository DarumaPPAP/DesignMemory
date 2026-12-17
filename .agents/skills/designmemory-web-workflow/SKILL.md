---
name: designmemory-web-workflow
description: Coordinate the complete DesignMemory Web workflow from an authorized public site through State Explorer, Discovery Log, user-approved Capture Plans, collection, Material Gate, registration, analysis and title-level design knowledge. Use for end-to-end website design research or a request to continue that workflow; use the existing specialist skills for standalone registration, capture, recording, analysis or distillation.
---

# Webデザイン調査・知識化の統括

統括のみを担当する。既存CLIと専門Skillを使い、保存構造、録画方式、承認の権限を変更しない。詳細契約は [Web Workflow](../../../docs/web-workflow.md)。

## 手順

1. 最新main、対象HEAD、未Merge PR、AGENTS.md、登録規約、Evidence規約を確認する。既存作業があれば同じ作業領域とPRを継続し、Hash・結果・承認の有効性を照合する。対象URL、端末（指定なしはPC/Mobile別）、探索許可範囲、予算、実行環境を確定する。保存権利の確認は正式取得・保存前の条件とし、権利が未確定でも公開ページの探索・未承認計画生成は進める。探索の許可と正式取得・保存の承認を混同しない。既存の計画や素材が適合する場合は再利用を検討する。
2. [State Explorer](../../../docs/state-explorer.md) で端末・originごとに許可されたURLを探索し、graph.json、design-discovery-log.md、capture-plan.jsonを生成する。通常描画の公開HTTPSリソースと同一originの初期自動遷移に個別承認を求めない。許可外の文書リンク・保護操作は範囲を拡大しない。未観測・不安定・保留候補を残し、観測結果を根拠に全対象計画と必須資料をレビューする。動画不要は理由と本人の判断を確認する。
3. 全対象計画のURL・端末・必須/任意・未探索範囲・録画要否・既存保存契約への適合を本人に示し、確定した計画の承認記録と全対象scopeを作業領域へ保存する。承認は実バイトSHA-256・revisionに紐付ける。Agentが承認者を代行・捏造しない。改訂・新規必須資料は再承認。承認待ちはWAITING_APPROVALとして終了し、未承認の正式取得に進まない。
4. [資料収集](../../../docs/material-collection.md) に従い、`tools/capture_execute.py` を計画単位で実行し、[静的取得Skill](../designmemory-web-capture/SKILL.md) で全PNG・状態・取得一式を確認する。自動化できない許可済み状態は正規UIで手動取得し、Trace・結果契約に記録する。録画は [録画Skill](../designmemory-web-record/SKILL.md) に従い、recording-handoff.jsonをLocal Codex / Windows / OBS WGCへ渡す。現在の環境に実録画手段がなければ必要な録画IDと引継ぎを返す。Chat/Workで録画しない。ZIP受領後は安全に展開し元動画・操作ログ・Hash・品質を照合する。実際に連続再生できないなら未確認のままにする。
5. 全対象scopeに `python tools/material_gate.py <scope.json>` を実行する。READY_TO_ANALYZE以外は正式登録・新規分析・知識化へ進まない。必須不足、権利、保存契約、画面状態、未承認変更を理由別に報告し、既存作業を保全して収集・計画改訂へ戻る。任意不足は区別する。Gateの出力は実資料確認の代替ではない。
6. [登録Skill](../designmemory-register-web/SKILL.md) でGateを通過した各静的Manifestと元PNGを既存CLIでdry-run/applyする。登録先URL・端末・元画像HashをGateの結果と照合。登録対象の範囲・所属・公開許可が確認できない場合は停止する。次に [分析Skill](../designmemory-web-analyze/SKILL.md) で実素材を開き、Macro/Meso/Micro、必要な動的観測を既存Run形式へ記録する。analyze.py appendには同じ `--material-scope` を指定しdry-run/applyする。全対象の必要な分析を確認した後、[知識統合Skill](../designmemory-web-distill/SKILL.md) で既存4ジャンルの再利用可能な技法を整理する。既存Run・Metadata・元画像・本人評価を保持する。
7. 登録・分析Validator、実画像・動画・派生資料、根拠リンク、既存Run・差分を確認する。統括作業中は専門Skillの個別PR提出を最終PRにまとめ、登録・分析・知識化を一つのReview対象として提示する。通常の単独SkillのPR運用は変えない。実験は正式Libraryに入れずEvidence規約に従う。Mergeは別途本人承認。検証不能・未完了・失敗を完了と報告しない。

## 再開・停止

- 作業領域の計画・承認・Graph・Trace・元資料を正本とし、進捗だけを理由に作業を最初からやり直さない。Gateは再計算する。収集不足時は不足したcapture_set_id・recording task IDを特定する。
- ユーザーの要求が登録だけの場合は登録Skillの既存契約を使用する。既存Runの参照だけなら新規資料収集を強制しない。
- 完了は全対象の必須素材、正式Run、必要な技法整理、Validator、実物レビューが揃った場合のみ。外部実サイトの網羅、録画や意味判断の自動化は保証しない。
