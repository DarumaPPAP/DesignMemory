# 動的観測手順

1. 固定HEAD、AGENTS.md、登録規約、動的分析規約、対象登録資料を確認する。[資料完了Gate](material-gate.md) 通過済みの元録画のみを使う。不足時は [録画Skill](../../designmemory-web-record/SKILL.md) に引き継ぎBLOCKEDとする。録画は対象ページの正規UI操作によって取得する。Cookie案内・初回告知・認証・個人情報・保存権利を確認する。静的登録と同じ専用一時ブラウザのCookie方針（拒否・必須Cookie優先、Cookie同意のみ accepted 可）を使用する。通常画面の実画像確認は必須。対象操作以外の映像や個人情報は含めない。録画開始・終了、Viewport、デバイス、操作の記録、実際の音声収録可否を明示する。未確認・未録画を成功としない。
2. 元動画を保存し、実際の動画を視聴する。音声を扱える場合は必要な区間を試聴する。静止フレームしか確認できない場合、連続的な挙動・音声は未観測とし、音声の記述をしない。動画取得・試聴の自動化は現行CLIにはない。録画は別Skillの一時作業として実施され、正常画面・表示状態・録画品質を確認してから取り込む。
3. tools/dynamic_analysis.py --clip <local.mp4> --output <scratch> で実フレーム番号とPTS由来のmsを確認する。必要なら別の空のoutputに --frames を指定して開始前・途中・終了後・再操作等の重要なフレームを抽出する。元動画を加工・AI生成しない。
4. 各要素をLayout/UI/Effect/Visual Designのいずれかに割り当てる。実際の状態変化、操作との時刻関係、見える移動・Scale・Opacity・色・Mask・粒子等を記述する。時間は選択したフレームの観測区間。正確なDuration/Easing・Shader・音の内部パラメータは推定と明記する。Triggerは録画で見えた操作または同期済みの実操作ログのみ。因果関係が不明ならnull。
5. templates/dynamic-analysis-template.json をコピーし、実resource_id・固定source_commit・元動画SHA-256・実URL・録画日時・通常画面review・観測したサンプルと操作に置換。playback_reviewedは連続再生を確認できたときだけtrue。終了時URLを観測した場合はend_urlに同一originの実URL、未観測はnull。audio_reviewedは試聴できたときだけtrue。音声観測はUI/Effectのみ、開始・終了msと観測文（start_ms/end_ms/statement）を記録し、観測できなければnull。limitationsは必須。各サンプルは少なくとも一つの状態から参照する。
6. tools/analyze.py append --material-scope <scope.json> --manifest <json> --clip <local.mp4> をdry-runし、--applyで保存。既存Run・登録Metadata・画像・本人評価を保持する。時系列の各フレームと原動画の対応、ジャンル資料、タイトルIndexの別録画Runを目視確認する。
7. 登録Validator、分析Validator、同一Manifest再適用、Git差分を確認し、確認した結果のみ報告してPRを作る。FFmpeg/ffprobeのVersionと録画・試聴・操作ログの実施状態を報告する。Mergeしない。

## 取得方式・解析品質の比較検証を行う場合

[比較検証規約](../../../../docs/dynamic-analysis.md#取得方式ai分析品質の比較検証) に従う。正解・評価単位・合格条件を先に固定し、取得方式とAI入力表現の比較を分離する。実操作の滑らかさ、実フレームの忠実性、Precision/Recall、状態順・時刻誤差、分析の再利用性、追加観測回数・時間・実トークン・容量を記録する。候補名と正解を隠した独立分析・根拠照合を行い、連続再生未確認・未同期・未計測の項目は未検証とする。#40/#41の不採用素材は負例としてのみ使用し、正式Runには登録しない。既存の保存・入力予算を変更しない。
