# 開発検証Evidence・CI運用規約

[説明書の目次](docs_index.md) / [登録規約](library-structure.md) / [DevelopmentEvidence](https://github.com/DarumaPPAP/DevelopmentEvidence)

## 目的と適用範囲

開発実験の証跡をコード管理と分離し、過去の実測を再利用できる状態で保持しながら、CIの実行時間・重複・保存容量を抑える。テストの成功条件、正式登録・分析の品質、本人承認を緩和しない。

| 対象 | 正式な保管先 |
|---|---|
| コード・Schema・Skill・仕様・再現に必要な小規模固定Fixture・テスト | DesignMemory Git |
| 正式登録素材・分析Run・所定の派生画像・その根拠 | 従来の `library/`（登録・分析規約を維持） |
| 検証中の画像・動画・生ログ・Graph・Trace・計測値・ZIP | Git管理外の `.cache/`（既存ignore）、または許可された作業領域 |
| 長期保存する開発検証結果・比較データ・代表証跡 | DevelopmentEvidenceの登録契約に従い、データ実体は非公開Google Drive |
| 検証ID・結果要約・固定SHA・参照先・実ファイルHash | DevelopmentEvidenceのmanifest/index、DesignMemoryの関連PR・必要最小限の開発資料 |

開発実験の生データ・生成結果・大容量証跡をDesignMemoryにもDevelopmentEvidenceのGitにもコミットしない。正式素材や回帰テストに必要な固定Fixtureは区別する。Fixtureは独立した期待値と利用権限を持ち、小さく決定的に再現できるものを使用する。実験の生成物を拡張子や容量だけで正式素材・Fixtureと認定しない。追加予定のファイルとGit差分を確認し、強制addや別フォルダへの移動による規約回避を禁止する。

## 開発検証の保存・再利用

1. 検証前にDevelopmentEvidenceの [検証キャッシュ規約](https://github.com/DarumaPPAP/DevelopmentEvidence/blob/main/docs/verification-cache.md) とAGENTS.mdを確認し、`tools/cache.py search` / `lookup` で既存結果を検索する。コード、対象、環境、条件、期限、必須回帰の要否を照合する。照合できなければ新規検証とし、過去の結果を現HEADの成功と扱わない。
2. 実施前に目的・比較Baseline・対象HEAD・対象端末/環境・試験条件・成功/失敗条件・予算（試行数、時間、保存量）を決める。実測値、未観測、失敗、再試行と各試行の根拠を区別する。追加費用や予算を超える試験は承認を得る。
3. 原則として比較結果を構造化して一つにまとめ、採用判断・再分析に必要な代表証跡だけ長期保存する。全ログ・全画像・全録画・全ZIPを永久保存することを既定にしない。監査・再分析等の明示的な要求がある場合は必要な原本を保全し、展開メンバーの内容SHA-256で重複排除する。出典パス、試行ID、サイズ、Hash、復元方法、除外と再分析上の限界を記録する。
4. DevelopmentEvidenceの既存 `projects/<project>/<year>/<id>/manifest.json` と索引を正本とする。Driveに実体を保管し、取得可否・サイズ・SHA-256を照合して、DevelopmentEvidenceのindex/validateとPR手順を実行する。DesignMemoryには検証ID、対象SHA、判定、重要な制約、正本へのリンクを残す。未登録・未照合の場合はその状態を記録し、保全済みとは称さない。キャッシュへの登録と採用判定は別。
5. 検証専用PRは正式実装PRと分離する。正式採用する知見・コードだけを必要な実装PRに移す。実験のブランチ・旧PR・既存Artifact・元ファイルを無断削除しない。整理は必要な参照・保全・復元可否を確認し、対象と失われる情報を示して承認後に実施する。永久削除・履歴改変は禁止（別途明示承認時のみ検討）。

個人情報、認証情報、秘密情報、利用権限のない素材は保管・アップロードしない。外部公開・共有設定・有料サービス利用は別途承認する。

## CIの責務と実行条件

| 検証 | 実行場所・条件 |
|---|---|
| 登録Validator・分析Validator・オフラインUnit Test | 既存 `Validate DesignMemory`。全PRで実施。Python 3.12。 |
| 小規模ブラウザFixture | 既存 `Validate browser capture`。現行の関連パス変更時および手動実行。Chromium・既存Fixtureを維持。 |
| 新規機能の局所回帰・反例検証 | Work / Codex等で変更前後を実行。必要なテストは正式PRに追加し、CIに接続する。 |
| 外部実サイトの広範探索、State Explorerの大規模行列、Holdout、Benchmark | 通常のPR CIでは実行しない。目的・対象・予算に応じ、許可されたWork / Codex等で実施する。 |
| 新規録画・録画方式の品質比較 | 既存録画規約のLocal Codex / Windows / OBS WGCを維持。Chat/Workで新規録画しない。 |

既存Workflowの名前・Job名・検証コマンド・必須の検証範囲を維持する。新規の重量級WorkflowやMatrixを既定で追加しない。通常CIに収まらない外部環境の検証は別途必要条件として記録し、未実施なら成功判定しない。

- PRの変更は可能な範囲で局所検証後にまとめてpushする。同じPR・同じWorkflowの古い実行は最新push時に取り消す（別PR、別Workflow、手動実行は巻き込まない）。取消済みのJobをPASSとしない。
- 通常CIのJob時間上限はLibrary 15分、Browser 8分。Library上限は現状の実績に対する暫定的な異常停止の上限であり、性能合格基準ではない。正当な増加があれば実測に基づいて見直す。
- Workflowのパス条件・必須Checkの設定を独断で緩和しない。GitHubでは必須WorkflowのパススキップがMerge待ちの原因になり得るため、変更前に保護設定を確認する。現行のBrowserパス条件は維持する。
- 通常CIからArtifactをアップロードしない。標準ログ・テスト結果はActionsの実行記録とし、永続的な証跡と混同しない。例外的に失敗診断・外部退避のため必要な場合は事前承認の上で対象を絞り、原則1 runにつき合計10 MiB以下・retention-days: 3以下とする。超過が必要なら別承認。対象が保管要件を満たさない場合はアップロードしない。長期保管はDevelopmentEvidenceで行い、期限付きArtifactを唯一の根拠にしない。これは今後の例外実装に対する規約であり、既存Artifact・設定を変更するものではない。
- 失敗時はJob/Step/ログ/対象HEADを確認する。テスト失敗・依存導入失敗・Runner未割当・外部環境失敗を区別する。原因を特定できない起動失敗を繰り返し再実行しない。再試行は原因への対処や一時障害の回復確認等の根拠がある場合に限る。CIの枠消費や保存容量は別に確認する。
- CIに失敗・取消・未実行・起動不可が残る場合は未完了とし、局所テストをCI成功に読み替えない。必須Checkを回避してMergeしない。ユーザー承認なしにMergeしない。実行したコマンド、結果、未実施範囲、対象HEADと根拠を報告する。

## 既存の正式品質Gateとの関係

この規約は開発検証用Evidenceの管理に限定する。Capture Plan・Discovery Log・Material Gateの実資料や承認要件、正式Libraryの保存構造、端末分離、既存Run/素材の保持、登録・分析Validatorは従来規約に従う。開発検証結果は正式デザイン知識・実取得素材の代替ではない。実験成果の代表保存方針を、正式な必須資料を削減する理由にしない。

## 根拠・参考

- [DevelopmentEvidence既存運用](https://github.com/DarumaPPAP/DevelopmentEvidence) / [DV-20261209-001](https://github.com/DarumaPPAP/DevelopmentEvidence/tree/main/projects/DesignMemory/2026/DV-20261209-001)：State Explorerの構造化比較・圧縮証跡・固定HEAD・制約の登録例。全過去原本の保全を意味しない。
- [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)：concurrency、timeout-minutes、path filter。
- [GitHub required status checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)：必須Workflowのスキップ時の扱い。
- [GitHub Actions billing and usage](https://docs.github.com/en/actions/concepts/billing-and-usage) / [Artifact retention](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/remove-workflow-artifacts)：実行時間とストレージの区別、保存期限。規約の変更や既存Artifact整理だけで現在の起動失敗が解消するとは保証しない。
