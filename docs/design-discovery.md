# Web探索時のデザイン発見記録

[説明書の目次](docs_index.md) / [Discovery Logのひな形](../templates/design-discovery-log.md) / [Capture Planのひな形](../templates/capture-plan-template.md)

## 目的・適用範囲

探索中に遭遇した予期しない状態差、動的表示、操作反応を単なるエラーやノイズとして消さず、再利用可能なデザインアイデアの候補として残す。探索上の不具合とデザイン発見は独立した判定であり、両方に該当できる。例外が意図的な仕様であると自動認定しない。

本章は人間・Agentによる運用契約。[State Explorer](state-explorer.md) による公開Web探索、Discovery Logと未承認Capture Planの候補生成、および [Capture Plan v1](capture-plan.md) のSchema・オフラインValidatorを実装する。[計画実行・Material Gate](material-collection.md) を通して実素材を照合する。自動知識化は未実装。既存の探索・取得・分析の品質条件を変更しない。

## Workflow

```mermaid
flowchart TD
  A[公開URL・対象端末・許可範囲] --> B[探索・観測・Evidence保持]
  B --> C[予期しない事象の記録]
  C --> D[Engineering Issue判定]
  C --> E[Design Discovery候補判定]
  D --> F[診断・再現・技術改善]
  E --> G[Capture Plan候補へ対応付け]
  G --> H[依頼範囲内で計画確定]
  H --> I[静的取得・Local Codex録画]
  I --> J{Material Gate}
  J -->|不足| K[追加取得・計画改訂確定]
  K --> I
  J -->|全必須PASS| L[正式登録・分析]
  L --> M[既存4ジャンルの知識統合]
  F --> B
```

Engineering IssueとDesign Discoveryは並行して追跡する。Graph上で同一の操作状態として扱う場合も、観測したVisual Variantと根拠を失わない。再現失敗を成功に変更せず、取得不能と価値の有無を混同しない。

## Discovery Log（探索作業成果物）

- 作業領域 `.cache/web-workflow/<job-id>/design-discovery-log.md` にひな形をコピーして作成。PC/Mobile・URL・観測状態を明示し、同一端末内で安定したdiscovery IDを付ける。別端末の観測は別記録として相互参照する。
- 事象、観測条件、確認済み差分、根拠ID/相対ファイル参照/取得時刻/実Hash、確認できなかった範囲を保存。複数回観測は各試行を区別する。原本の改変・重複コピー・秘密情報の記録は禁止。
- Engineering判定（issue / no_issue / undetermined）とDiscovery判定（candidate / not_candidate / undetermined）は独立。理由と未確認事項を付ける。推定されたデザイン価値・応用アイデアは仮説であり、作者意図・本人の好み・正式分析と分離する。
- 変動領域が探索の状態比較から正規化されても、観測されたVariantを捨てない。Graphの同一性は分析上の同一性を意味しない。未観測のパターン数・確率・トリガーは断定しない。再訪差だけでランダム選出を断定しない。
- 代表的な候補をCapture Planへ対応付け、採用 / 保留 / 範囲外 / 重複 / 不採用を理由付きで記録。既存候補を黙って消さない。技術的失敗しか確認できなければ観測不足として追加調査の候補にする。
- Discovery Logは未確定の作業記録であり、Libraryの登録資産・分析Run・知識Indexではない。必要な根拠は許可された作業領域・検証Artifactに保持し、期限付きArtifactを永続的根拠とみなさない。正式資料に移るまで原本参照とHashを保持する。PoCの知見は開発メモ・PRに記録できるが、正式なデザイン知識と混同しない。

## Capture Planへの反映

[Capture Planのひな形](../templates/capture-plan-template.md) は人間向けMarkdown例。正式な機械検証用のデータ契約は [Capture Plan v1](capture-plan.md) とし、[収集CLI](material-collection.md) を利用する。

事象ごとに資料の目的を選ぶ。静的なVariant差は比較可能な同一端末・同一領域のPNG、時間依存や切替・操作反応は開始前から終了後の連続録画、発生条件不明なら再訪・操作条件の観測を計画する。実際に観測できたVariantと未確認Variantを分ける。探索時点で必須資料数を恣意的な一律件数で制限せず、目的・実測・許可範囲に従う。

候補のDispositionを記録し、必須/任意、状態・Variant、取得条件・品質条件、Discovery IDをタスクへ紐付ける。[計画の確定契約](capture-plan.md)に従い、依頼範囲内でAgentが計画を確定する。確定後に新しい事象が見つかった場合は影響を記録し、直前版・改訂理由・新しい確定記録を保持して計画を改訂する。必須資料に影響する場合は分析をBLOCKEDとする。未知の発生確率に対して全Variantの網羅を約束しない。

## 正式分析・知識化

[Material Gate](../.agents/skills/designmemory-web-analyze/references/material-gate.md) を必ず通過する。Discovery Logだけでは正式分析・Distillを開始できない。既存role/Manifest/Runに表現できない状態は一時素材として保持し、偽のroleを付与せず正式取込をBLOCKEDとする。

実素材を観測した後、既存のLayout / UI / Effect / Visual Designの主ジャンル1つに具体的な要素・技法として記録する。独立した「例外」ジャンルやDiscoveryフォルダをLibraryへ追加しない。観測事実・解釈・応用・制約・根拠の既存書式を維持し、必要に応じて比較したVariantと条件、未確認事項を記載する。関連するDiscovery IDは追跡補助であり、実Run・素材Hashの代替ではない。Distillでは同じ技法の重複保存を避け、Variantと発生条件を適用上の注意として統合する。

## 判定例（PoCから得た候補）

学園アイドルマスターのフッターのキャラクター詳細リンクが再訪時に変化した事象は、State再現性の技術課題と、コンテンツに変化を付けるデザインアイデア候補の両方に分類できる。実画像を比較していない段階では、キャラクターの実際の見た目・選出アルゴリズム・出現確率・作者意図は未確認。既存の正規化は探索のためのもので、デザイン上の差異を消す理由にはしない。

根拠・経緯は[検証PR #64](https://github.com/DarumaPPAP/DesignMemory/pull/64)と[開発メモ](development-notes.md)を参照する。これは候補の扱いの例であり、分析済みのLibrary資料ではない。
