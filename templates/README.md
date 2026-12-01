# 登録テンプレート

以下のMarkdownを対象フォルダにコピーし、実データに置き換えます。テンプレートはサンプルであり、実リソースの検索・集計対象外です。

| テンプレート | コピー先 | 必要性 |
| --- | --- | --- |
| [source-template.md](source-template.md) | サイト・作品・プロジェクトの index.md | 新しい出典・プロジェクトの作成時 |
| [reference-template.md](reference-template.md) | ページ・画面・演出の index.md | 外部リファレンス |
| [creation-template.md](creation-template.md) | 成果物単位の index.md | 自分の制作物 |
| [knowledge-template.md](knowledge-template.md) | 資料単位の index.md | 他者の思想・ノウハウ |
| [analysis-template.md](analysis-template.md) | リソース直下の analysis.md | 任意。AI分析を保存するとき |

基本は index.md だけで登録可能です。assets/ は実ファイルがある場合に作成し、analysis.md は分析を実施したときに追加します。空の分析・実装フォルダは生成しません。

ひな形の null、空文字、コメントは登録時の指示に従って置き換えます。実物の取得に失敗した場合は、URLのみの登録として明示します。好きな理由の記述は不要です。
