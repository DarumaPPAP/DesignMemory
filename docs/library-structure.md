# ファイル構造・登録規約

[説明書の目次](docs_index.md) / [前の章](design-principles.md) / [次の章](web-registration.md)

## 物理構造（必須）

Source & Page First（案3）を唯一の正式な保存構造とする。Webのみ Device → Source → Page とする（PC/Mobileの独立登録）。

```text
library/
├── library_index.md
├── references/
│   ├── references_index.md
│   ├── web/pc/<source>/<page>/
│   ├── web/mobile/<source>/<page>/
│   ├── game/<source>/<screen-or-scene>/
│   ├── graphics/<source>/<work>/
│   └── video/<source>/<work-or-scene>/
├── creations/<project>/<creation>/
└── knowledge/<document>/
```

分類フォルダに `<folder>_index.md`、出典・プロジェクト直下に `<source>_index.md`、個別リソース直下に `<source>_<page>.md` を必ず置く。Knowledgeのみ資料自体が個別リソースであり、`<document>/<document>.md` とする。

```text
web/
├── web_index.md
├── pc/
│   ├── pc_index.md
│   └── bluearchive/
│       ├── bluearchive_index.md
│       └── home/
│           ├── bluearchive_home.md
│           ├── assets/
│           │   └── desktop.png
│           ├── bluearchive_home_analysis_index.md
│           ├── bluearchive_home_layout.md
│           ├── bluearchive_home_ui.md
│           ├── bluearchive_home_effect.md
│           └── bluearchive_home_visual-design.md
└── mobile/
    ├── mobile_index.md
    └── bluearchive/
        ├── bluearchive_index.md
        └── home/
            ├── bluearchive_home.md
            └── assets/
                └── mobile.png
```

- 個別リソース直下は個別Markdown、任意の assets/、Webでは分析Indexと4ジャンルのうち内容が存在する分析Markdownのみ。旧 *_analysis.md は移行前の読み取り互換に限り、Indexと併存禁止。他種別の分析形式は変更しない。
- assets/ は実ファイルがある場合だけ作成し、直下に格納する。空フォルダ・空分析は作らない。
- 案1（Category First）、案2（Source Firstのカテゴリ分割）、案4（ID起点）、混在方式、独自例外は禁止。登録分類はMetadataと参照用Indexのみ。タイトル別デザイン知識の所定ジャンル資料は例外でなく、以下の明示規約に従う補助資料。UUIDは識別子であって保存階層ではない。
- 管理用の docs/、templates/、schemas/、.agents/skills/、tools/ は登録先ではない。構造変更にはユーザーの明示承認が必要。

## 命名

- 全フォルダは小文字の意味のある半角英数字・ハイフンで命名する。
- ファイル名は小文字。標準名 AGENTS.md と SKILL.md のみ例外。ルート index.md は全体ナビゲーション専用。READMEは readme.md。
- 一覧は `<folder>_index.md`、個別資料は `<source>_<page>.md`、Web分析は同じstemに `_analysis_index.md` と `_<genre>.md`。ファイル名と表示タイトルを分離する。
- Webはサイト・ページ名を短く識別可能な名前にする。HTML Title全体は original_title に保存。URL fragmentは意味のある名前を使用できる。query・fragmentを勝手に削除して別ページを統合しない。
- HashはMetadataで管理。フォルダ衝突時に限り安定した接尾辞を使う。最初の画像は desktop.png、mobile.png、desktop-full.png を基本とし、異なる画像の追加時は上書きを防ぐためHash付き名を使う。既存ID・素材・本人評価は維持する。

## Markdownのレイアウト

サイトIndexはサイト名・原典リンク・登録ページ一覧、ページ別分析Index・各ジャンルへの直接リンクと主な分析対象、存在するタイトル別デザイン知識への案内に専念する。サイトIndexでは画像を埋め込まず、実画像・代表画像は個別資料で表示する。Home（ホーム）が存在すれば登録ページ一覧・ページ別分析ともに先頭とし、表示名から判定してURL由来のフォルダ名に依存しない。その他のページは安定したフォルダ名順とする。ページ名そのものを個別資料へのリンクとし、対象端末の取得状態・取得範囲を表示する。

個別資料は簡潔なタイトル、サイト一覧/原典へのリンク、実物のプレビュー（ある場合のみ）、取得情報、任意の評価・補足・分析リンクの順。テンプレートの作業指示、空見出し、仮値を生成しない。取得不能の理由は個別資料に保持する。画像がないときはプレビューを生成しない。

本人の嗜好・観測事実・AI推論・作者の主張を区別する。嗜好を言語化させることや分析の作成は必須ではない。

## Metadata v2（唯一の正本）

各出典Index・個別資産は文末に初期状態が閉じた `<details>`、`<summary>Metadata / 登録情報</summary>`、2列表、必要に応じてAssets表を持つ。閉じタグが文書末尾であること。先頭YAML Front Matterは禁止。上位ナビゲーションやテンプレートは資産の検索対象ではない。

表の値は型と特殊文字を安全に保持するためインラインJSON（バッククォート内）とする。パイプ、バッククォート、HTML特殊文字はJSON Unicode escapeで表現する。Assets表の列は path / role / sha256 / captured_at / viewport の順。素材なしは表を省略する（空配列として解釈）。

| フィールド | ルール |
|---|---|
| schema_version | 整数 2 |
| kind | source / reference / creation / knowledge |
| id | 全登録エントリで一意な固定UUID v4 |
| title | 空でない簡潔な表示名 |
| source_id | reference / creation に必須、親のUUID |
| domain | sourceに必須、web / game / graphics / video / creation |
| source_url | 原典URL。WebはHTTP(S)必須 |
| device | Webのsource/referenceに必須。pc / mobile。親フォルダ・親Metadataと一致 |
| registered_at | 個別資産の初回登録日時（ISO 8601、timezone付き） |
| page_label / original_title | Webの簡潔なページ名 / 元の取得タイトル |
| categories / tags | 確認できる分類・検索語（文字列配列）。不明な視覚特徴を捏造しない |
| favorite | true / false / null。本人の判断のみ |
| related_ids | 関連ID配列 |
| requested_urls | Webの指定URL履歴（文字列配列） |
| capture_status | 保存素材の状態：CAPTURED / PARTIAL / URL_ONLY |
| capture_notes | 取得時の制約・失敗理由の履歴（文字列配列）。URL_ONLYでは必須 |
| assets | Assets表から解釈した実ファイルの配列 |
| version / author | creation / knowledgeの任意情報 |

Assetsのpathは当該資料からの相対パス assets/<filename> のみ。sha256は実ファイルのバイト列から計算した64桁小文字16進数。captured_atはISO 8601またはnull、roleはWebではdesktop/mobile/desktop-scroll-NNN/mobile-scroll-NNN/desktop-full/mobile-full、viewportはwidth/heightの整数を持つJSON objectまたはnull。GitオブジェクトIDとは区別する。SHA-256一致は同一バイト列を意味し、類似画像判定ではない。別ページの同一画像を理由に出典を統合しない。

## 更新・分析・検索

再登録は既存URL・ID・素材・人間の評価を保持する。異なるキャプチャを追加し、分析の対象Hashを保持する。AI分析は対応する *_analysis_index.md と内容のあるジャンル資料をCLIで生成する。分析主体・モデル・日時・対象・観点を記録し、観測と推論を分離する。

サイトIndexはCLIでページ資料から生成する。検索はライブラリ内のIndexと選択的参照CLIを使う。正本は個別Markdownと実物。専用の横断検索フォルダ・Evidence複製は作らない。原典の思想と要約・応用を区別する。

第三者素材は、依頼された公開Webのデザイン研究・非公開Library登録の範囲で必要な通常画面・操作録画を取得する。対象地域・サービスに適用される公開利用条件と明示的な制限を確認し、既知の法令上の制約を守る。個別許諾の記載がないことだけで通常取得を停止しない。確認日・参照先・対象用途・判明した制限を記録し、許諾や適法性を断定・捏造しない。取得と非公開保存は区別し、具体的な禁止・制約に該当する行為のみ除外する。保存不能ならURLのみと理由を記録し、他の作業を継続する。具体的な適用上の問題が未解決なら該当行為のみ保留し、個別許諾取得を一律に要求しない。権利者・公式窓口への問い合わせ・送信は別途明示依頼なしに行わない。アクセス制限を回避せず、秘密情報・認証情報・個人情報を登録しない。非公開保存は公開・再配布・共有拡大を許可しない。大容量素材・外部Storageの方針は別途決定する。

## 検証

命名・構造・Metadata・ID・親子関係・assetの存在・Hash・取得状態を `python tools/designmemory.py validate` で検証する。実画像の内容、リンク、資料品質とGit差分はAgentが確認する。規約違反・未検証を成功と報告しない。

登録済みWebの分析記録は [分析規約](visual-analysis.md) に従う。分析Indexのkindはanalysis、ジャンル資料のkindはpage-analysis。resource_idは既存資産IDであり、新規資産ではない。Index末尾Metadataのrunsに固定根拠と履歴を一元管理し、各ジャンル資料はrun_idsのみ参照する。分析のために登録Metadataや画像を変更しない。分析CLIによる検証も実行する。

### 分析派生画像（Webのみ）

案3の assets/ 直下に CLI生成の analysis-r<run番号>-*.png を許可する。登録Assets表ではなく、対応する分析Indexのruns[].derivedを唯一の正本とする。元画像を変更・上書きせず、由来と座標・SHA-256を記録する。未登録・未所有の派生画像は禁止。登録状態や資産数に算入しない。分析用サブフォルダは作らない。

分析v3では同一の assets/ 直下に Layout Map と Wireframe（analysis-r<run番号>-<evidence>-layout-map.png / -wireframe.png）も許可する。分析Runに帰属し、元画像・領域座標・描画レシピ・SHA-256を保持する。旧Runはそのまま維持する。詳細は[分析規約](visual-analysis.md)。

## タイトル別デザイン知識（Webのみ）

[知識統合規約](design-knowledge.md) に従い、タイトル直下の `<source>_<genre>.md`（layout / ui / effect / visual-design）を許可する。ページ資料・分析・assetsは案3を維持する。知識資料は kind:design-knowledge の補助資料で登録エントリ数に含めない。実物・ページ別分析のRunへの参照を必須とし、画像を重複保存しない。タイトルIndexに存在するジャンルだけを案内する。

## Web通常画面の確認記録

新規Web画像の登録には、各最終PNGに対する visual_review（state:normal / sha256 / url / cookie / overlay / note）が必要。cookieは absent / rejected / necessary-only / closed / accepted（Cookie同意のみ）を許容する。登録後は個別Metadataの capture_reviews に登録画像相対pathをキーとして保存する。旧資料に存在しない場合は通常画面未確認として扱い、既存ID・画像・分析は維持する。旧資料のcapture_statusはroleの存在を表すだけで、通常画面承認を保証しない。詳細は[通常画面の取得Gate](../.agents/skills/designmemory-register-web/references/normal-page-gate.md)。

## Webスクロール画像

assets/直下に desktop-scroll-001.png / mobile-scroll-001.png 等、原則取得するdesktop-full/mobile-fullを許可（短いページは先頭を兼用、取得不能時は理由を報告）。capture_geometry（path→実測y/document_height）、latest_capture（最新の一式）、scroll_coverage（Viewport別連続範囲）を個別Metadataに記録する。新規のcapture_statusは最新一式のみで算出。対象端末のViewportの連続範囲が末尾まで揃う場合CAPTURED。旧素材は証拠として保持する。Native Full Pageが不正な場合に限り、同一取得一式のDetailによる検証付きscroll-stitch-v1合成を同じfull roleで許可する。capture_reviews[path].compositionにmethod・元Detail SHA-256のsources・絶対CSS yのcutsを記録し、Validatorで画素を照合する。Nativeとは区別して表示し、元Detailを維持する。

取得素材はFull Pageを先に表示し、その後にViewport別Detailを並べる。C案の代表画像付きポータル表示は[テンプレート](../templates/home/template_home.md)を参照する。登録CLIは代表画像、存在する分析ジャンルへの直接リンク、Full Page、Detail、取得情報の順に生成する。代表画像は同じギャラリーで重複埋込せずリンクする。元録画は分析リンク欄の「録画・Motion」に同一素材を一度だけ掲載し、Runの所有関係を維持する。旧genre-v1では対応するジャンル資料のRunアンカーへ、genre-v2では分析IndexのRunアンカーへリンクする。Full PageとDetailは同じ取得一式。既存Metadata・ID・Hash・CAPTUREDの範囲判定を維持する。

## 動的分析（Webのみ）

既存の登録済みページに限り、analysis_version:4 のRunを分析Indexへ追記する。元動画 `assets/analysis-rNN-recording.mp4` または `.webm` と、対応する `analysis-rNN-frame-NNNN.png` を許可する。Runのmediaとderivedが唯一の所有記録。録画は登録Assets・静的取得状態とは分離し、同じ元動画の再分析は既存動画を参照する。フレームの時刻は実際の動画フレームPTSから算出する。新しいフォルダ・ジャンルは作らない。[動的分析規約](dynamic-analysis.md) を参照。

## Web端末分離

- sourceの識別キーは(device, origin)、pageは(device, 正規化済み最終URL)。同一URLでもPC/Mobileで別UUID・別Metadataを持つ。IDは全体で一意。
- `pc` はdesktop系role、`mobile` はmobile系roleのみ。Full Page・Detail・動画・分析・タイトル別知識も端末内に閉じる。別端末の取得不足は当該端末の状態に影響しない。
- 端末Indexにはその端末のサイトだけを掲載。Web IndexはPC/Mobileの入口。旧web/<source>/<page>は新規登録不可。比較は両資料への参照で行い、既存Runを混在させない。
- 再登録では旧素材を保持する。
