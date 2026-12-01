---
name: designmemory-analyze
description: Analyze registered DesignMemory Web screenshots element by element with real image crops, numbered visual maps, evidence-grounded visual characteristics, texture, nuance and transferable design techniques. Use for analysis or reanalysis of registered visual references, not registration, generic browsing, design generation or owner preference inference.
---

# デザイン分析 — Element First

実物を言語の代替にしない。画像と説明を一対一に対応させ、デザインを構成する具体的な要素から分析する。Webの登録済みPNGのみ対応。

## 手順

1. 対象ブランチ・固定HEAD、AGENTS.md、docs/library-structure.md、docs/visual-analysis.mdを確認。未Merge資産の検証は指定ブランチを用い、作業ブランチを作る。
2. 指定リソースの個別資料と実画像を開く。Desktop/Mobileが存在する場合は両方を観測。取得済み実物のみを使い、URL_ONLYはBLOCKED。登録・分析Validatorを実行。
3. [観測方法](references/visual-observation.md)に従い、全体の特徴を把握して具体的な要素を選定。各要素の画像内座標を元PNGのピクセルで特定し、形状・質感・表面処理・装飾・配色・文字・レイヤーなどを観測する。分類でなく要素名を見出しにする。
4. [保存手順](references/analysis-record.md)に従ってanalysis_version: 2 Manifestを作成。各要素内に観測、ニュアンス、応用方法、制約を揃える。tools/analyze.py append をdry-runして --apply。CLIが実PNGから番号付きマップ・切り抜きを生成する。
5. 生成した全マップと全切り抜きを実際に開いて、番号、位置、要素の範囲、説明が一致するか確認。ずれや不足はPR提出前に隔離作業環境で修正し、確定したManifestから作り直す。旧Runは消さない。
6. 登録・分析Validator、同一Manifest再適用、Git差分を確認。元画像・登録Metadata・本人評価は不変。許可変更は対象分析Markdown、初回のみ登録資料への分析リンク、分析派生PNGのみ。
7. 人間が画像と分析を容易に対応づけられるか、一般論を除いてもその資料固有の技法が残るかをレビュー。確認した根拠と限界を報告しPRを作成。Mergeしない。

## 禁止

- 画像を見ずに分析、分類ラベル起点の長文表、一般的なUI原則だけの記述。
- Cookie案内などをサイト本来の主役と混同すること。掲載ゲーム内UIとWeb UIを混同すること。
- 静止画から動き・Easing・操作・内部実装・作者意図を断定すること。実測なしの正確な色値、フォント名、素材名の断定。
- 元画像の変更・AI再生成・別リソースへの複製、本人評価や登録Metadataの変更、分析派生画像の登録資産への混入。
- CLIを迂回した保存や、画像未確認の成功報告。
