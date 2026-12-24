# DesignMemory — 作業規約

- 作業前に [基本方針](docs/design-principles.md) と [登録規約](docs/library-structure.md) を読む。
- [登録規約](docs/library-structure.md#物理構造必須) の Source & Page First（案3、Webのみ端末階層を追加）だけを正式な保存構造とする。案1・案2・案4・混在方式は禁止。登録カテゴリは Metadata と参照専用Indexに限る。タイトル直下の所定ジャンル別知識資料は、[知識統合規約](docs/design-knowledge.md) に従う場合のみ許可する。
- 出典・プロジェクトと個別リソースの所定階層、ファイル名、配置を厳守する。AI Agent は独自の保存ルート、カテゴリフォルダ、ID起点フォルダ、分析分割などの例外を作らない。規約に収まらない場合は登録を中止し、ユーザーの明示承認による規約変更を先に行う。
- 資料の書式見本・Metadata例は [templates](templates/readme.md) に一元管理する。別のテンプレートフォルダ・一時フォルダをGit管理しない。WebはCLIのC案（Visual Analysis型）の生成処理を使用する。要素・領域・演出名をH2、観測・解釈・応用等をH3/H4とする。新規Runはgenre-v2、旧genre-v1は読み取り・検証互換。既存のRun・登録Metadata・素材は維持する。テンプレート自体は登録・検索対象に含めない。
- Resource ID は固定 UUID v4。実ファイルの内容ハッシュは SHA-256（64桁小文字16進数）。GitのオブジェクトIDとは区別する。
- 本人の嗜好、観測事実、AIの解釈、制作者本人の主張を混同しない。不明情報は捏造しない。
- 元データを意図せず変更・削除しない。差分とリンクを確認する。
- 公開Webの調査・撮影・非公開Library登録の依頼は、その範囲内の通常取得を委任する。個別の撮影・Capture Planの本人承認や権利者の個別許諾取得を既定の条件にしない。適用される明示的禁止・法令上の制約・アクセス制限を守り、該当する行為のみ除外して他の作業を継続する。権利者・公式窓口への問い合わせ・送信は別途明示依頼がない限り禁止。[素材利用規約](docs/library-structure.md)に従い、許諾を捏造せず、秘密情報や認証情報を登録しない。
- 開発検証のEvidence保存・CIは [開発検証Evidence・CI運用規約](docs/development-evidence-ci.md) に従う。生の開発検証成果物はGitに追加せず、検証前にDevelopmentEvidenceの既存結果を照合し、必要な成果を外部保管・参照する。正式Libraryの素材と分析根拠は従来規約を維持する。重量級の実サイト検証・録画比較・探索行列は通常CIに追加しない。既存必須検証の省略・CI回避・未確認の成功報告は禁止。
- 変更はPRで提示し、ユーザーの承認なしにMergeしない。
- Web全工程の依頼は [designmemory-web-workflow](.agents/skills/designmemory-web-workflow/SKILL.md) で統括する。専門Skillと既存CLIを再利用し、全対象計画の確定記録・資料完了Gate・実物レビュー・PR承認を維持する。単独依頼は既存Skillを使用する。
- Web静的取得は [designmemory-web-capture](.agents/skills/designmemory-web-capture/SKILL.md) を使用し、正式保存と分離する。新規録画は [designmemory-web-record](.agents/skills/designmemory-web-record/SKILL.md) に従うLocal Codex / Windows / OBS WGC限定。Chat/Workで録画しない。
- 新規Web分析は [資料完了Gate](.agents/skills/designmemory-web-analyze/references/material-gate.md) に従い、事前確定計画の全必須資料が実ファイル・品質確認済みとなるまで開始禁止。不足はBLOCKED。新規の正式計画は [Capture Plan v1](docs/capture-plan.md) のJSONと確定記録（委任または本人承認）を使用する。計画Validatorは実素材のGateではない。[収集・Material Gate](docs/material-collection.md) のCLIで全対象計画を再検証し、analyze.py appendには--material-scopeを必須とする。旧Run閲覧・回帰検証は維持。
- 公開Web探索・未承認計画候補の生成は [State Explorer](docs/state-explorer.md) を使用する。URL・端末・操作許可の明示範囲を守る。通常描画の公開HTTPSリソース・同一originの初期自動遷移は閲覧許可に含め、候補生成を取得承認・Material Gate成功と扱わない。
- Web探索で予期しない状態差・操作反応を発見した場合は[デザイン発見記録](docs/design-discovery.md)を使用する。技術課題とデザイン候補は独立判定し、正規化でVariantの根拠を失わない。Discovery Logは作業領域の候補記録であり、正式分析・Libraryへの登録・第5ジャンルの追加は禁止。収集計画への対応付けと確定記録、Material Gateを経て既存4ジャンルへ知識化する。
- Web登録は [.agents/skills/designmemory-register-web/SKILL.md](.agents/skills/designmemory-register-web/SKILL.md) と tools/designmemory.py を使い、validateを通す。CLIを実行できない場合は独自手順で登録済みとせず、制約を報告する。他の登録Skill、検索・活用は後続作業。

## 命名と資料品質（必須）

- AGENTS.md と SKILL.md 以外のファイル名、全フォルダ名は小文字。フォルダは意味のある英数字・ハイフン。サイト・プロジェクト・分類一覧は `<folder>_index.md`、個別資料は `<source>_<page>.md`（knowledge は `<document>.md`）、Web分析は `_analysis_index.md` と `_layout.md` / `_ui.md` / `_effect.md` / `_visual-design.md`。ルートの `index.md` は全体ナビゲーション専用。
- Hashは末尾Metadataで管理し、名前には原則含めない。実際に名前が衝突する場合だけ安定した接尾辞を許可する。画像の更新時は旧素材を維持する。
- Markdownは人間が読む資料。プレビューを先に置き、空見出し・テンプレートの指示コメント・捏造した評価を生成しない。Metadataは文末の初期状態が閉じた `<details>` 内の表を正本とし、先頭YAML Front Matterは禁止。
- サイトIndexは画像を埋め込まず、ページ一覧・分析資料への導線に専念する。Home（ホーム）が存在する場合は登録ページ一覧とページ別分析の先頭に置く。個別資料は実物・取得状態・制約・任意の評価を担う。URLのみの場合も理由を残す。全リンクと画像の存在、ID・SHA-256を検証する。

- 登録済みWebの視覚分析は [.agents/skills/designmemory-web-analyze/SKILL.md](.agents/skills/designmemory-web-analyze/SKILL.md) と tools/analyze.py を使う。実画像を確認できない場合は分析しない。観測・解釈・技法を分離し、本人評価と登録Metadataは変更しない。Runは対象の *_analysis_index.md に集約し、CLIがジャンル別分析を生成する。
- 新規静的Web分析は全体Layout・領域間の関係・個別要素の3層方式（analysis_version:3）を使用。元画像を変更せず、CLIによるLayout Map・Wireframe・番号付き要素マップ・Cropのみ assets/ 直下に追加できる。派生画像は分析Metadataのrunsで管理し、登録Assets・本人評価と混同しない。詳細は[分析規約](docs/visual-analysis.md)。

- 知識統合は [designmemory-web-distill](.agents/skills/designmemory-web-distill/SKILL.md) を使う。ページ分析・素材・登録Metadataを維持し、タイトル×ジャンルの技法を重複なく整理する。既存分析Runへの根拠参照と実画像を必須とし、本人評価は変更しない。
- 新規Web画像は[通常画面の取得Gate](.agents/skills/designmemory-register-web/references/normal-page-gate.md)必須。Cookie案内・初回告知等で対象画面が遮蔽されたPNGを通常ページとして登録しない。指定公開URLのCapture専用一時コンテキスト内ではCookieの自動同意を許可（拒否・必須Cookie優先）。認証・年齢確認・利用規約等への同意は対象外。各最終画像を目視し、visual_reviewをHash・最終URLに紐付ける。未解消画像は除外し、取得できたroleだけを報告する。旧画像に確認記録がない場合は通常画面承認済みと扱わない。

- Web取得では[スクロール取得規約](.agents/skills/designmemory-register-web/references/scroll-capture.md)必須。対象端末のViewportで先頭から末尾まで観測し、長いページの先頭のみをCAPTUREDとしない。固定UIを残し未取得範囲を明記する。

- Web取得・分析はFull Page First + Detail Capture。対象端末で実スクロール後に原則Full Pageを撮影、詳細画像を維持。短いページは先頭を兼用。Native Full Page不能時は同一Detailの検証付きscroll-stitch-v1を試す。両方式が不能なら全体Layout品質Gate未達と理由・範囲を報告する。全体LayoutはFull Page、個別UI・質感・固定UIはDetailを優先。

- Webの正式分析・統合知識ジャンルは Layout / UI / Effect / Visual Design の4つのみ。Motion・Texture・Material・Typography等は観点であり独立ファイルにしない。各要素は主ジャンルを1つ選択し、同じ分析本文を複製しない。実画像は既存assets/、Runの正本は分析Indexに置く。動的分析は登録済みWebページの目視確認済み短尺MP4/WebMに限定し、[動的分析規約](docs/dynamic-analysis.md) に従う。

- タイトルIndexのRun取得世代は最新登録セットとの照合結果を示す。ページ別・ジャンル別の代表要素から直接参照し、全MetadataをAIへ返す必要がない場合は tools/read_analysis.py を使う。新規v3は描画recipe_version:4。Map・Wireframeは縮小プレビュー、Cropは原寸。旧描画recipe_version:1/2/3は変更しない。

- 動的Run（analysis_version:4）は元動画とCLI生成フレームを同一assets/直下に保持し、既存分析Indexに追記する。静的Runはv3を維持。録画の時刻・操作ログ・試聴記録の根拠を区別し、画像だけから音声や動きの正確な時間を断定しない。録画・音声の適用される利用制限、個人情報・認証情報、正常画面を確認する。

- Webは `library/references/web/pc/<source>/<page>/` と `library/references/web/mobile/<source>/<page>/` のみ。端末別にsource・resource UUID、取得状態、分析、Distillを独立させる。登録Manifestのdeviceはpc/mobile必須。録画のdevice（desktop/mobile）は登録先と一致させる。別端末の素材・Runを混入させない。PC/Mobile比較は双方の資料を参照する比較作業として行い、一方のRunへ混在させない。既存ID・素材・Runを保持する。
