# 開発メモ

[説明書](docs_index.md) / [テンプレート](../templates/readme.md)

このページは実装変更の経緯・未実装の課題・検証計画を管理する。恒久的な仕様は各章とAGENTS.mdに記載する。移行記録を正式な利用手順と混在させない。

## 2026-12-02 — 資料書式とフォルダ整理

| 項目 | 状態 |
|---|---|
| PC/Mobileの独立管理・登録ライブラリ初期化 | PR #20。ユーザー承認の一度限りのデータ初期化。以後は旧素材を保持 |
| C案（Visual Analysis型） | PR #21。書式見本はtemplates/に集約。temp/の見本と旧重複Markdownテンプレートは除去 |
| CLI生成・ValidatorのC案対応 | genre-v2生成・旧genre-v1検証互換を実装 |
| indexes/ | 実体・生成処理なし。READMEと参照を削除。ライブラリ内Index・read_analysis.pyは維持 |
| 実サイト再登録・分析 | 登録初期化後の新書式でのE2Eは未実施 |

前の作業で学園アイドルマスターの既存20技法を4ジャンルへ統合したが、PR #20の初期化後のライブラリに残っている技法ではない。旧コミットはGit履歴に残る。過去資料を新しい登録済み資料として扱わない。

## C案の実装・運用検証

- 既存のManifest・UUID・Run ID・素材Hash・描画Recipe・端末分離を維持する。
- 具体的な技法・領域・演出名を主見出しとし、根拠Runへのリンクを維持する。現在の `#run-N`、旧genre-v1本文との互換性を検証する。
- 新旧の同一観測データから生成する資料を比較し、欠落・重複・意味的階層・画像と説明の対応を確認する。
- Metadata v2の型・所有関係・全リンク、登録・分析Validator、同一Manifestの重複防止、静的v3・動的v4の両方をテストする。
- GitHub表示の実物確認、検索正確性、実入力・出力Token、修正往復を検証する。Token削減や品質向上は実測前に断定しない。

## 将来の検討事項

既存の機能で不足が確認できた場合に、自動収集・再分析・検索高度化・MCP・Web Portal等を検討する。新規のトップレベルフォルダは実装・用途が確定してから承認を得て追加する。
- Design Branching：感性・知性・経験が重要な判断で衝突した際、各判断を優先する比較可能なDemoを生成し、本人の選択と適用条件を経験として蓄積する。性能等の必須要件を満たす範囲で比較する。
- 参考技術： [ECC](https://github.com/affaan-m/ECC)、[Graphify](https://github.com/Graphify-Labs/graphify)、[book-to-skill](https://github.com/virgiliojr94/book-to-skill)、[AI-reads-books-page-by-page](https://github.com/echohive42/AI-reads-books-page-by-page)、[TencentDB-Agent-Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory)。設計上の参考であり、依存関係として採用したものではない。

## 運用上の未検証

録画・音声の自動収録、実サイトでの動的分析E2E、C案の実サイトCLI出力・GitHub上の表示品質は、実際に検証した結果を別途記録する。登録ライブラリの初期化後は、過去の実URL検証結果を現在の登録状態と混同しない。

## 2026-12-03 — 統合後のC案実装

PR #21をMerge（基点 `a4ee2799e078cfc9ec15c07997dfe6efc1f4e057ec415ee501c7cf164ddae0ac`）。新規分析はgenre-v2として直接Manifestから生成。古いRunのデータ・素材・IDを保ち、genre-v1は従来の生成結果を照合する。同じManifestでは再生成を強行せず、初回・新規追加で新書式を生成する。C案のサンプルを実分析に転用しない。表示設計は合成見本なので、実サイトの表示とToken計測は引き続き実運用検証で行う。

## 2026-12-03 — Capture品質改善

PR #23で読み込み途中、Mobile幅不一致、Cookie案内を検出。取得時Gate・端末プロファイル・表示安定待機・限定再試行を追加。既存Manifest/Metadata/資料構造・画像枚数上限を維持。当初はCookieの不明な同意を操作しなかった。ユーザー承認により、専用一時コンテキストでのCookie自動同意（拒否・必須Cookie優先）に変更。既存cookieにacceptedを追加し、目視承認は必須。実サイトの再検証結果は実施した範囲のみPRに記録する。

## 2026-12-03 — 静的分析の実運用改善

Zenlessの正式登録・静的分析で発見したネイティブFull Pageの状態差、縦長図の番号、Layout表示量、派生PNG容量を改善。取得時のDetail照合を追加し、不一致Full Pageのみ除外。新規v3静的Runはrecipe 4。縮小プレビュー・原寸Crop・可逆PNG、完全同一のMacro/Meso記述の表示重複除去。旧Run・元PNG・登録Metadata・保存構造・Manifest項目は変更しない。Token実測は別途。

## 2026-12-04 — Capture Plan 起点への再設計（検討中）

ユーザー方針：Home URLを起点に必要な静止画・録画・操作範囲を計画し、計画内の必須資料がすべて揃い品質確認を終えるまで正式なデザイン分析を禁止する。計画のための探索・取得候補の観測と、正式な分析Run生成は区別する。新規の動画録画はLocal Codex（OBS + WGC）を必須とし、計画・静的取得・取込・分析はChat/Workでも実行可能な構成を目指す。ここでの記載は開発課題であり現行mainの実装・正式仕様変更ではない。

### 探索・取得計画の精度向上（将来の自己改善ループ）

- URL一覧だけでなく、同一URL内のUI状態・操作・遷移を探索対象にする。候補はDOM・アクセシビリティ情報・CSS/イベント情報・実画面を組み合わせて抽出する。Hover enter/leave、pointer move、Click/Press、Scroll、Tab/Carousel、Menu/Modal、画面遷移、初回Load/Loader、遷移中の遮蔽・演出、戻る操作、MobileのTap/Swipeなどを観点とする。操作は公開ページの安全な通常UIに限定する。
- Playwrightのlocator.hover()/page.mouse.move()による入力は実装候補。Hoverの候補発見と再現は別課題。座標依存・連続軌跡・滞在時間・ネスト・動的生成・イベント委譲・Canvas/WebGL・iframe/Shadow DOM・独自JSアニメーションの漏れ、ブラウザ内ポインターとOSカーソルの不一致を検証する。必要時のみ実OS入力を比較する。擬似クラスの強制や時刻変更で正式素材を生成しない。
- 画面遷移・Loadingは開始前から終了後まで録画対象とし、URLが不変でも状態変化を記録する。初回と再訪の状態差を分ける。意図したLoaderを異常な読み込み途中の静止画と混同しない。ロードや演出の完了をnetwork idleや固定待ちだけで断定しない。
- 初期版では完全網羅を保証しない。探索範囲、候補、実施した操作、未探索・未取得理由、重複として省略した根拠を記録する。必須資料の不足・取得失敗は分析をBLOCKEDとする。計画から項目を黙って削除して完了扱いにしない。探索漏れが判明した場合は計画改訂・不足取得・再Gateを行う。
- 将来は人間による指摘（見落としたHover、遷移、Load、演出範囲など）と独立した正解を基に、探索ルール・収集計画の候補を評価・改善する。既知の状態遷移を持つfixture、実サイトの手動操作を基準に候補Recall/Precision、誤検出、不要動画数、必須素材の取得率、操作再現性、視覚品質、時間・Token・保存bytesを計測する。自己評価のみで採用せず、未使用の検証サイトでも回帰を確認する。自己改善ループの実装や自動Mergeは今回対象外。

### 設計・検証時の注意

計画はユーザーが許可した範囲（主要ページ・端末・状態・操作）で有限にし、サイト全体や全ての状態の完全網羅を主張しない。既存C案の正本は templates/（旧temp/は除去済み）。静的v3・動的v4の既存契約、UUID・素材Hash、旧Run、保存/AI入力予算を維持する方針。計画の保存単位、登録とGateの関係、異なるページ間の遷移録画の所属、必須項目の範囲・除外承認、GateのCLI強制方法は正式設計時に確定する。現行の同一origin/1 Run=1録画の契約と通常画面確認に注意する。録画方式比較の成果は元MP4を必須とし、視覚的な優劣を最重要とする。

参考（設計調査、依存採用ではない）：
- [Crawljax / state-flow graph](https://github.com/crawljax/crawljax)
- [Mesbah et al., Crawling Ajax-Based Web Applications through Dynamic Analysis of User Interface State Changes (2012)](https://doi.org/10.1145/2109205.2109208)
- [Playwright Locator.hover](https://playwright.dev/docs/api/class-locator#locator-hover) / [Mouse.move](https://playwright.dev/docs/api/class-mouse#mouse-move)
- [Chrome DevTools Recorder — hoverの手動追加](https://developer.chrome.com/docs/devtools/recorder/reference)
- [Document.getAnimations](https://developer.mozilla.org/en-US/docs/Web/API/Document/getAnimations)

## 2026-12-08 — Website Skill基盤と録画検証PR整理

- [#62](https://github.com/DarumaPPAP/DesignMemory/pull/62) の探索精度・将来改善課題と [#63](https://github.com/DarumaPPAP/DesignMemory/pull/63) のフラット4 Skillを正式mainに反映。現状はAgent運用の資料完了Gateであり、正式Plan Schema・CDP探索・CLI強制Gate・統括Agent・汎用録画CLIは未実装。ゲーム等は別Workflowとして後日検討。
- ユーザー承認に基づき検証専用PR #43–49, #52–54, #56–61（16件）はMergeせずClose。ブランチ・コミット・PRの比較履歴は削除しない。Actions Artifactは保存期限の制約がある。試験コード・一時素材をmainへ混入させない。
- [#55](https://github.com/DarumaPPAP/DesignMemory/pull/55) の旧X11既定・代替Backend候補は採用せず、構図補正、描画と録画負荷の分離、全フレーム診断、連続視聴の判定を新 [録画品質診断](../.agents/skills/designmemory-web-record/references/quality-diagnostics.md) に移植する。旧資料は固定SHAで参照可能。現行はLocal Codex / OBS WGC限定。実機再検証はこの変更の範囲外。

## 2026-12-08 — 探索例外からデザインアイデアを発見する

[検証PR #64](https://github.com/DarumaPPAP/DesignMemory/pull/64) の学マス状態再現診断を起点に、ユーザーが「ランダムにキャラクターが配置されるのは仕様として良いアイデア」と提案。探索時の差分を除去対象だけとせず、技術的な課題とデザイン候補の両方として記録する。

- 観測根拠：[診断結果](https://github.com/DarumaPPAP/DesignMemory/pull/64#issuecomment-7510700850)、[修正結果](https://github.com/DarumaPPAP/DesignMemory/pull/64#issuecomment-7511108370)、[品質改善CI](https://github.com/DarumaPPAP/DesignMemory/actions/runs/48030356593)。新規Context間で `a#footer_link` のhrefが変化。公開HTMLの確認から同originのキャラクター詳細リンクと判明。品質改善版では1件のreplay mismatchに探索対象内外のhref分類差を確認した。実際の表示画像の比較、ランダム選出の実装・確率・作者意図は未検証。
- 発見候補：フッターの可変キャラクター紹介。共通構成に変化を付ける手法の仮説。再訪間の実画像・領域・表示内容・リンク対応の比較を今後の取得計画候補とする。動画の要否は発生条件を観測して決める。
- [発見記録の運用](design-discovery.md)、[Discovery Log](../templates/design-discovery-log.md)、[Capture Plan](../templates/capture-plan-template.md)を整備。PoCの実装と切り離した規約・書式の更新。Libraryの新規ジャンル・保存構造・正式Runは追加しない。自動発見記録とPlan生成は後続の実装課題。

## 2026-12-09 — Capture Plan Schema v1（PRレビュー対象）

#65 Merge後のmainから計画Schema・承認記録・Validator・合成例・回帰テストを追加する。State Explorerの検証専用 #64 は取り込まない。DevelopmentEvidence DV-20261209-001 の採用判定はCONDITIONAL。Capture / Record、Material Gate CLI、Skill統合、E2Eは後続。検証結果は当該PRのCIで確認する。詳細は[Capture Plan v1](capture-plan.md)。

## 2026-12-09 — 探索・計画生成（Phase 2）

#66 Merge後にState Explorerの探索本体を正式CLIへ移植し、固定サイト・PoC実験Runnerから分離する。Discovery LogとCapture Plan v1の未承認候補を生成し、全候補のDisposition・実GraphのHashとPointerを保持する。[正式化の契約](state-explorer.md)を参照。旧PoCの結果はDevelopmentEvidence DV-20261209-001（CONDITIONAL）の履歴として維持。新HEADのCI結果は当該PRで確認する。実サイト再検証と収集・Material Gate・Skill統合は別途。

## 2026-12-09 — 資料収集・完了判定（Phase 3）

#68 Merge後のmainから承認済みCapture Planの静止画取得と録画引継ぎ・実ファイル照合・分析CLIの開始Gateを実装する。固定Schema・Library・録画Backendは維持。[収集・Material Gate](material-collection.md) が現行契約。旧PoCの実測は再利用判定に用いない。既存CIと新規小規模Fixtureで検証し、実サイト・実機録画・統括Skill検証は後続。

## 2026-12-09 — 統合・実運用検証（Phase 4）

#69 Merge後のmainから [統括Workflow](web-workflow.md) と専門Skill接続を整備する。新規の録画Backend・Library構造・汎用実行基盤は追加しない。合成Fixtureで工程間の接続を検証する。実サイト・実機・独立した分析品質レビューは [実運用検証手順](web-workflow-validation.md) に従い、未実施時は未完了とする。実サイトDNS解決・Chromium実行ファイル・Windows OBS環境が現Chat環境に不足するため、当該実測は別環境で必要。固定HEADのCI結果はPRで確認する。
