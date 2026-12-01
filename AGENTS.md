# DesignMemory — 作業規約

- 作業前に [基本方針](docs/design-principles.md) と [登録規約](docs/library-structure.md) を読む。
- [登録規約](docs/library-structure.md#物理構造必須) の Source & Page First（案3）だけを正式な保存構造とする。案1・案2・案4・混在方式は禁止。カテゴリは Metadata と参照専用Indexに限る。
- 出典・プロジェクトと個別リソースの所定階層、ファイル名、配置を厳守する。AI Agent は独自の保存ルート、カテゴリフォルダ、ID起点フォルダ、分析分割などの例外を作らない。規約に収まらない場合は登録を中止し、ユーザーの明示承認による規約変更を先に行う。
- 登録は [templates](templates/README.md) を使う。テンプレート自体は登録・検索対象に含めない。
- Resource ID は固定 UUID v4。実ファイルの内容ハッシュは SHA-256（64桁小文字16進数）。GitのオブジェクトIDとは区別する。
- 本人の嗜好、観測事実、AIの解釈、制作者本人の主張を混同しない。不明情報は捏造しない。
- 元データを意図せず変更・削除しない。差分とリンクを確認する。
- 外部素材の保存・利用条件を確認し、公開や再配布の許可を推測しない。秘密情報や認証情報を登録しない。
- 変更はPRで提示し、ユーザーの承認なしにMergeしない。
- Web登録は [.agents/skills/designmemory-register-web/SKILL.md](.agents/skills/designmemory-register-web/SKILL.md) と tools/designmemory.py を使い、validateを通す。CLIを実行できない場合は独自手順で登録済みとせず、制約を報告する。他の登録Skill、検索・分析・活用は後続作業。
