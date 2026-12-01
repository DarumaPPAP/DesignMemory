# 分析の保存と検証

## Manifest

実画像を開き、観測を行った後にManifestを準備する。以下は形式例であり、実Resourceを分析した証跡ではない。source_commitは作業開始時の固定HEAD、modelは実際に分かるモデル名（不明ならnull）、analystは実際の実行主体とする。evidenceのsha256は登録Metadataの値を転記し、CLIが実ファイルと照合する。

```json
{
  "resource_id": "<登録済みResource UUID>",
  "source_commit": "<実際の固定HEAD>",
  "analyst": "実際のAgent名",
  "model": null,
  "evidence": [
    {"id": "e1", "path": "assets/desktop.png", "sha256": "<実SHA-256>"}
  ],
  "observations": [
    {"id": "o1", "aspect": "layout", "statement": "観測した具体的な構造", "evidence": [{"id": "e1", "region": "画面上部中央"}]}
  ],
  "interpretations": [
    {"statement": "考えられる印象・効果", "based_on": ["o1"]}
  ],
  "techniques": [
    {"principle": "再利用可能な原則", "application": "適用する方法", "constraints": "注意点・適用条件", "based_on": ["o1"]}
  ],
  "keywords": ["実際に観測した検索語"],
  "limitations": ["静止画のみ。操作・時間変化・内部実装は未観測。"]
}
```

evidenceは実際に開いた登録PNGのみ。観測は1件以上、限界は1件以上必須。解釈・技法・keywordsは情報がある場合だけ指定する。解釈・技法は観測IDを必須とする。別ページの画像を紐付けない。

```sh
python tools/designmemory.py validate
python tools/analyze.py append --manifest .cache/analysis/run-001.json
python tools/analyze.py append --manifest .cache/analysis/run-001.json --apply
python tools/analyze.py validate
python tools/designmemory.py validate
```

Resource直下の対応する *_analysis.md に追記し、個別資料に分析リンクを追加する。Metadataの正本は既存規約どおり末尾の閉じたdetails。分析記録はRun ID、日時、主体・モデル、固定HEAD、対象Asset/Hash、観測範囲、入力Hashを保持する。同一Manifestの再実行は差分なし。

## Gate

- 実画像を開いた証拠と分析内容を照合する。CLIは意味・真偽の自動判定をしない。
- URL_ONLY、アクセス不能、Hash不一致は分析完了にしない。
- 分析文書のEvidence ID、観測ID、参照先、既存Resource ID、SHA-256、末尾Metadataとリンクを確認する。
- 全ての既存Runを維持し、別のモデルによる再分析は新しいRunとして追加する。過去の事実や意見を消さない。
- 元データのMetadata・素材と本人評価は不変。個別資料への分析リンクの追加だけを許可する。
- 分析資料の人間向け本文には空セクション・作業コメント・未置換の仮値を残さない。

## 報告

対象Resource、実際に読んだ画像・Hash、観測範囲、分析Run ID、未観測事項、CLI検証、差分、PRを報告する。分析が書けたことと、分析内容が正しいことを区別する。初期の実運用は1〜3ページで確認し、その後一括分析を検討する。
