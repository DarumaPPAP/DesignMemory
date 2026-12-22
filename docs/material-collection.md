# Capture Plan実行・資料完了Gate

[説明書](docs_index.md) / [Capture Plan v1](capture-plan.md) / [State Explorer](state-explorer.md)

## 責務と開始条件

[Capture Planの確定契約](capture-plan.md)に従い、依頼範囲内でAgentが確定した計画または本人承認済み計画を実ファイル・通常画面・操作条件・利用制限・保存契約に照合する。個別許諾・本人の個別計画承認を既定で求めない。委任・本人承認の参照は人間/Agentが確認し、Hash一致は署名ではない。改訂時は直前版と新しい確定記録を用意し旧結果を黙って流用しない。既存Library・録画Backendは維持。

各jobはGit管理外の作業領域に置く。

```text
.cache/web-workflow/
  scope.json
  pc/
    capture-plan.json
    approval.json
    graph.json
    previous-plan.json   # 改訂時のみ
    captures/<capture-set-id>/manifest.json
    captures/<capture-set-id>/trace.json
    recording-handoff.json
    results/<task-id>.json
  mobile/
    ...
```

全対象jobをscopeに列挙する。単一jobでもscopeは必要。scope.jsonもapproval_basis（delegated_request / explicit_user、旧記録では省略可）、実際の確定者・日時・元依頼または承認参照と各計画の実SHA-256で全対象を固定する。CLIは宣言された範囲を検査するが、依頼の完全性・委任や承認の真正性は推測しない。

## 収集

```sh
python tools/capture_execute.py .cache/web-workflow/pc
python tools/capture_execute.py .cache/web-workflow/mobile
```

- 既存Viewport、公開HTTPS・同一origin・完全一致URLのみ自動実行。通常描画の公開HTTPSリソースはExplorerと同じ通信規則で許可し、非標準リソースのみ必要に応じて `--allow-resource` で指定する。初期遷移を解決した実到達URLを計画で承認し、正式取得時は承認済みURLを変更しない。隔離環境で実行。既存の拒否優先Cookie・通常画面・Full Page First + Detail・合成・画像予算を維持。
- 操作なしの通常画面、または計画と一致するGraphの持続State経路を再実行する。Graphは計画中のHash・Pointerを検査。通常入力・Identity・状態検証を再利用し、取得前後も状態を照合する。ステップの実経過時間が計画上限を超えれば失敗（厳密な割込みHard timeoutではない）。別Viewport、自由記述の操作経路、領域指定・明示Variant等は正規操作で手動取得し同じ契約で照合する。
- capture_set_idごとに取得し、全所属タスクを同じManifest/Traceへ紐付ける。上書きしない。特定セットのみ取得するには `--capture-set <id>` を反復指定。失敗は保全し、新しい作業領域で再取得する。
- recording-handoff.jsonは計画Hash・端末・Viewport・許可URL・未調整の任意スクロール録画を除く録画タスクを保持する。録画は [Local Codex / Windows / OBS WGC](../.agents/skills/designmemory-web-record/SKILL.md) が担当。Chat/Workは録画しない。録画・観測の結果は手動で同じresults契約に追加する。ZIP自動展開・汎用OBS制御・新録画方式は対象外。
- 既存の録画引継ぎは上書き・削除しない。改訂等で内容が異なる場合は、録画対象がなくなった場合も実行をBLOCKEDとし、旧jobを保全して新jobで収集する。録画へ渡せるのは現確定計画の実SHA-256・revisionと一致し、現実行結果の`recording_handoff`がtrueである引継ぎのみ。ファイルの存在だけで録画を開始しない。
- PNGはpending。実画像・通常画面・全範囲・取得条件を確認し既存manifestのvisual_reviewを更新する。元画像・実観測Traceを合格のために変更しない。

## 結果契約

各 `results/<task-id>.json` はschema_version=1、plan_sha256、task_id、material、trace、reviewを保持する。material/traceはjob内相対pathと実SHA-256。静的は既存capture manifest、録画は元MP4/WebM、observationは具体的な観測をobservationに持つJSON。パス逸脱・symlinkを拒否。Graph evidence.sourceもjob内の実JSONへの相対pathとして解決し、Hash・Pointerを検証する。外部参照は承認済み計画と対応付け安全に作業領域へ取得する。

Traceは実取得記録。手動収集時も実観測から以下を記録する。

| キー | 契約 |
|---|---|
| plan_sha256, device, viewport | 計画の実Hash、実端末・Viewport |
| status, captured_at | 実取得成功時のみobserved、時刻（timezone必須） |
| entry_url, target_url, observed_state | 実開始・終了URL・実状態。Graph状態はObserved semantic state: と実Hash |
| steps | 順序付き実操作のaction, url, state, elapsed_ms, identity_sha256。録画はmsも記録 |
| capture_set_id, assets | 静的取得一式ID、元PNGのpathごとのsha256, role, viewport, scroll, captured_at |
| environment, time_basis | 録画のみ。platform=Windows, runner=Local Codex, method=OBS WGC, obs_version, chrome_version, encoder, gpu, display, fps, quality_note。video_ptsまたはoperation_log_unsynced |

recording の scroll / swipe は各Trace stepに input（実入力の方向・距離・所要時間など）と settled_view（停止後の対象位置・見切れ・実移動量など）を空でない文字列で記録する。指の移動とページ移動を区別する。review には reviewed_end_condition（確定した end_condition と完全一致）、framing_note（連続視聴した区間、途中の行き過ぎと停止構図の観測根拠）、framing_confirmed（全対象操作が条件を満たした場合のみ true）を追加する。通過後に戻っても意図した演出を見失った場合や未確認の場合は false。Gate は記録と判定を照合し、映像の意味は視聴者が判断する。既存Runは変更しない。旧作業を再Gateする場合も未確認の値を補わず、必要な再確認・改訂を行う。

自由記述の期待状態は実観測とレビューで判定。Graph状態Hash・明示Identity・URL・操作順・経過時間は機械照合する。録画はprobe・デコード・品質診断結果をquality_noteに記録。無同期ログを精密なPTSへ変換しない。30fpsを許可する場合は計画quality_conditionsに `30fps allowed` を計画確定前に明記。

reviewは実確認後のみ作成。reviewer, reviewed_at, note, rights_reference, registration_note, state, variant, region, conditions_confirmed, registration_eligible, material_sha256, trace_sha256を保持。録画はさらにplayback_reviewed, audio_reviewed, cookie, overlayを記録。conditions_confirmedは実状態・前提・開始/終了・品質条件を確認した場合だけtrue。rights_referenceは[登録規約](library-structure.md)に従った用途・利用条件の参照先・確認日・判明した制限を記録する欄であり、権利者の個別許諾証明を必須としない。明示的禁止がないことを許諾取得済みと記載しない。静止画・録画のregistration_eligibleは既存role/Run・所属・適用される保存制限を確認し、登録可能と判断した場合だけtrue。追加観測は登録素材ではないため登録適合の真偽で合否を決めない。初回Loading・横断録画・状態別素材を既存契約へ格納できない場合はfalse。Manifest更新後はmaterialとreviewのHashを再照合し、traceは変更しない。

[結果の合成例](../templates/material-result-template.json) / [全対象scopeの合成例](../templates/material-scope-template.json)。例のHash・確認は実承認ではない。

## 完了判定

```sh
python tools/material_gate.py .cache/web-workflow/scope.json
```

全対象計画と承認、原本Evidence、全必須タスク、実ファイル・Hash、Capture Set、実端末・URL・状態・操作、レビューを再検査する。静的取得はPNGデコード・寸法・role・連続範囲、Native Full PageのDetail整合または合成再構成ピクセルを検査。録画は既存v4のファイル/時間/フレーム/PTS予算、実Viewport、全体デコードを検査し、申告fpsと実PTSから算出した実効fpsを区別して報告する。新しい一律品質閾値は追加しない。画面の意味、音声、見た目の滑らかさ、権利・環境申告の真正性は人間が確認する。

全必須PASSのみREADY_TO_ANALYZE（exit 0）。欠落・未確認・Hash不一致・既存保存契約不適合はBLOCKED（exit 1）。任意不足を区別する。追加発見が必須資料に影響するなら計画/scopeを改訂・確定記録を更新して再Gate。古いPASSのJSONを許可証にしない。

Gate後に既存登録手順を行う。新規 `tools/analyze.py append --material-scope <scope.json>` はdry-run/apply双方で全対象Gateを再検査し、登録URL/端末と分析のPNGまたは録画Hashを照合する。音声を観測済みとする分析は録画側の試聴確認も必要。旧Run閲覧・validate・既存内部関数回帰テストは維持。任意Python実行を禁止するセキュリティ境界ではない。[統括Skill](web-workflow.md) が工程を接続する。実サイトE2Eの検証条件は [実運用検証](web-workflow-validation.md) を参照。
