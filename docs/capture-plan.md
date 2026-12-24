# Capture Plan v1

[説明書](docs_index.md) / [Discovery運用](design-discovery.md) / [JSON例](../templates/capture-plan-template.json)

## 責務

State Explorerの観測と正式取得の間に、有限の確定計画を置く。探索結果・操作成功・計画承認・素材品質・正式分析を別の判定にする。SchemaとオフラインValidator、および [State Explorer](state-explorer.md) からの未承認計画候補生成を扱う。[収集・Material Gate](material-collection.md) は承認済み計画の実行・実素材照合を扱う。[統括Workflow](web-workflow.md) が全工程を接続する。実運用検証は [検証手順](web-workflow-validation.md) を参照。

```mermaid
flowchart LR
  A[Discovery Log / Graph] --> B[Capture Plan JSON]
  B --> C[Schema / semantic validation]
  C --> D[Request-scoped decision bound to SHA-256]
  D --> E[Capture / Record]
  E --> F[Material Gate]
  F --> G[Registration / Analysis]
```

## データ契約

- [Plan Schema](../schemas/capture-plan.schema.json) は JSON Schema Draft 2020-12。schema_version 1、未知項目・未知version・重複JSON keyは拒否する。Planは1 origin・1 device・1 viewport、複数の明示URLを持つ。PC/Mobile・別Viewportは別計画で管理し、利用者が指定した対象計画全体の完了判定は後続Gateで行う。URLのquery/fragmentは保持し、許可URLを完全一致で検査する。実ネットワーク許可の代替ではない。
- tasksは一つの収集目的・資料種別につき一件。full_page、detail、variant_image、recording、observationを区別する。静的タスク（full_page、detail、variant_image）はcapture_set_idで同一取得一式を指定する。同じIDのタスクは入口・目的URL、state、variant、前提、操作列が一致すること。regionや品質条件は個別に指定できる。短いページや単独の詳細は一件の取得一式でもよいが、既存のFull Page First・Detailの品質条件は省略できない。variant_imageはvariantの記録必須。recordingとobservationのcapture_set_idはnull。実際に同一取得一式であるかは後続Material Gateが実資料を照合する。詳細画像の枚数は固定しない。observationは追加調査であり単独で必須素材を満たさない。required=falseは任意。必須録画がない計画はstatic_only_reasonを必須とし、取得前の計画レビューで必要性を判断する。recordingはLocal Codex / Windows / OBS WGC限定。録画と実操作ログ・連続再生など既存品質条件を省略できない。
- taskは入口・目的URL、region、state、variant、前提、順序付き操作列、開始/終了条件、品質条件、replay状態、制約を持つ。stepsは通常操作を記述する宣言的契約であり、locatorは再解決するための記述（実行可能なコードではない）。expected_stateとURLは期待結果で、実測と区別する。timeout_msは計画された各操作の上限。待機やスクロールの具体条件はtargetとexpected_stateに記述する。任意JS、強制操作、認証回避を許可しない。実行器でactionability、identity、前後状態、通信範囲を再検証する。未確認・失敗経路は成功と扱わない。
- evidenceは観測原本のsource参照、SHA-256、JSON Pointer、観測日時を保持する。GraphのRun ID・固定HEAD・相対パス等はsourceに記録する。discoveryは安定ID、根拠参照、採用・保留・範囲外・重複・不採用の判定理由、task対応を持つ。採用時の対応は双方向で整合させる。重複は別の非重複候補を参照する。Variantや未探索範囲を捨てない。
- 未探索範囲はunexplored、個別の制約・再現失敗はlimitationsとreplayで保持する。探索候補の全件転記・原本SHA・JSON Pointerの実在・証拠の内容はこのValidatorが保証しない。人間/Agentが原本に照合する。GraphのState ID、Edge、Motionなどは根拠参照およびtaskの条件として引き継ぐ。ExplorerのPoCコードには依存しない。

## スクロールを含む録画の確定

recording の steps に scroll / swipe がある場合、Graph の入力は探索の根拠として保持する。確定前に同じ端末・Viewport の別コンテキストで短い通常入力を試し、慣性・スナップ・固定UIを含む停止後の構図を確認する。観察対象に合わせて次を具体化する。

- start_condition に操作前の構図、各 target に入力対象・方向・試行で選んだ距離や速度、expected_state に操作後の目印を書く。Graph の状態Hashを照合する場合はその値を維持し、目印は quality_conditions に記載する。
- end_condition に停止後も見えるべき対象と位置、quality_conditions に途中で通過しては困る対象や必要な静止状態を書く。例として「固定ヘッダーが縮み、最初のカード全体がその下に残る」。探索時の距離を自動採用せず、共通の距離上限を設けない。
- 生成直後の target の未調整表記（探索操作を含む）、end_condition の未調整文、または旧版の共通終了文のいずれかのままでは、必須録画は確定記録との照合に失敗する。任意録画は未調整の間は引継ぎ対象外。自由記述の妥当性は確定者が予備観測と照合する。確定済み計画の変更は改訂手順に従う。

## 承認・改訂

実計画の正本は作業領域 `.cache/web-workflow/<job-id>/` のJSONファイル。登録MetadataやLibraryには保存しない。計画IDは資産UUIDと別物。初版はrevision=1、previous_plan_sha256=null。改訂は同じplan_id・device・viewport・origin、revisionを1増加し、直前版の実バイト列SHA-256を設定する。直前版を保存し、revision_reasonとchanged_tasksに全追加・削除・変更タスクのIDと理由を記録する。Validatorは直前版との差分とID集合を照合し、黙示的な削除や必須フラグ変更を拒否する。変更の影響と妥当性は確定者が確認する。初版はrevision_reason=null、changed_tasks=[]。以前のDiscovery IDと根拠参照は維持しDispositionを更新する。既存Evidence IDの内容は変更・削除せず、追加観測は新IDで保持する。別端末・別Viewport・別originの計画は新IDとする。tasks配列の順序は実行順ではなく、steps配列のみ順序付きとする。

公開Webの調査・取得・非公開登録の依頼は、指定範囲内の通常閲覧・静止画・必要な録画・補足観測・計画改訂の実行委任とする。Agentがデザイン研究上の価値、必須/任意、重複、未確認候補、録画要否、利用制限をレビューして確定し、個別の撮影・計画承認を求めず実行する。本人が事前承認を明示指定した場合、重要な範囲拡大、保護操作、追加費用、公開/共有拡大は別途承認を要する。利用条件は[登録規約](library-structure.md)に従う。

確定記録は既存の [approval.json](../schemas/capture-plan-approval.schema.json) を使用する。plan_id、revision、plan_sha256、approved_by、approved_at、approval_referenceを維持する。委任時はapproval_basis=`delegated_request`、approved_byは実際に計画を確定したAgent名、approval_referenceは元依頼を特定できる参照と範囲とする。本人の個別承認時はapproval_basis=`explicit_user`（旧記録の省略時も同じ扱い）、approved_byは本人、approval_referenceは実際の承認参照とする。plan_sha256は実バイト列を対象とし整形変更でも旧記録は無効。委任を本人の個別承認や権利者の許諾と偽らない。記録は署名や本人確認機構ではない。改訂時も旧版・変更理由・新しいHashの確定記録を保持する。範囲内の改訂に追加の本人承認は不要。確定記録なしで収集を実行しない。

```sh
python tools/capture_plan.py templates/capture-plan-template.json
python tools/capture_plan.py .cache/web-workflow/job-001/plan.json --approval .cache/web-workflow/job-001/approval.json
# revision 2以降は --previous <直前版JSON> を追加
```

終了コード0は構造・整合性検証成功（VALID_DRAFT、またはAPPROVAL_RECORD_MATCHED）。1はINVALID、引数エラーは2。APPROVAL_RECORD_MATCHEDは記録とバイト列の一致だけで、権限の確認・実資料・実行可能性・READY_TO_ANALYZEを保証しない。直前版のハッシュ照合は全履歴の真正性や最新改訂を証明しない。

Material Gateは承認済み計画に対して全必須タスク、実ファイル・Hash・URL/端末/状態・取得条件、目視/再生・権利・全対象計画を照合する。必要な追加発見は改訂・確定記録更新・再Gate。既存role/Runに格納できない状態・ページ横断録画は作業領域で保持し、正式取込をBLOCKEDとする。所属の解決は正式保存前に必要。既存4ジャンル、保存構造、既存素材は変更しない。

## 技術根拠・設計上の選択

- [JSON Schema 2020-12](https://json-schema.org/draft/2020-12/) と [Object validation](https://json-schema.org/understanding-json-schema/reference/object)：required・additionalPropertiesを明示する。Python jsonschemaを利用しSchema解釈器の自作を避ける。ID参照、URL範囲、改訂、承認一致は別途検証。
- [Chrome Recorder reference](https://developer.chrome.com/docs/devtools/recorder/reference) / [Puppeteer Replay Schema](https://github.com/puppeteer/replay/blob/main/src/Schema.ts)：順序付き操作、対象、timeout、結果条件の参考。既存録画形式の丸ごとの採用や依存追加はしない。
- [Playwright actionability](https://playwright.dev/docs/actionability) / [Locators](https://playwright.dev/docs/locators)：通常入力・一意性の再検証が必要。計画上のLocatorだけで実操作の成立を保証しない。
- [State Explorer検証結果（固定HEAD）](https://github.com/DarumaPPAP/DesignMemory/blob/5319aafa03e54a7acf0e9d22f2254d0390b50179dba82c99d7d1b46bf6be4510/docs/state-explorer-validation.md)：Graphの観測・操作列・Replay・Motion・未探索の引継ぎ契約。PR #64の検証コードは取り込まない。

今回の設計判断はレビュー対象。依頼範囲を越える自動承認、実行可能Script、汎用DAG、正式保存先の新設、任意サイト完全網羅は採用しない。
