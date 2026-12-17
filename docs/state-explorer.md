# State Explorer — 探索・収集計画候補の生成

[説明書](docs_index.md) / [Discovery Log](design-discovery.md) / [Capture Plan v1](capture-plan.md)

## 責務

公開Webの許可された入口・URL・端末から、CDPによるDOM/Animation/状態観測、Playwrightの通常入力、独立Contextからの経路再生、探索候補と未確認範囲を記録する。正式な取得・録画・登録・分析は実行しない。計画は未承認の候補。依頼範囲に基づく計画確定記録を作成する前の正式取得は禁止。

PR #64の固定HEAD `5319aafa03e54a7acf0e9d22f2254d0390b50179dba82c99d7d1b46bf6be4510` の探索本体・状態比較・UI分類・Scroll/Motion・Discovery集約を再利用する。実験用CLI、固定サイト名、比較用Oracle、巨大Matrix、Evidence実体は取り込まない。サイト固有の正規化を廃止し、未知の差分を同一状態と断定しない。従来PoCの性能・成功率は正式CLIの実測に読み替えない。

## 使用方法

Repositoryルートで既存requirementsとChromiumを導入する。許可された隔離環境で実行すること。入力例は合成URL。

```sh
python -m pip install -r tools/requirements.txt
python -m playwright install chromium
python tools/state_explorer.py https://example.com/ --device pc --allow-url https://example.com/page --max-seconds 60 --output .cache/web-workflow/job-001
python tools/capture_plan.py .cache/web-workflow/job-001/capture-plan.json
```

- 1回につき1端末・既存のViewport。指定入口の初期自動遷移（HTTP・JavaScript、同一HTTPS origin、最大6文書要求）を操作なしで解決する。実際にReadyになった入口URLを固定し、以降はそのURLと `--allow-url` の完全一致URLだけを操作対象とする。query/fragmentも保持する。別originの文書遷移・未許可リンク巡回は認めない。初期URLの切替は通常閲覧の一部であり、個別承認を要しない。
- 描画用の公開HTTPS GET/HEAD（script・stylesheet・image・font・media・xhr・fetch・manifest・texttrack）は通常閲覧に含め、CDNの完全一致URLによる個別承認は不要。非標準の外部リソースは従来どおり `--allow-resource` で個別指定できる。通信先は既定ポート・公開DNSを検査する。リソースのHTTPリダイレクトは最大5段を各段検査して取得し、元URLの応答として返す（相対参照やブラウザ固有のRedirect/CORS挙動が異なる場合は未対応）。初期以外の文書リダイレクトは自動受理しない。非読み取りRequest・WebSocket・非公開宛先を拒否し、Service Workerを無効化する。非リンクUI入力後も描画読み取りを継続し、文書遷移は拒否する。認証・保護UIを探索せず、使い捨てContextと隔離環境を維持する。GET/HEADもサーバ側無副作用の保証ではなく、公開DNS確認もネットワーク隔離の代替ではない。
- `--max-seconds` は有限の正数必須。期限後に新しい探索試行を開始しない目安であり、実行中のReplay・ブラウザ操作を強制停止するHard timeoutではない。未展開のfrontier・操作失敗を保持する。全状態・全操作の網羅は保証しない。
- 出力はGit管理外の `.cache/` 以下、または許可されたRepository外の作業領域。既存出力を上書きしない。Graphに含まれるURLや観測値を外部へ公開しない。開発検証結果の長期保存は[Evidence規約](development-evidence-ci.md)に従う。

探索と収集で共用する通信処理は、許可判定を通過したGET/HEADに限り、[PlaywrightのRoute.fetch](https://playwright.dev/python/docs/api/class-route#route-fetch)で接続リセット時に最大1回再試行する。HTTPエラー応答や操作の再試行は行わない。再試行後も通信に失敗した場合は従来どおり要求を中止し、`request_failed` に計上する。

## 出力と候補生成

| ファイル | 内容 |
|---|---|
| graph.json | 状態ID、観測Identity、操作結果、途中Replay、Motion/Scroll標本、未展開、制約、Discovery候補。実バイト列のSHA-256が計画の根拠。 |
| design-discovery-log.md | 技術課題とデザイン候補の独立判定、未知事項、根拠Pointer、提案DispositionとTask ID。 |
| capture-plan.json | 既存Schemaで検証済みの初版DRAFT。承認JSONは生成しない。開始不能時は作成しない。 |

観測済みURLごとに代表StateのFull Page/Detail一式を提案する。検証済みUI効果は到達StateのDetail候補、持続Stateに含まれない一過性効果やAnimation・Scroll遷移・比較可能なMotion標本は連続録画候補とする。同じStateのDetail・同じ録画経路を重複作成しない。未確認の原因・描画Variant・独立Replay・再現手順が不足する候補は保留し、理由と根拠を残す。生成したadoptedは提案状態の採用であり、本人の承認や正式素材の取得成功ではない。

各根拠はgraph.jsonの実バイトSHA-256、存在するJSON Pointer、観測Runの記録時刻に紐付ける。計画IDはGraphバイト列から生成し、Discovery IDの安定性は同一Run内の対応付けを指す。別Runの同一性は自動認定しない。操作列のLocator・期待状態は宣言的記述で、実行可能Scriptではない。最終タスクの独立Replayを自動保証しないのでreplayはnot_checked。静止画のみの提案は保留候補をレビューし、動画不要の根拠をAgentが確認し、[計画の確定契約](capture-plan.md)に従って確定する。

GraphのOBSERVEDは何らかの入口Stateを観測できたことのみ。VALID_DRAFTは計画Validator成功のみ。BLOCKEDは開始不能・計画生成不能を示す。これらはいずれもREADY_TO_ANALYZEではない。

表示待ちのタイムアウトでは該当試行の `readiness_samples` を確認する。入口なら `graph.json#/initial_attempt/readiness_samples` の時系列から、ローダー、未読込画像数、フォント、遮蔽、寸法の状態を切り分ける。`request_diagnostics` は拒否・通信失敗・HTTPエラーをhost・resource_type・理由単位で集約する（URLのqueryや認証情報を保存しない）。`requested_entry_url`・`initial_navigation`・`entry_url` で初期遷移と確定入口を照合する。通信失敗件数だけから原因は断定できない。

## 適用上の制約と検証

UI分類はnative disclosure、Tab、関連Panelを持つ開閉、Carousel等の構造的に確認できる操作に限定する。不透明Frame、closed Shadow、通信必須UI、一般のカスタム操作、動的変動、複雑Hover、Canvas内部状態の完全探索は未保証。Motion標本は動画の正確な時刻・演出の因果・見た目の評価を保証しない。録画はLocal Codex / Windows / OBS WGC限定のまま。

CIは既存オフラインUnit Testと隔離した小規模Chromium fixtureを使用する。 FixtureはPC/Mobileの状態遷移とReplay、および正式CLIのオーケストレーション・Scroll・Hover/Motion・計画出力を検証する。外部通信は合成ページの輸送に差し替え、通信許可の判定はオフラインテストで別途検証する。外部実サイトの広範探索、Holdout・Benchmark、Artifact uploadは通常CIへ追加しない。新しい正式CLIの実サイト再検証と実素材取得・分析E2Eは別途必要。旧PoCの[検証報告](https://github.com/DarumaPPAP/DesignMemory/blob/5319aafa03e54a7acf0e9d22f2254d0390b50179dba82c99d7d1b46bf6be4510/docs/state-explorer-validation.md)は設計根拠であり、現HEADの実測ではない。
