# Web登録Skill

## 決定

- Web専用登録Skillを .agents/skills/designmemory-register-web/ に置く。Agent Skills標準のname/descriptionと参照ファイルを使用する。Codex以外では自動認識を前提とせず、WorkではSKILL.mdを明示して実行する。
- 指定URL単位。関連ページの候補提示は行ってよいが自動登録しない。
- 対象端末で最下部までスクロール分割取得後、先頭へ戻ってFull Pageを原則取得（Full Page First + Detail Capture）。短いページは先頭が全体を兼ねる。取得不能時は理由を報告しDetailへフォールバック。動画自動取得・HTML/CSS/JS一括保存は延期。
- capture_web.py はPlaywrightによる取得補助。実画像を渡せる別のブラウザでも可。
- designmemory.py は共通検証、Web登録、UUID・SHA-256・重複検出。AIは意味判断と目視、PR、報告を担当する。
- 取得エラーは隠さず、画像がない場合はURL_ONLYを明示する。
- 実データの保存構造は案3だけ。小文字の命名と末尾Metadata v2を使用する。Web以外の登録Skillは追加しない。

## 操作

[Skill本体](../.agents/skills/designmemory-register-web/SKILL.md) / [CLIの使い方](../tools/readme.md)

## 検証

合成PNGによるユニットテストを用意する。実際のURL取得・WorkでのSkill認識・画像ファイル取得・GitHubへのバイナリ反映は次段階のE2Eとする。実物確認なしに成功としない。

公式参照: [Agent Skills Specification](https://agentskills.io/specification)、[OpenAI CLI installation / Skill path](https://developers.openai.com/api/reference/cli)、[Playwright screenshots](https://playwright.dev/python/docs/screenshots)。

## 通常画面の取得Gate（必須）

[通常画面の取得手順](../.agents/skills/designmemory-register-web/references/normal-page-gate.md) を各Viewportで実施する。Cookie案内・初回告知・読み込み途中・別ページを通常画面として登録しない。正規UIの拒否・必要最小限・閉じる操作を優先する。自動同意・DOM改変・認証回避は禁止。capture_web.pyの出力はpendingで、そのまま登録できない。最終PNGの目視・Hash・最終URLに紐付くvisual_reviewが必須。未解消画像を除外し、対象端末の範囲不足はPARTIAL、画像なしは明示URL_ONLYまたはFAILED。旧資産は維持し、通常画面の確認記録がないものを承認済みと扱わない。

## 縦長ページ

[スクロール取得規約](../.agents/skills/designmemory-register-web/references/scroll-capture.md)を必須化。各PNGの実測範囲から最新一式の連続性を計算し、対象端末のViewportで末尾まで揃った場合のみCAPTURED。固定UIを保持し、未取得範囲を報告する。旧画像を今回の不足補完に使わない。

Full Pageの取得状況と従来のスクロール範囲判定は別に報告する。安全予算・撮影順序・例外条件は[スクロール取得規約](../.agents/skills/designmemory-register-web/references/scroll-capture.md)を参照。

登録・取得はdevice必須。PC/Mobileは同一URLでも別Resource・別Indexを使用する。
