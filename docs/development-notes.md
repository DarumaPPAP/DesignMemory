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
