# 動的デザイン分析

[説明書の目次](docs_index.md) / [前の章](visual-analysis.md) / [次の章](design-knowledge.md)

## 対象と完了条件

対象は登録済みWebページでユーザーに保存許可のある短尺の通常画面録画。登録先のdevice=pcにはcapture.device=desktop、device=mobileにはcapture.device=mobileのみ許可する。静的画像のv3を置き換えない。独立ジャンル・Evidenceフォルダを増設しない。UI・Effect・Layout・Visual Designの責務に従い、動的要素を一つの主ジャンルに分類する。

- UI：操作・状態変化・Motion・Feedback・ナビゲーション。
- Effect：VFX、SFX、Screen Effect、映像Transition、操作連動演出。
- Layout：操作に伴う領域構成の変化。
- Visual Design：キービジュアルや背景等の時間的変化。

正常画面確認のCookie状態は静的登録と同じ absent / rejected / necessary-only / closed / accepted（Cookie同意のみ）を許容する。拒否・必須Cookie優先、専用一時ブラウザ内の正規UI操作に限り、同意操作だけでは正常画面承認としない。認証・規約等への同意は対象外。

対象は録画済みローカル素材の取り込みと観測の記録。Playwrightや画面録画による取得自動化、音声収録の自動化、音声認識、Easingフィッティング、操作ログの自動同期、全画面の自動状態探索は行わない。時間軸は先頭動画フレームのbest effort PTSを0 msとする。整数msは丸め値であり、入力遅延・描画フレーム・音声時刻の精密測定ではない。

## 保存契約

analysis_index.mdのrunsにanalysis_version:4、recipe_version:1、coverage:recorded-sequenceを追加。temporal_manifestに元動画のHash・URL・取得日時・Device・取得方法・通常画面確認・連続再生確認・終了時URL・試聴可否・サンプル番号・操作・各要素の状態観測・解釈・応用・制約・限界。mediaに元動画パス・Hash・寸法・長さ・音声有無・フレーム数・先頭PTS。derivedはサンプル番号・時刻・元動画とフレーム画像のHash。

同じページのassets/に元動画analysis-rNN-recording.mp4または.webmとanalysis-rNN-frame-NNNN.pngを置く。再分析時は同じ元動画を参照する。元動画バイトは無加工。動的Runは静的登録Assets表・capture_status・latest_captureを変更しない。RunはタイトルIndexで「別録画」として分類する。

## 時系列観測と制限

1 Run = 1録画、最大30秒・20 MiB・1920×1080相当・最大各辺1920px・1,800フレーム。2〜12サンプルを選ぶ。録画の全体を見たうえで、開始前・途中・終了後など重要なフレームを選ぶ。観測範囲と未観測事項を明示。各要素に2以上の状態が必要。操作を記録していないならtriggerはnull。録画終了時URL（end_url）は実測した同一originのURL、未記録ならnull。遷移先を推測しない。playback_reviewedがfalseなら連続再生は未観測と明示する。操作の時刻は録画基準で記録済みログまたは画面上の観測に限定する。
 
音声の有無はffprobeで確認する。音声観測は開始・終了msと観測文を持ち、試聴区間を示す。SFXの内容は実際の試聴が必須。audio_reviewedは人間または音声を扱えるAgentの申告であり、CLIは試聴そのものを検証しない。音声の厳密な同期・Mix・内部実装は断定しない。観測された時間区間と実装の正確なDuration/Easingを区別する。

## 検証

登録Validatorはファイル所有・SHA-256・フレーム寸法・Manifestとサンプルの対応を確認する。分析Validatorは元動画を再probeし、サンプル番号とPTS時刻を照合、同じフレームを再decodeしてRGBピクセルを比較する。FFmpegの異なるDecoder・バージョンでRGB変換差が生じる場合は同じ環境で再検証し、差を黙認しない。ツールのバージョンを検証報告に記載する。第三者メディアの処理は隔離環境で実施し、入力サイズ・時間上限を超えた場合はBLOCKED。これらはセキュリティサンドボックスの代替ではない。

同一Manifestの再適用でUNCHANGED、別Manifestの元動画再利用、改変フレーム拒否、音声なしの音声観測拒否、範囲外のサンプル・操作・未確認録画拒否、静的Runとの共存を検証する。意味的な分析の妥当性は実動画・実フレーム・実音声との照合が必要。

参考：[FFmpeg ffprobe](https://ffmpeg.org/ffprobe.html) / [FFmpeg](https://ffmpeg.org/ffmpeg.html) / [Playwright video recording](https://playwright.dev/docs/videos)。
