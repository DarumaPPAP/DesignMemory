---
name: designmemory-web-analyze
description: Analyze registered DesignMemory Web screenshots at macro layout, meso group and micro element levels with real image crops, layout maps, wireframes, evidence-grounded texture, nuance and transferable design techniques. Use for static or dynamic analysis of registered Web references, only after the complete planned material set has been verified, not capture, registration, generic browsing, design generation or owner preference inference.
---

# デザイン分析 — Layout / UI / Effect / Visual Design

実物を言語の代替にしない。まず画面全体の構成（Macro）、次に領域間の関係（Meso）、最後に具体的な要素（Micro）を分析し、画像と説明を対応させる。静的分析はWebの登録済みPNG、動的分析は登録済みWebページの短尺録画に対応する。

## 開始条件（必須）

[Design Discovery Log](../../../docs/design-discovery.md)は分析候補・収集計画の追跡補助であり、根拠画像・動画・Runの代替ではない。Gate通過後に実素材を比較し、Variantと発生条件、観測事実・仮説を区別して既存4ジャンルの該当要素へ記録する。

[資料完了Gate](references/material-gate.md) を正式な分析開始前に実行する。計画または必須資料が不足している場合はBLOCKED。Gate通過前は観測・解釈の分析本文やRunを生成しない。新規録画は [designmemory-web-record](../designmemory-web-record/SKILL.md) の責務であり、分析Skillで録画しない。

## 手順

動的分析のみの依頼では手順1〜2で対象と登録状態を確認した後、下記の「動的デザイン分析（v4）」へ進む。静的v3の新規Runを必須としない。

1. 対象ブランチ・固定HEAD、AGENTS.md、docs/library-structure.md、docs/visual-analysis.mdを確認。未Merge資産の検証は指定ブランチを用い、作業ブランチを作る。
2. 指定リソースの個別資料と実画像を開く。対象端末の登録画像を観測する。取得済み実物のみを使い、URL_ONLYはBLOCKED。登録・分析Validatorを実行。
3. [全体Layout分析](references/layout-observation.md)に従い、最新の承認済みFull PageをMacroの主根拠にして対象端末のページ全体を分析する。DetailはMeso/Micro・固定UIの根拠として用いる。各保存画像の領域・グリッド・余白・階層・重なりを座標付きで分析し、領域間の関係を抽出する。続いて[要素の観測方法](references/visual-observation.md)に従い具体的な要素を選定。各要素の画像内座標を元PNGのピクセルで特定し、形状・質感・表面処理・装飾・配色・文字・レイヤーなどを観測する。分類でなく要素名を見出しにする。
4. [保存手順](references/analysis-record.md)に従ってanalysis_version: 3 Manifestを作成。各要素に主ジャンルgenre（layout / ui / effect / visual-design）を指定し、観測、ニュアンス、応用方法、制約を揃える。tools/analyze.py append --material-scope <scope.json> をdry-runして --apply。CLIが実PNGからLayout Map・Wireframe・番号付き要素マップ・切り抜きを生成する。
5. 生成した全マップと全切り抜きを実際に開いて、番号、位置、領域凡例、前後関係、要素の範囲、説明が一致するか確認。Wireframeに未観測の画面を補完しない。ずれや不足はPR提出前に隔離作業環境で修正し、確定したManifestから作り直す。旧Runは消さない。
6. 登録・分析Validator、同一Manifest再適用、Git差分を確認。元画像・登録Metadata・本人評価は不変。許可変更は対象の分析Index・ジャンル別分析Markdown・タイトルIndexのページ別分析欄、初回または旧形式移行時の登録資料への分析リンク、分析派生PNGのみ。
7. [C案テンプレート](../../../templates/readme.md)と照合。genre-v2の具体的要素・領域・演出名のH2、観測・解釈・応用のH3/H4、画像・元Runリンク、分析対象一覧・取得制約を確認する。観測していないPalette値やAnatomy番号・状態を作らない。人間が画像と分析を容易に対応づけられるか、一般論を除いてもその資料固有の技法が残るかをレビュー。確認した根拠と限界を報告しPRを作成。Mergeしない。

## 禁止

- 画像を見ずに分析、分類ラベル起点の長文表、一般的なUI原則だけの記述。
- Cookie案内などをサイト本来の主役と混同すること。掲載ゲーム内UIとWeb UIを混同すること。
- 静止画から動き・Easing・操作・内部実装・作者意図を断定すること。実測なしの正確な色値、フォント名、素材名の断定。
- 元画像の変更・AI再生成・別リソースへの複製、本人評価や登録Metadataの変更、分析派生画像の登録資産への混入。
- CLIを迂回した保存や、画像未確認の成功報告。

## 縦長ページ・取得履歴

latest_capture・capture_reviews・capture_geometry・scroll_coverageを確認。最新の通常画面を使い、旧遮蔽状態を通常Homeとしない。対象端末のFull Pageと先頭・途中・末尾のDetailを照合する。全体Macro Runでは有効なFull Pageを先にevidenceへ含め、全高座標からLayout MapとWireframeを生成する。1Run最大8画像。対象端末の素材だけを根拠にする。短いページは先頭が全体を兼ねる。scroll-stitch-v1のFull Pageは全体Layout専用の合成観測として明示し、固定UI・時刻・細部の根拠はDetailを使う。Full Page取得不能時は全体Layout品質Gate未達、理由とDetailの観測範囲を明記し、未観測部分を補完しない。縮小全体画像だけから質感を推測しない。長いページの詳細はセクション単位のRunへ分割し、全体Macro Runと各詳細RunのID・範囲を報告する。全体Macro Runは分析IndexからLayoutの該当Runへ直接移動して確認する。固定UIの反復とセクションの反復を区別する。

## 主ジャンルの判定

Layoutは全体・領域間の構成。UIは操作対象・情報表示・状態・反応、Effectは視覚・聴覚の演出、Visual Designは操作対象でないキービジュアル・背景・グラフィック・世界観。形状・質感・配色・Motion等は観点であり独立ジャンルにしない。Macro/MesoはLayout、overviewはVisual DesignへCLIが生成。個別要素は1つの主ジャンルに置き、同じ観測文を重複保存しない。静止画で観測できない動的な情報は記述しない。分析IndexのRunと既存assets/を根拠とし、空のジャンル資料は生成しない。

## 参照時の品質

タイトルIndexからジャンルと取得世代を選び、必要時に tools/read_analysis.py で要素名を検索し、指定Runだけ取得する。最新取得のRunであっても全ページ範囲を観測済みとは限らない。旧取得と混在するRunを現在の画面として断定しない。新規v3描画はrecipe_version:4の番号配置を目視確認する。

## 動的デザイン分析（v4）

[動的観測手順](references/dynamic-observation.md) を使用する。録画は取得済みかつGateで検証済みの元動画を使う。不足時はBLOCKEDとして録画Skillへ引き継ぐ。対象の表示状態と実フレームを確認し、録画品質Gate未達の動画は正式Runに使わない。取得済みの適切な元動画があれば再取得しない。静的v3はそのまま維持。元動画を実際に観測し、必要な場合に音声を試聴できる環境でのみ記述する。時系列の状態、Trigger、UI Motion、Feedback、画面演出、VFX、SFX、Transitionは実録画と操作記録に紐付ける。動画を直接取得できない環境ではフレーム観測の範囲を明示し、映像の連続挙動・音声の推定を禁止する。録画入力の許可変更は元動画・CLI生成フレーム・分析Index・ジャンル別資料・タイトルIndexのみ（初回分析リンクは既存規則）。登録Assets・静的取得範囲・本人評価は変更しない。

分析対象は `web/<device>/<source>/<page>`。端末別にRunと資料を作る。PC/Mobile比較を求められた場合も別Runを参照して比較する。静的Runのresponsive欄に別端末の観測を混在させない。録画deviceは登録先と一致させる。

動的取得方式の選定・比較検証では [取得方式・AI分析品質の比較検証](../../../docs/dynamic-analysis.md#取得方式ai分析品質の比較検証) と[動的観測手順](references/dynamic-observation.md#取得方式解析品質の比較検証を行う場合)を使用する。入力操作の忠実性・録画品質・独立正解に対するAI精度・解析しやすさ・コストを別々に判定する。不採用素材を正式Runとして保存せず、未観測項目をPASSにしない。
