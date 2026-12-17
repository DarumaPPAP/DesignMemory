# Webデザイン調査・知識化 Workflow

[説明書](docs_index.md) / [統括Skill](../.agents/skills/designmemory-web-workflow/SKILL.md)

## 利用入口と責務

サイト全体のデザイン調査から再利用可能な知識の整理までを依頼するときは統括Skillを使う。登録のみ・取得のみ・録画のみ・既存Runの参照などは既存の専門Skillを利用する。統括は工程間の条件を守る責務であり、専門CLIを置き換える新しい実行基盤ではない。

| 工程 | 正本・実行手段 | 次工程の条件 |
|---|---|---|
| 探索 | [State Explorer](state-explorer.md)、graph.json、Discovery Log | 観測済み範囲と未確認候補を分離 |
| 計画 | [Capture Plan v1](capture-plan.md)、端末別計画 | 全対象・必須資料・録画要否を依頼範囲内で確定 |
| 収集 | [資料収集](material-collection.md)、capture_execute.py、録画引継ぎ | 実PNG/録画・Trace・レビューを保全 |
| 完了判定 | material_gate.py、scope.json | READY_TO_ANALYZEのみ |
| 正式登録 | designmemory.py register-web | 元画像・端末・URLの照合、登録Validator |
| 分析 | analyze.py append --material-scope | 実物レビューと既存Run v3/v4の検証 |
| 知識統合 | [Distill](design-knowledge.md) | 実根拠に基づく技法、Validator、差分Review |

## 実行・再開

1. 最新mainと未完了PRを確認する。作業領域をGit管理外に用意し、同一依頼の端末別・origin別jobと全対象scopeを管理する。
2. 許可URL・端末・探索予算を指定し、Explorerで未承認計画を作る。必要なら許可範囲を本人と確認して別の探索を行う。許可外の文書巡回・認証操作は禁止。通常描画の公開HTTPS読み取りと同一originの初期自動遷移は探索許可に含め、個別承認を要しない。公開素材の利用制限は[登録規約](library-structure.md)に従って確認する。個別許諾取得を要求せず、禁止・制約に該当する行為のみ除外する。
3. 全対象の実計画、必須/任意、保留候補、録画要否をレビューする。依頼範囲内ならAgentが確定し、approval.jsonとscope.jsonに委任根拠・確定者・実Hashを記録して個別承認待ちにせず進む。本人の事前承認指定や重要な範囲拡大のみ確認する。変更時は旧版と新しい確定記録を保持する。
4. 収集CLI・録画Skillを使う。未確認や取得不能なら不足IDを報告する。既存結果のHash・条件を検証し、必要な不足だけを再取得する。既存出力を上書きせず、必要なら新しいjobを用意する。
5. 全対象のMaterial Gateを再実行する。正式登録の前に、Gateを通過したManifestのHash・実素材を照合する。単独登録CLIの既存仕様は変えない。全対象が揃わない場合、統括Workflowでは登録・分析・Distillへ進まない。
6. 登録、分析、Distillを既存仕様に従って進める。分析appendのscopeは同一の承認済み全対象scope。旧素材の混入や意味の不明な再利用を避ける。全Validatorと実物レビューを行う。正式差分は一つのPRとし、本人承認なしにMergeしない。

```sh
python tools/state_explorer.py https://example.com/ --device pc --max-seconds 60 --output .cache/web-workflow/pc
python tools/capture_plan.py .cache/web-workflow/pc/capture-plan.json
# 依頼範囲内で確定し、approval.json と scope.json に委任根拠・実Hashを記録
python tools/capture_execute.py .cache/web-workflow/pc
# 必須録画・手動素材・目視レビューを揃えた後
python tools/material_gate.py .cache/web-workflow/scope.json
# Gateを通ったManifestで登録CLIをdry-run/apply
# 登録先の実画像に基づく分析Manifestを作る
python tools/analyze.py append --material-scope .cache/web-workflow/scope.json --manifest .cache/analysis/run-001.json
# 同じ条件で --apply、Distill、全Validator
```

複数端末ならPC/Mobileを別jobとしてscopeに列挙する。完了判定は各jobの一部のPASSではなく全対象を使う。状態別素材や横断録画が既存Library契約に収まらない場合はBLOCKED。正式保存規約を勝手に拡張しない。

## 検証と受入

合成Fixtureは接続・構造・既知の期待値の検査であり、実サイトやOBS WGCの品質評価ではない。現行HEADのCIを確認し、外部実サイト・実機・意味的分析品質は [実運用検証手順](web-workflow-validation.md) に従う。実行できない項目は未検証とする。開発検証の生成物はGitへ保存しない。
