---
name: designmemory-register-web
description: Register public website URLs and actual visual references in the DesignMemory library, including screenshots, source identity, metadata, duplicate detection, validation and a registration PR. Use when the user asks to save, add, register or update a website or webpage in DesignMemory; not for game, book, standalone video, generic browsing or design creation.
---

# Webリファレンス登録

DesignMemory の Web 専用登録Skill。指定URLのページを既存登録CLIで正式保存する。静的取得は専門Skillを使用し、登録・分析の責務は分離する。サイト全体を自動登録しない。

## 必須手順

1. Repositoryのルートを特定し、最新main・未Merge PR・AGENTS.md・docs/library-structure.mdを確認する。登録用の独立した作業ブランチを使う。規約と templates/ のC案レイアウトを参照し、案3以外を許さない。サイトIndexは画像なし・Home優先の導線を確認する。個別資料はCLI生成の代表画像・実在するジャンルへのリンク・取得素材・取得情報を確認し、見本素材や空見出しを登録しない。
2. [designmemory-web-capture](../designmemory-web-capture/SKILL.md) に静的取得・目視確認を委ね、既存形式の取得Manifestと元PNGを受け取る。適切な取得済み素材があれば再取得せず、対象端末・URL・Hash・確認記録を照合する。追加状態素材は既存role契約に収まらない場合に正式登録しない。
3. 全PNGを開き、遮蔽・読み込み途中・別ページを除外。画像ごとの visual_review を実画像Hashと最終URLに紐付ける。未確認・遮蔽された画像はManifestのassetsに残さない。[登録手順](references/registration.md) に従って取得Manifestを準備し、Repositoryの tools/designmemory.py register-web を実行する。UUID・ハッシュ・保存先・重複処理をAIの手計算や独自実装で代替しない。
4. 再登録時は既存の分析Index・ジャンル別資料・タイトル知識とRunを保持する。タイトルIndexのページ別分析への直接リンクをCLIで維持する。[検証手順](references/verification.md) に従い、実画像を目視し、CLIの終了状態、Git差分、登録対象と素材を確認する。取得不能を成功と報告しない。
5. 登録差分だけをPRにする。Mergeしない。同一URL・同一素材で差分がなければPRを作らない。PR作成手段がなければ変更済みと主張せず、実際の状態を報告する。

## 制約

- Webの登録先は library/references/web/<device>/<source>/<page>/ のみ。
- 取得・保存の許可、公開範囲、秘密情報に注意する。認証・CAPTCHA・アクセス制限を回避しない。
- Cookie案内や告知で遮蔽された状態を通常Home等として登録してはならない。正規UIで解消できなければ取得失敗として扱う。Cookie以外の規約同意・年齢確認・ログイン操作、認証・アクセス制限の回避、DOM/CSSの非表示化は禁止。
- URLのみ登録は許されるが、個別資料に理由を残し、明示的に URL_ONLY と報告する。
- AI分析、動画自動録画、HTML/CSS/JS一括取得、他種別の登録、Search/Analyze/Applyは今回の責務外。
- 本人の嗜好は明示された場合のみ記録する。外部素材・分析・嗜好を混同しない。

命名・可読性・末尾Metadata v2は必須。意味のあるsource_slug/page_slugとpage_labelを設定し、確認できたカテゴリを付与する。

Webのdeviceは `pc` / `mobile`。指定が両端末なら別々に撮影・登録する。各Manifestにdeviceを明記し、PCはdesktop系role、Mobileはmobile系roleだけを使用する。同一URLでもID、Index、取得状態、分析、Distillは別管理。指定なしは両端末を別々に登録する。
