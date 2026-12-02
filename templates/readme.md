# 資料テンプレート

テンプレートは資料の役割・見出し階層・表示順序を固定するための契約です。登録データ・分析内容の正本ではありません。

## テンプレートを選ぶ

| 種類 | 目的 | 人間・Agent向けの記入例 | CLIの生成書式 |
|---|---|---|---|
| 端末Index | PC / Mobileのサイト一覧 | — | [端末Index](render/device-index.md) |
| サイトIndex | ページ・分析・知識への入口 | [サイト一覧](source-template.md) | [サイトIndex](render/source.md) |
| 個別ページ（Home等） | 実画像・取得情報・本人評価 | [ページ登録](reference-template.md) | [ページ](render/page.md) |
| 分析Index | ジャンル・Run・マップの検索 | [分析一覧](analysis-template.md) | [分析Index](render/analysis-index.md) |
| Layout | 全体構成・領域間の関係・配置 | [Layout](genres/layout.md) | [Layout書式](render/genre-layout.md) |
| UI | 具体的な操作対象・状態・反応 | [UI](genres/ui.md) | [UI書式](render/genre-ui.md) |
| Effect | 視覚・聴覚の演出・Transition | [Effect](genres/effect.md) | [Effect書式](render/genre-effect.md) |
| Visual Design | 背景・質感・イラスト・グラフィック | [Visual Design](genres/visual-design.md) | [Visual Design書式](render/genre-visual-design.md) |
| タイトル別知識 | 再利用できる技法の統合 | [Distill](design-knowledge-template.md) | Agent編集・Validator |
| 自分の成果物 | 制作物・実装・経験 | [成果物](creation-template.md) | 未対応 |
| 設計知識 | 他者の思想・ノウハウ | [知識](knowledge-template.md) | 未対応 |

## 共通規約

- [利用ガイド](template-guide.md)を参照。CLIは render/ の書式を読み、Manifestから表示を決定する。Agentは文章・観測内容を考え、書式を独自に組み立て直さない。
- 4ジャンル共通の部品は [Run](render/analysis-run.md) と [分析項目](render/analysis-item.md)。静的・動的分析とも同じ階層を使う。
- Metadata v2は文末の閉じた折りたたみ表。値はインラインJSONで型を保持する。CLIが付与するためrender/の本文テンプレートには重複させない。
- [動的分析Manifest](dynamic-analysis-template.json)は実測値で埋める。静的・動的分析の観測規約は[分析規約](../docs/visual-analysis.md)。
- 記入例、仮値、空の任意項目を登録資産にコピーしない。テンプレートは検索対象外。

[登録規約](../docs/library-structure.md)
