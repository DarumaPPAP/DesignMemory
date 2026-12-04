# 動的録画手順

登録済みWebページのMotionを、実時間の操作・画面変化として観測するための取得手順。静的取得の高速な全ページ巡回とは別に扱う。正式CLIは元動画の取り込み・分析を担い、本手順は一時作業での録画を定義する。恒久的な録画CLIや新規依存は導入しない。既定候補が品質Gate未達、別環境/音声が必要、または比較検証の依頼時は[バックエンドの選定・比較・診断](dynamic-capture-backends.md)を用いる。

## 1. 操作シナリオ

- 固定HEAD、登録対象のURL・端末、保存許可、対象のUI・演出、開始/終了状態を確認する。登録済み端末の実Viewportを使う。解像度変更・別端末は別条件とする。
- 人間による正常な操作の基準録画があれば優先する。観測した入力のテンポ・状態遷移・停止後の演出を比較基準とし、未観測の入力値や内部実装を推定で固定しない。
- [通常画面の取得Gate](../../designmemory-register-web/references/normal-page-gate.md)を適用する。Cookie処理は既存の許可範囲内、拒否・必須Cookie優先。通常画面確認のcookie値は absent / rejected / necessary-only / closed / accepted（Cookie同意のみ）。同意操作だけでは正常画面の承認にならない。認証・規約・年齢確認等は対象外。元の画面を加工しない。録画のreview値が現行分析Validatorに未対応なら正式取込をBLOCKEDとし、規約を迂回しない。
- スクロールは対象領域へ移動する短い正規入力と、その後の停止を基本とする。移動量は対象領域の実位置・構図を確認して決める。長時間の強制等速移動・細分化されたホスト側wheelループ・演出中の追加操作を既定にしない。Scroll連動演出そのものが目的なら、基準操作に合わせた速度・軌道を個別に設定する。
- Click/Hover/Swipe/画面遷移も、操作前・操作・反応・終了状態を含める。次の入力は目的の演出を観測できるまで送らない。固定待ちだけで演出完了を断定しない。必要なら予備観測を別の一時コンテキストで行い、初回固有演出を再表示で置き換えない。

## 2. PCの第一候補：X11 + H.264 30fps

CPU描画のLinux Runnerで実証した候補。30fpsは録画の指定値でありブラウザ描画FPSの保証ではない。GPU環境がある場合も実測し、別環境の結果を転用しない。Mobileで同等の忠実性は未検証。

1. Playwright Chromiumのheadedブラウザ、一時コンテキスト、Xvfbを使用する。Xvfbの例は `xvfb-run -a -s "-screen 0 1600x1100x24 -nolisten tcp"`。ffmpeg、ffprobe、Xvfb、xauth、xdpyinfo（x11-utils）の有無とバージョンを確認し、XServer接続確認後に起動する。
2. 既存の通常画面・Viewport Gateを実行する。1440×900は検証済みPC条件。実ViewportのスクリーンショットとX11画面を照合して入力矩形を特定する。ブラウザ枠・アドレスバー・別画面を含めない。元動画を事後Cropして通常画面扱いにしない。
3. 以下はPR #49で用いた録画設定の例。DISPLAY_RECTには実測したDISPLAYと座標、SIZEには実Viewport寸法、DURATION_SECONDSには対象の演出を含む短尺時間を設定する。変数は実測値に置換し、OUTPUTは一時作業領域の未使用パスとする。音声はこの設定では取得しない。

```bash
ffmpeg -hide_banner -loglevel warning -n \
  -f x11grab -framerate 30 -video_size "$SIZE" -draw_mouse 0 \
  -i "$DISPLAY_RECT" -an -c:v libx264 -preset ultrafast \
  -tune zerolatency -crf 23 -bf 0 -pix_fmt yuv420p \
  -threads 2 -enc_time_base 1:1000 -fps_mode passthrough \
  -t "$DURATION_SECONDS" "$OUTPUT"
```

4. 録画開始後に操作前の状態を残し、対象の正規入力を送る。PR #49は `Input.synthesizeScrollGesture` のmouse入力・preventFling=trueを使用した。4320px/s、720px、開始0.8秒、復帰4秒、7秒録画はゼンレスゾーンゼロの探索条件であり共通設定ではない。実際のscrollYと終点、演出の完了を確認する。手動録画との構図差はViewport/ブラウザ枠/DPRの違いを明示し、対象要素の実座標または視覚ランドマークの正規化位置・占有率を照合して補正量を求める。予備観測は別コンテキストで行い、初回固有演出を温めない。操作距離を再設定して再録画し、終了状態の主役の見切れ・固定UI・対象領域を実画像で確認する。単一ランドマークの一致を画面全体の一致と扱わない。
5. 操作ログ、実Viewport、URL/終了URL、録画日時、取得方法、バージョン、Cookie・遮蔽状態、実際の音声有無を記録する。必要な比較でのみrAF・scrollY・SystemInfo等を計測する。操作時刻と動画PTSが同期していない場合は操作時刻をManifestへ転記せず、triggerは録画内で観測できる操作または同期済みログに限定する。

## 3. 録画品質Gate

- 元MP4/WebMを無加工で保持し、実ファイルのHash、寸法、時間、フレーム数、音声有無を確認する。 `python tools/dynamic_analysis.py --clip <local.mp4> --output <scratch>` と既存取込Validatorを用いる。既存の30秒・20 MiB・1920×1080相当・最大辺1920px・1,800フレーム・2〜12サンプル上限を変更しない。
- フレーム間隔は実PTSから計測する。非増加PTSは既存Gateで拒否。30fpsの期待間隔は約33.3ms。PR #49の実測はp95=34ms・最大36ms。これは比較用の参考値で、全サイトの保証や新しいValidator閾値ではない。演出区間の大きな空白、連続する重複・欠落、異常停止を実画像で確認する。静止中の重複と実際の描画欠落は区別する。CFR表示や動画FPSだけでは合格にしない。必要なら元動画全フレームの縮小ROI差分・連続近静止区間・表示状態順をプログラムで計測する。ROI/閾値/区間/時刻基準は比較前に定義し、意図的停止と描画欠落の候補を分ける。全フレームをAIに送らず、既存サンプル上限を守る。
- 操作前・途中・停止後・終了状態の画像を確認し、主役の見切れ、意図しない位置、読み込み・遮蔽、演出順・主要状態の欠落を判定する。可能なら実動画を連続再生し、基準録画と同じ操作・表示状態で比較する。再生ツールの動作・デコード・再生側Drop計測だけでは連続視聴確認としない。人間または動画対応Agentが実際に連続映像を確認した対象Hash・範囲・判定を記録し、視聴できない場合はplayback_reviewed=false・未検証とする。品質不足は再取得またはBLOCKED。未検証をPASSとしない。
- 音声・BGM・SFXを分析する場合は、実際に音声を収録できる別の適切な方式と試聴を必要とする。無音の動画から音声を推定しない。
- 取得失敗を補間・重複フレーム追加・時刻修正・早送り・仮想時間生成・DOM/CSS変更で隠さない。決定論的再構成を実時間録画として登録しない。Native CDPはVFRと時刻整合・描画負荷を再検証した場合に限り代替候補とする。
- 元動画・必要な一時ログ・比較画像は期限付きArtifact等に留める。正式Runに必要な素材だけを既存CLIで登録する。ユーザーの手動基準動画は明示許可なしにRepositoryやCIへ送らない。トークン/保存予算・恒久取得基盤の拡張には事前承認を得る。

## 4. 検証済みの範囲

[PR #49](https://github.com/DarumaPPAP/DesignMemory/pull/49) / [Workflow](https://github.com/DarumaPPAP/DesignMemory/actions/runs/47188626367)。固定HEAD `001e0758ddede4e5c46a385071b6f21ca4bf1d2b214638b1892702f481d9cec0`。Chromium 159系、SwiftShader（GPU compositing/rasterization/video encode/decodeはdisabled_software）、ゼンレスゾーンゼロPC、各2試行。X11 H.264 30fpsは210フレーム、実効29.9986fps、p95=34ms、最大36ms、非増加PTS=0、inspect 2/2 PASS。緑色パネル出現後1.1秒の観測区間で手動33フレーム/最大33.334msに対しX11 33フレーム/36ms。Native 30fpsは標準解像度で23.99〜25.77fps、同区間最大66.63〜99.97ms、inspect 1/2 PASS。ユーザーは今回の録画に肯定的な評価を示した。

これは時間間隔の改善と次回の取得候補を支持する。最終構図には差が残り、実描画の完全な一致、他サイト・Mobile・Hover/Click・音声・GPU実機・AI独立精度は未検証。取得方式の全面的な採用判定ではない。必要な方式比較は[比較検証規約](../../../../docs/dynamic-analysis.md#取得方式ai分析品質の比較検証)に従う。過去の不採用実験を既定方式に戻さず、新たな根拠がある場合のみ比較候補とする。
