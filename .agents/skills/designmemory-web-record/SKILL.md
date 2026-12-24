---
name: designmemory-web-record
description: Record real-time motion on public DesignMemory websites using OBS Studio Windows Graphics Capture on a local Codex Windows environment, then verify original video and hand off a ZIP of evidence. Use for planned hover, scrolling, loading, transitions and UI animation recording; not static screenshots, planning, registration or design analysis.
compatibility: Local Codex on Windows with OBS Studio WGC, a dedicated Chrome context, Playwright and FFmpeg/ffprobe. OBS WebSocket is optional for recording control.
---

# Web動的資料録画 — Local Codex限定

録画だけを担当する。OBS WGCを正式な新規録画方式とし、Cloud/Chat、Linux RunnerのX11、フレーム生成・補間による代替は禁止。既存の適切な元録画は条件・品質を確認して再利用する。[承認済み計画の録画引継ぎ](../../../docs/material-collection.md) のrecording-handoff.jsonを使用する。汎用録画CLI、ZIP自動取込は未実装。計画Schemaは [Capture Plan v1](../../../docs/capture-plan.md) を参照。

## 手順

1. 対象HEAD・AGENTS.md・docs/dynamic-analysis.md、許可された公開URL、対象端末、操作シナリオ、開始/終了状態、既存の収集計画を確認。計画がある場合は`capture-plan.json`の実SHA-256を`approval.json`および`recording-handoff.json`の`plan_sha256`と照合し、計画ID・revisionの一致と現実行結果の`recording_handoff: true`を確認する。不一致・未確認・BLOCKED時は旧引継ぎを使用しない。計画なしの場合は指定された有限の録画対象を明確にし、未確定の計画を創作しない。
2. [OBS WGC実行・品質確認](references/obs-wgc.md) に従い、Local Codex上の実環境を確認し、Chrome専用ウィンドウを録画する。元MP4（無加工）と実操作ログを生成する。正式録画に重い探索計測を混在させない。品質不足・構図不一致・比較検証時のみ[録画品質の診断・比較](references/quality-diagnostics.md)を読む。
3. 全クリップをprobe・デコードし、PTS、実効FPS、欠落/重複、構図、操作前〜反応〜終了の収録範囲、実際の連続再生を確認する。未確認・不適合はBLOCKEDまたは再取得。動画を実際に再生できないAgentは人間の確認を得るまで連続再生GateをPASSとしない。
4. [受け渡し手順](references/handoff.md) に従い、成果物ZIPを作る。録画を登録・分析済みと扱わない。取得済み素材の再利用と不足を区別して返す。

## 禁止

新しい演出やVariantを観測した場合は[発見記録](../../../docs/design-discovery.md)へ事実・条件・証跡参照を引き継ぐ。正式分析はせず、必要な追加録画は依頼範囲内で計画改訂・確定記録更新後に実行する。個別承認や権利者への問い合わせは不要とし、適用される禁止・利用制限は[登録規約](../../../docs/library-structure.md)に従う。


- 本人のPCで動作していない環境をLocal Codexと偽ること。WGC/Encoder未確認を採用済みとすること。
- 本人の個人情報、アカウント情報、他アプリ、ブラウザ枠・通知の収録。認証回避、DOM/CSS変更、仮想時間、事後Crop/速度変更/補間による品質の偽装。
- 正式分析・libraryへの書込・PR作成・Merge。比較用の素材を許可なく正式Libraryへ複製すること。
- 許可なしの恒久的な依存導入・予算拡張。環境不足時はBLOCKED。