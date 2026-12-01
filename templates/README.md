# 登録テンプレート

[登録規約](../docs/library-structure.md) で許可された案3の登録先にだけ、以下のMarkdownをコピーして実データに置き換えます。案1・案2・案4・混在方式へのコピーや、独自の保存先・階層の追加は禁止です。テンプレートはサンプルであり、実リソースの検索・集計対象外です。

| テンプレート | コピー先 | 必要性 |
| --- | --- | --- |
| [source-template.md](source-template.md) | サイト・作品・プロジェクトの index.md | 新しい出典・プロジェクトの作成時 |
| [reference-template.md](reference-template.md) | ページ・画面・演出の index.md | 外部リファレンス |
| [creation-template.md](creation-template.md) | 成果物単位の index.md | 自分の制作物 |
| [knowledge-template.md](knowledge-template.md) | 資料単位の index.md | 他者の思想・ノウハウ |
| [analysis-template.md](analysis-template.md) | リソース直下の analysis.md | 任意。AI分析を保存するとき |

個別リソースは index.md が必須です。出典・プロジェクト型では親の index.md も必須です。assets/ は実ファイルがある場合に作成し、analysis.md は分析を実施したときに追加します。画像・動画・実装サンプル等のファイルは assets/ 直下に保存します。個別リソース直下に独自のフォルダや別の分析ファイルは追加しません。

ひな形の null、空文字、コメントは登録時の指示に従って置き換えます。実物の取得に失敗した場合は、URLのみの登録として明示します。好きな理由の記述は不要です。
