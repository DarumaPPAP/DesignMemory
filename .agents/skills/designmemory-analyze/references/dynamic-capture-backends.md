# 動的録画バックエンドの選定・比較・診断

[動的録画手順](dynamic-capture.md)と[方式比較規約](../../../../docs/dynamic-analysis.md#取得方式ai分析品質の比較検証)の補助資料。新規録画が必要で、既定候補が品質Gate未達、異なる環境/音声/操作が必要、または方式比較を明示依頼されたときに読む。適切な元動画が既にあれば再取得・全候補試行は不要。これは選択手順と技術参照であり、未検証バックエンドの実装・採用許可ではない。

## 1. 選択方針

Playwrightはブラウザ操作・正常画面確認の共通層として維持し、画面取得とEncoderは独立に選ぶ。録画されたFPS、ブラウザの実フレーム提示、操作の到達位置、AI分析品質を混同しない。使用可能なOS、実GPU、CPU/メモリ、権限、実Viewport、対応Codec、元動画の直接取得、終了/失敗の扱いを最初に確認する。

| 候補 | 適用・参照 | 現在の判断 |
| --- | --- | --- |
| X11 + FFmpeg/libx264 30fps・2 threads | Linux CPU描画。既定候補と既存の比較Baseline | ZZZ PCの技術的E2E通過。描画忠実性・連続視聴は未合格 |
| X11 + libx264 1 thread | Encoder CPU競合削減候補 | #54の2反復でCPU時間中央値24.1%減、PTS/構図維持。近静止改善は不一致。既定変更しない |
| Chromium Native CDP | ブラウザ内部の録画。Version/API/Codecを実際に確認 | 過去#46/#48/#49ではVFR・PTS/表示更新に課題。新しい実装/環境で再検証する場合のみ |
| Playwright Screencast | ブラウザのフレーム画像・提示時刻の診断、対応版の録画API | 診断/代替候補。JPEG転送・縮小・Encoder負荷が加わり得る。Native CDPと同一方式と決めつけない |
| Cap Native Capture | X11/Wayland、対応するWindows/macOS等。専用Thread・Queue・Timestamp・Drop計測 | 未検証。利用可能な環境でのみ一時PoC |
| Chrome TabCapture + MediaRecorder | Chrome拡張・Offscreen DocumentでMediaStream録画 | 未検証。X11経路を省略する候補。起動許可・CPU負荷・PTS要検証 |
| Chrome TabCapture + WebCodecs | Encode/Queue/時刻/コンテナを制御する必要がある場合 | 未検証。MediaRecorderで不足する場合にのみ追加PoC |
| Kap / Aperture | macOSのネイティブ録画と制御分離の設計 | 参照のみ。Linuxへ直接導入しない |
| RecordMate | Chrome拡張の録画/Offscreen処理の公開情報 | 参照のみ。内部Encoder・tabCapture採用・性能は未確認 |

既定候補が未達なら、まず構図・操作・通常画面を確認し、録画なし/ありの対照と負荷診断から代替候補を選ぶ。全方式を順番に自動インストールしない。ブラウザ描画が主因ならCPU環境/実GPUの比較を優先し、録画処理が主因ならThread数、Capture経路、Encoderを比較する。追加有料Runner・新規依存・権限拡大・恒久基盤はユーザー承認を先に得る。

## 2. 実装・一次資料（2026-12-04確認）

### Playwright

- [公式Screencast API](https://playwright.dev/docs/api/class-screencast) / [Python API](https://playwright.dev/python/docs/api/class-screencast) / [固定ソース](https://github.com/microsoft/playwright/blob/2b9f878491699cbf85272fa8a36959174c2b4911/packages/playwright-core/src/server/screencast.ts)。公式APIのonFrameはJPEGデータ、提示時刻（Unix epoch ms）、Viewport寸法を返す。fpsオプションは公式Node APIではv1.64追加。実行環境の言語Binding/Version/実装に存在することを確認してから使う。
- 既定の縮小や既存Screencast設定の優先に注意し、実画像・実寸法を確認する。onFrameの時刻を元MP4のPTSへ直接代入しない。JPEG取得そのものの負荷も測る。録画・Traceとの同時取得は診断条件として分離する。

### Cap

- [固定CLI README](https://github.com/CapSoftware/Cap/blob/a91ab1c289055351670600e2db668ce80e481e63/apps/cli/README.md) / [固定Linux Capture実装](https://github.com/CapSoftware/Cap/blob/a91ab1c289055351670600e2db668ce80e481e63/crates/recording/src/sources/screen_capture/linux.rs)。X11の専用Thread、Instant基準PTS、Channelのstall/drop計数、取得周期制御、WaylandのPipeWire/DMA-BUF Import候補を確認済み。DMA-BUFが常に利用可能、Zero-copyが成立、FFmpegより高速とは断定しない。
- 許可済み・導入済み環境では cap version、cap guide --json、cap doctor --json、cap targets --json、cap automations list --json で対応環境、権限、対象、既存自動処理を確認する。CLIの開始/停止/validateは上記READMEと実Versionの契約に従う。録画IDと開始完了を確認してから操作し、停止後の終了コード・ファイル・Hashを照合する。
- 自動Export/Upload/通知/コマンド実行等が有効なら隔離・無効化できる承認済み環境を使う。外部アップロード、Capアカウント認証、全画面/マイク等の権限を勝手に許可しない。対象Viewportだけの無加工元MP4/WebMを取得できない場合は正式Runへ取り込まない。編集・Zoom・Cursor演出・Export動画は基準元録画の代用にしない。
- CLIのscreenFrames（displayed/captured/encoder/written/drop内訳）はREADMEにあるmacOS foreground Studio・cameraなしの条件で確認された機能。Linuxや別モードでも利用できるとは仮定しない。

### Chrome拡張・Kap・RecordMate

- [Chrome公式TabCapture](https://developer.chrome.com/docs/extensions/reference/api/tabCapture) / [録画とOffscreen手順](https://developer.chrome.com/docs/extensions/how-to/web-platform/screen-capture)。Chrome 116以降はユーザーによる拡張呼出し後にService Workerでstream IDを得てOffscreen Documentへ渡す経路がある。許可済みタブと正規の開始操作に限定し、権限確認を迂回しない。MediaRecorderの対応MIME・出力を実測し、WebCodecsはCodecサポート・Timestamp・Queue・Muxer・flush/close・失敗処理を確認する。両方式ともCPU負荷、ドロップ、元動画の保存契約、音声の実有無を検証する。
- [Kapの固定package.json](https://github.com/wulkano/Kap/blob/c42692fa63ac71ed192e01684beb78a1b864aa88/package.json) / [Aperture Node](https://github.com/wulkano/aperture-node)。aperture依存とmacOSのネイティブ録画を参考にする。新規実装や依存追加の前に対象OS、Version、License、配布・保守条件を確認する。
- [RecordMate](https://www.recordmate.app/) / [Privacy Policy](https://www.recordmate.app/privacy)。desktopCapture、offscreen、tabs/activeTab等の権限の公開記述を確認。独自Encoder・性能・内部ソースは未確認。製品の機能説明を性能証拠にしない。参照設計から着想する場合はChrome公式APIを根拠に独立に試作する。

## 3. 比較試験の順序・診断

1. 固定HEAD、サイト/端末/表示状態、実Viewport、正規操作、既存素材/手動基準、画面ランドマーク、合格条件、録画予算を着手前に定義。初回表示と再表示を分離し、目標演出を事前再生してから初回と称しない。
2. 同じ既定候補を録画なし/あり、計測なし/ありで比較し、CPU/GPU/Encoderの競合と計測影響を分ける。CPU model/affinity/cgroup、GPU実デバイス/featureStatus、MIT-SHM、Version、実CPU時間を必要な範囲で記録。環境差・欠測を隠さない。
3. 診断専用の短時間TraceでFrameSequenceTracker、PipelineReporter、FramePresented等の実際に取得できたイベントを確認する。[Chromium jank調査](https://chromium.googlesource.com/chromium/src/+/main/docs/speed/debug-janks.md) / [LoAF](https://developer.chrome.com/docs/web-platform/long-animation-frames) / [Perfetto CPU Scheduling](https://perfetto.dev/docs/data-sources/cpu-scheduling)。Main Thread、Decode/Raster、Compositor、提示、CPU待ち、Capture/Encodeを区別。rAFは実提示の代用ではない。Trackの定義/終了/対象区間を確認せずDrop率を合算しない。LoAFは50ms超のMain Thread関連診断であり全描画欠落を表さない。Trace欠落や上限超過は未観測、範囲を絞り再計測し、恒久ログ保存や予算拡大はしない。
4. 候補を1要因ずつ変更し、同一条件で原則3反復以上・順序変更。TabCaptureはMediaRecorderを先に試し、必要ならWebCodecs。Capは元動画・権限・ローカル運用の適合を先に確認。実GPUは[公式GPU資料](https://chromium.googlesource.com/chromium/src/+/main/docs/gpu/using-gpu-hardware-in-headless-chrome.md)を参照し、ソフトウェアFallbackを検出する。CPU/GPU環境の変更は別条件とする。
5. 提示/Capture/Encoder入力/出力で取得可能なフレーム数・時刻・欠落を分ける。全フレームの差分/近静止区間はプログラムで診断し、AI視覚入力は既存2〜12サンプル上限を維持。静止意図やDrop原因は画素差分だけで断定しない。再生ツールの動作確認と人間/動画対応Agentの連続視聴は別。元動画Hashとレビューの対象を結び、連続視聴していなければplayback_reviewed=false。
6. 構図・状態順・視聴・PTS・既存Validator・AI独立評価の必要Gateを満たした候補のみ、CPU/時間/容量/運用コストを比較して採用判断。数値閾値はシナリオごとに定め、未検証をPASSとしない。失敗・未取得・環境制約を報告し、正式Runに不採用素材を混ぜない。

## 4. DesignMemoryの実測根拠と適用限界

- [#49](https://github.com/DarumaPPAP/DesignMemory/pull/49)：30fps X11のPTS安定性を確認。Native CDPは当時のCPU環境で不安定。既定候補の根拠は[動的録画手順](dynamic-capture.md#4-検証済みの範囲)。
- [#52](https://github.com/DarumaPPAP/DesignMemory/pull/52)：3録画のinspectとv4 E2E（PLAN→APPENDED→UNCHANGED、両Validator、12枚再decode）通過。連続視聴未実施。技術的保存成功は品質全面合格ではない。
- [#53](https://github.com/DarumaPPAP/DesignMemory/pull/53)：1920×946推定手動Viewport、755→1106pxのランドマーク補正で黄緑面上端誤差351→7px（成功1組、残り2試行cancelled）。全フレーム差分と比較再生ツールを試作、連続視聴判定未実施。数値はZZZ固有。
- [#54](https://github.com/DarumaPPAP/DesignMemory/pull/54)：2 vCPU環境の2反復（第3反復cancelled）。1 threadでCPU時間中央値3.05→2.315秒、PTS最大37〜38ms、近静止100→34/66→100msで一貫しない。録画なしでも遅延、集中TraceでBeginMainFrame/SoftwareImageDecodeCacheの長時間spanを観測。実提示間隔は未取得。CPU競合/ブラウザ処理双方を候補とし、実GPU・高性能Runnerの効果は未検証。

既存の30秒・20 MiB・1920×1080相当・最大辺1920px・1,800フレーム・2〜12サンプル、元動画無加工、通常画面確認、正式CLI/Validator、ユーザー承認の規則を維持する。代替バックエンドの比較結果を得る前に既定方式を置換しない。
