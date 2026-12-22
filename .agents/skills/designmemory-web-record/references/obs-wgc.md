# OBS WGC 録画手順

## 事前確認

- Windows/Chrome/Playwright/OBS/FFmpeg/ffprobeのVersion、GPU、利用可能なHardware H.264 Encoder、画面解像度・DPI・Hz、実Viewport、WGC Capture Methodを実測・記録する。OBS Window Captureで Windows Graphics Capture（Windows 10 1903以降の方式、名称はVersionで確認）を明示選択する。対象以外のウィンドウを含めない。専用ブラウザの表示領域とOBS出力の寸法・構図を短い試験録画で照合する。録画後Cropによる代用は禁止。
- OBS WebSocketを使う場合はローカル接続・認証、既存ユーザー設定の保持を確認。StartRecord / StopRecord / GetRecordStatusで実際の録画状態と出力先を確認する。接続情報やパスワードを成果物へ書かない。接続不能の場合はLocal Codexで通常のOBS操作が可能なときのみ継続する。
- Hardware H.264・60fpsを第一候補とする。30fpsは計画で許可された場合のみ。実際に利用されたEncoder（AMF/NVENC/QSV等）を確認し、GPU・Encoderの違いを未検証のまま同等としない。Native MP4または安全なOBSコンテナからの無再エンコードremux（元コンテナも保持し区別）を用いる。音声は計画・保存許可がある場合に限り、収録結果をprobeする。
- 既存予算：1 Run = 1録画、30秒・20 MiB・1920×1080相当・最大各辺1920px・1800フレーム・2〜12サンプル。超過を事後編集で隠さず計画の分割を検討し、上限変更にはユーザー承認を得る。初期録画方式の根拠はユーザーのローカル比較でのWGC採用判断。全サイト・全端末でのE2E品質は未検証。

## 実操作

- [通常画面Gate](../../designmemory-register-web/references/normal-page-gate.md) に従う。専用一時コンテキスト・正規UIのみ。意図された初回Loadingを観測する場合は操作前から録画し、正常状態に到達したことも確認。現行v4契約で表現できないLoader・異なるorigin等は一時素材として返し正式取込はBLOCKED。
- Hoverは実際のブラウザ入力（Playwright locator.hover / page.mouse.move等）を利用し、通常→進入→滞在→退出→終了を収録。カーソル追従は経路・実時間を計画で指定し、物理カーソルと画面上の表示の差を確認する。擬似クラス強制は不可。MobileはTap/Swipe等の対応操作を別条件として検証する。
- Transitionは直接URL遷移で代替せず、対象の通常操作前から遷移完了まで。Scrollは自然な短い入力と停止後の演出を基本にする。サイト固有の距離・速度・時間を固定共通値にしない。ロードや演出の完了をnetworkidle/固定待ちだけで断定しない。
- Scroll / Swipe は計画の操作と停止構図を照合する。惰性やスナップによる通過も等速で連続視聴し、[Traceとreview](../../../../docs/material-collection.md) に実入力・停止構図と判定根拠を残す。再生ログだけで合格にしない。不一致なら該当録画を再取得し、計画自体を変える場合は先に改訂する。

- 録画開始/停止状態、開始/終了URL、実Viewport、端末、入力と時刻、録画ファイル・実Hashを記録。操作ログの時刻基準と動画PTSが同期していなければ未同期と記録し、Triggerの精密な時刻へ転記しない。未知は不明と記載する。

## 品質

構図不一致や品質不足があれば[録画品質の診断・比較](quality-diagnostics.md)に従う。別Backendへの自動切替は行わない。

- 元ファイルを無加工保持。ffprobeでCodec、寸法、時間、フレーム数、音声、実PTSを確認。ffmpegの全体デコードと既存 `python tools/dynamic_analysis.py --clip <local.mp4> --output <scratch>` を実行する。非増加PTS、形式・サイズ・時間・フレーム予算の違反は拒否。
- 30fps期待間隔約33.3ms、60fps約16.7ms。p95/p99/max・実効FPS・OBS rendering/encoding lag・重複/欠落の兆候を記録。過去比較用の目安（30fps最大40ms、60fps最大20ms）は新しい正式Validator閾値ではない。CFR/PTSが正常でもブラウザ描画の重複はあり得る。録画の滑らかさ・実操作の忠実性・意図した構図・主要状態を連続再生で確認する。
- 連続再生未確認や音声未試聴をPASSとしない（音声分析を要求しない場合は未試聴を明記）。必要に応じ同条件で再試行し、失敗を理由付きで返す。重いCDP/Trace計測は品質比較の別試行で行う。

参考：[OBS Window Capture](https://obsproject.com/kb/window-capture-sources) / [OBS Hardware Encoding](https://obsproject.com/kb/hardware-encoding) / [OBS WebSocket protocol](https://github.com/obsproject/obs-websocket/blob/master/docs/generated/protocol.md) / [Playwright Mouse](https://playwright.dev/docs/api/class-mouse)。旧Linux比較の記録は[固定履歴](https://github.com/DarumaPPAP/DesignMemory/blob/fa223a25ed2f3a7864241218e8e73aca2ab0a54abf8470c72f6b995e769bdd61/.agents/skills/designmemory-analyze/references/dynamic-capture.md)を参照。正式録画へのフォールバックではない。