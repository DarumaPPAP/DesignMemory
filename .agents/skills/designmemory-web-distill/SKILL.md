---
name: designmemory-web-distill
description: Consolidate verified page-level DesignMemory Web visual analyses into reusable title-level design techniques organized by Layout, UI, Effect and Visual Design. Use after analysis to add or update source design knowledge, not for capture, page analysis, design creation or owner preference inference.
---

# デザイン知識の抽出・統合

実物・ページ別分析・タイトル別知識を分離する。Webのみ対応。分析済みページを増やすことと、技法を増やすことは別の作業である。

## 開始条件

完成・検証済みのWeb分析Runだけを利用する。新規分析が資料不足でBLOCKEDの場合は知識化で迂回しない。既存の検証済みRunは根拠を再確認して参照可。Distillで追加のデザイン分析や録画を行わない。

## 手順

1. 最新の対象ブランチ・固定HEADを確認し、AGENTS.md、[登録規約](../../../docs/library-structure.md)、[知識統合規約](../../../docs/design-knowledge.md)を読む。登録Validatorと分析Validatorを実行する。
2. 対象タイトルのIndex、既存ジャンル資料、対象ページのジャンル別分析と分析IndexのRun Metadataを確認する。根拠となる実画像・Crop・Layout Map・Wireframeを実際に開く。未分析ページや遮蔽された領域は根拠にしない。
3. 既存技法のID・意味・適用条件を確認し、同じ技法なら根拠と必要な差分だけ追記する。異なる場合のみ新しいIDを作る。タイトル全体で共通と断定せず、確認済みページの範囲を明記する。
4. [テンプレート](../../../templates/template_ui.md)に従い、タイトル直下の該当ジャンル資料を手動更新する。代表画像は既存PNGへの相対参照。H2に技法名、H3に「観測した特徴」「抽出した技法（解釈）」「応用方法」「適用上の注意」「根拠」をこの順で記載し、ページ・Run・画像SHA-256を記録する。旧形式は既存データの読み取り互換のみ。分析Indexへの根拠リンクと既存派生画像を必須とし、必要に応じて同じ根拠Runのジャンル資料へ固定アンカー（#run-N-item-M）でリンクする。画像の再保存・再生成やページ分析のコピーは禁止。
5. タイトルIndexの「デザイン知識」に存在するジャンル資料だけをリンクする。登録Metadataを変更しない。
6. 全リンク、根拠の所属・Hash、ID重複、過度な一般化、既存資料の保持を確認する。登録Validator、分析Validator、単体テストを実行し、Git差分をレビューしてPRを作る。Mergeしない。

## 統合のルール

- 探索時の[発見候補](../../../docs/design-discovery.md)は正式な分析Runと実素材が確認できた場合のみ技法に統合する。Variantと発生条件は観測範囲・適用上の注意に残し、発見IDだけを根拠にしない。

- 1技法1正本。同じ説明を別ジャンルに複製しない。別の技法として表面・形状などを扱う場合は責務を分け、必要に応じてジャンル資料へ相互リンクする。
- 新規ページで同じ技法を確認しただけなら、同じ項目の根拠を増やす。条件や例外が異なれば本文へ短く追記する。矛盾は消さず明示する。
- ページ1件の技法も固有の技法として保存できる。複数ページで確認しても全タイトル共通とは限らない。
- Web UI・掲載ゲームUI・イラスト等の範囲を混同しない。作者の意図、本人の好み、実装方式、静止画からの動きの断定は禁止。
- 元分析は証拠であり、DistillはAIの知識整理。実行履歴の正本はページ分析IndexのRun。新規Runが追加されても旧根拠を自動で差し替えない。

初期版では意味の重複判定と統合編集をAgentが担当する。CLIは構造と根拠を検証し、分析の妥当性や意味的な重複を自動判定しない。

長いページでは最新の通常画面とセクション別の全分析Runを確認する。旧告知表示中の分析は別状態の根拠として扱い、通常Homeの知識へ無条件に統合しない。未観測区間は明記する。

Full Page First: Layoutの全体構成に関する技法は、最新の全体Macro Runに属するFull Page由来のLayout Map / Wireframeを優先。UI・Visual Designの個別要素はDetail由来のCropを優先。Full Page未取得時は観測範囲を限定し、全ページの共通構造と断定しない。全体Macro Runと詳細Runを照合し既存Run/画像を参照する。

正式ジャンルは layout / ui / effect / visual-design。主ジャンル1つに技法を保存し、Texture・Material・Motion・Typography等は観点として扱う。Effectの時間変化、SFX、操作反応は静止画だけで断定しない。根拠リンクはページの *_analysis_index.md と同Runの既存派生画像を使用し、タイトルIndexのページ別分析から該当ジャンルへ移動する。

動的技法を統合する場合はv4 Runの代表フレーム・元動画・時系列観測へのリンクを揃える。動画や音声を確認できない場合はその未観測範囲を明記し、静止画に基づく分析と混同しない。

タイトル別知識はPC/Mobileで独立。対象端末のsource_id・Resource UUID・Runだけを使用し、別端末の根拠を混在させない。
