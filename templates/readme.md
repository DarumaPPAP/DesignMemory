# 登録テンプレート

資料のレイアウト契約です。Web登録ではCLIが対応するMarkdownを生成します。仮値・空セクション・説明コメントを登録データへ残しません。

| テンプレート | 登録先 |
|---|---|
| [source-template.md](source-template.md) | 出典・プロジェクトの `<source>_index.md` |
| [reference-template.md](reference-template.md) | 個別リファレンスの `<source>_<page>.md` |
| [creation-template.md](creation-template.md) | 成果物の `<project>_<creation>.md` |
| [knowledge-template.md](knowledge-template.md) | 知識資料の `<document>.md` |
| [analysis-template.md](analysis-template.md) | 対応する `*_analysis_index.md` |
| [page-analysis-template.md](page-analysis-template.md) | ページ別の `*_<genre>.md` |
| [design-knowledge-template.md](design-knowledge-template.md) | タイトル直下の `<source>_<genre>.md` |

Metadata v2は文書末尾の折りたたみ表のみ。値はインラインJSONで型を保持します。実登録時は実データのある節のみを生成します。テンプレート内の画像・リンク・仮値は説明用です。

[登録規約](../docs/library-structure.md)

分析テンプレートはレイアウトの説明用。実際のWeb分析は tools/analyze.py が観測Manifestから生成し、仮値を残さない。詳しくは [分析規約](../docs/visual-analysis.md)。

分析テンプレートは4ジャンル別のMacro/Meso/Micro。Layout Map、Wireframe、要素マップ・切り抜きはCLI生成、旧分析は履歴として保持する。

動的分析のManifest例：[dynamic-analysis-template.json](dynamic-analysis-template.json)。入力録画と実測値で置換すること。例自体は資産・分析結果ではない。
