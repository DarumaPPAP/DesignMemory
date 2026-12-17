# 資料完了Gate

新規Web分析の前提。[収集・Material Gateの契約](../../../../docs/material-collection.md) に従う。依頼範囲内で確定した全対象scopeと各計画に対し、実画像・動画・状態・利用制限を確認する。

1. 依頼範囲内で確定した対象サイト・端末・対象ページ/状態・取得項目一覧（スクリーンショット、録画、その他の必須資料）を取得前の計画として確認する。計画がない場合はBLOCKED。新規の正式計画は [Capture Plan v1](../../../../docs/capture-plan.md) のJSONと承認記録を照合する。改訂時は新しい確定記録を作る。Validatorの記録一致だけで委任・本人承認や実資料の充足を証明しない。
2. 計画の全必須項目を一件ずつ、実ファイル・SHA-256・URL/端末・取得状態・操作条件・確認者の目視/連続再生記録に照合する。未取得、品質NG、未確認、状態不一致、計画変更未確定、適用される利用制限に不適合の必須資料が一つでもあればBLOCKED。静止画のみの計画は動画が不要である理由が取得前にレビュー・記録されている場合に限る。動画の要否を後から都合よく変更しない。
3. 静的資料は既存通常画面Gateとスクロール取得規約、動的資料は [録画Skill](../../designmemory-web-record/SKILL.md) の品質・連続再生Gateに適合させる。対象端末の全計画を確認し、任意の一ページだけを先行分析しない。既存の別取得世代を無断流用しない。
4. 計画識別（計画の実ファイルとHash、または確定された参照）、各項目の実ファイル/Hash、確認結果・未解決事項を作業記録に残す。全対象scopeに対し `python tools/material_gate.py <scope.json>` を実行し、全必須PASSの場合に限りREADY_TO_ANALYZEとする。新規 `tools/analyze.py append --material-scope <scope.json>` では同じGateと対象素材Hashを再照合する。資料不足を発見したら分析を中止し、追加取得・必要な計画改訂の確定・再Gateを行う。
5. Gate後に既存のResource登録・分析前提、登録Validator・分析Validatorを確認する。正式分析本文、Run、Manifestの観測/解釈記述、派生分析資料の作成はGate通過後だけ。取得のための探索・素材確認・技術的な検証と正式デザイン分析を区別する。

既存Runの閲覧・Validatorによる回帰検証は新規分析ではない。機械照合を目視・再生・依頼範囲の確認の代替としない。

[Discovery LogとCapture Plan](../../../../docs/design-discovery.md)を使用する場合も、候補のDisposition・確定計画への対応・改訂の確定記録・実資料の一致を確認する。追加発見が必須資料に影響する場合はBLOCKEDとして追加取得・再Gateを行う。Discovery候補だけで正式分析・Runを生成しない。