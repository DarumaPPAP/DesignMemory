# Webリファレンス登録

[説明書の目次](docs_index.md) / [前の章](library-structure.md) / [次の章](visual-analysis.md)

## 登録の対象と役割

- 静的取得は [designmemory-web-capture](../.agents/skills/designmemory-web-capture/SKILL.md) の責務。取得済みPNGとManifestを正式登録Skillに渡す。新規状態別素材は既存role契約に収まらなければ一時資料とし、分析や録画は登録の責務外。
- Web専用登録Skillを .agents/skills/designmemory-register-web/ に置く。Agent Skills標準のname/descriptionと参照ファイルを使用する。Codex以外では自動認識を前提とせず、WorkではSKILL.mdを明示して実行する。
- 指定URL単位。関連ページの候補提示は行ってよいが自動登録しない。
- 対象端末で最下部までスクロール分割取得後、先頭へ戻ってFull Pageを原則取得（Full Page First + Detail Capture）。短いページは先頭が全体を兼ねる。Native取得不能時は理由を報告し同一Detailから検証付き合成を試す。両方式が不能なら全体Layout品質Gate未達としてDetailを保持。動画の自動取得・HTML/CSS/JS一括保存は対象外。
- capture_web.py はPlaywrightによる取得補助。Mobileプロファイル、表示安定待機、横方向範囲・PNG寸法の照合、幾何学変動時の限定再試行を行う。実画像を渡せる別のブラウザでも可。
- designmemory.py は共通検証、Web登録、UUID・SHA-256・重複検出。AIは意味判断と目視、PR、報告を担当する。
- 取得エラーは隠さず、画像がない場合はURL_ONLYを明示する。
- 実データの保存構造は案3だけ。小文字の命名と末尾Metadata v2を使用する。Web以外の登録Skillは追加しない。

## 操作

[Skill本体](../.agents/skills/designmemory-register-web/SKILL.md) / [CLIの使い方](../tools/readme.md)

## 検証

合成PNGによる単体テストと実際のURL取得・画像確認を区別する。登録時はCLIの結果、実画像、Git差分を確認し、実物確認なしに成功としない。

公式参照: [Agent Skills Specification](https://agentskills.io/specification)、[OpenAI CLI installation / Skill path](https://developers.openai.com/api/reference/cli)、[Playwright screenshots](https://playwright.dev/python/docs/screenshots)。

## 通常画面の取得Gate（必須）

[通常画面の取得手順](../.agents/skills/designmemory-register-web/references/normal-page-gate.md) を各Viewportで実施する。Cookie案内・初回告知・読み込み途中・別ページを通常画面として登録しない。Capture専用一時コンテキストでは正規UIの拒否・必要最小限を優先し、なければCookie自動同意を許可する。非必須告知だけ閉じる。Cookie以外の規約同意・年齢確認・DOM改変・認証回避は禁止。capture_web.pyの出力はpendingで、そのまま登録できない。最終PNGの目視・Hash・最終URLに紐付くvisual_reviewが必須。未解消画像を除外し、対象端末の範囲不足はPARTIAL、画像なしは明示URL_ONLYまたはFAILED。旧資産は維持し、通常画面の確認記録がないものを承認済みと扱わない。

## 縦長ページ

[スクロール取得規約](../.agents/skills/designmemory-register-web/references/scroll-capture.md)を必須化。各PNGの実測範囲から最新一式の連続性を計算し、対象端末のViewportで末尾まで揃った場合のみCAPTURED。固定UIを保持し、未取得範囲を報告する。旧画像を今回の不足補完に使わない。

Full Pageの取得状況と従来のスクロール範囲判定は別に報告する。安全予算・撮影順序・例外条件は[スクロール取得規約](../.agents/skills/designmemory-register-web/references/scroll-capture.md)を参照。

登録・取得はdevice必須。PC/Mobileは同一URLでも別Resource・別Indexを使用する。
