# デザイン分析Skill

## 責務

Visual Firstの原則を維持し、登録済みの実物に対するAI分析を補助資産として蓄積する。登録・検索・生成とは分離する。

初期版はWebの登録済みPNGに限定する。Motion、動画、操作、ソースコード解析、Knowledgeの抽出、本人の嗜好推定、自動一括分析は対象外。

| 区分 | 内容 |
|---|---|
| 観測事実 | 実画像に確認できる特徴。Evidenceと領域を参照 |
| ニュアンス・解釈 | AIによる印象・効果の仮説。観測IDを参照 |
| 応用技法 | 再利用可能な原則、適用例、制約。観測IDを参照 |
| 未観測・限界 | 見ていない範囲、画面遮蔽、静止画の制約 |
| 検索語 | AIによる補助語。本人評価とは別管理 |

## 保存

```text
library/references/web/<source>/<page>/
├── <source>_<page>.md
├── <source>_<page>_analysis.md
└── assets/
```

分析ファイルは1ページに1つ。Resourceの新規登録ではない。分析の主体・モデル・日時・固定HEAD・対象画像とHashをRun単位で記録する。再分析は追記し、同一入力は再追加しない。

人間向け本文と文末の閉じたMetadata表を分離する。metadataのkindはanalysis、resource_idは既存Resource UUID、runsは分析記録の配列（固有run_id、日時、主体、モデル、source_commit、coverage、evidence、input_sha256）。分析ファイル自体を登録資産数やResource IDの集計に含めない。

個別資料への分析リンクのみ更新し、登録Metadata、画像、本人の評価を変更しない。

## 実行方法

[Skill](../.agents/skills/designmemory-analyze/SKILL.md) / [分析テンプレート](../templates/analysis-template.md) / [CLI](../tools/readme.md)

CLIは登録画像の存在・SHA-256、Resourceの対応、観測ID/Evidence参照、追記の整合性を検証する。文章の観測事実としての妥当性はAgentの実画像確認と人間のレビューで判断する。検証未実施の分析を完了扱いしない。

## 最初の実運用

保存済みDesktop/Mobile画像がある1〜3ページを対象とする。画像が存在しないURL_ONLYページは負例として拒否を確認する。同一Manifestの再実行と別Runの追記、元画像と登録Metadataの不変性を検証する。静止画から動的表現を推定しないことをレビューする。
