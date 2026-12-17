# DesignMemory — 説明書

[プロジェクト概要](../readme.md) / [ライブラリ](../library/library_index.md) / [テンプレート](../templates/readme.md)

DesignMemoryの目的、資料の保存方法、登録から分析・知識化までの流れを説明します。各章は人間向けの説明と、実装・運用で守る仕様を扱います。作業の経緯や将来の検討事項は[開発メモ](development-notes.md)に分離します。

## 全体の流れ

```mermaid
flowchart LR
  A[Webリファレンス] --> G[探索・Discovery Log]
  G --> H[確定Capture Plan・資料収集]
  H --> I{Material Gate}
  I -->|全必須PASS| B[登録・素材保存]
  I -->|不足| H
  B --> C[ページ別分析]
  C --> D[タイトル別知識]
  E[取得済み録画] --> H
  B --> F[Index・選択的参照]
  C --> F
  D --> F
```

実物と観測データを正本として保持し、ページ別分析と再利用技法を分離します。AIは必要な範囲を選び、人間はMarkdownで資料を読みます。

## 章一覧

| 章 | 説明 |
|---|---|
| [1. 基本方針](design-principles.md) | 目的、情報の責務、守るべき原則 |
| [2. 保存構造とデータ規約](library-structure.md) | フォルダ、Metadata、ID、画像、Index |
| [3. Webリファレンス登録](web-registration.md) | PC/Mobile、撮影、正常画面、登録・検証 |
| [4. 視覚デザイン分析](visual-analysis.md) | Layout / UI / Effect / Visual Design |
| [5. 動的デザイン分析](dynamic-analysis.md) | 録画・時系列・音声・制約 |
| [6. デザイン知識の統合](design-knowledge.md) | 元分析を保持した技法整理 |
| [7. Web探索時のデザイン発見](design-discovery.md) | 予期しない状態差、候補記録、Capture Planへの反映（Agent運用） |
| [8. Capture Plan v1](capture-plan.md) | 収集計画のSchema・承認・改訂・検証境界 |
| [9. State Explorer](state-explorer.md) | 公開Web探索・Discovery Log・未承認計画生成 |
| [10. 資料収集・Material Gate](material-collection.md) | 承認済み計画・取得・録画引継ぎ・分析開始判定 |
| [11. Web Workflow](web-workflow.md) | 統括Skill・工程間の承認と停止・実運用検証 |

## 操作と開発

[開発検証Evidence・CI運用規約](development-evidence-ci.md)：開発実験の保管・再利用、軽量CI、検証の完了判定。

[CLI操作リファレンス](../tools/readme.md) · [資料テンプレート](../templates/readme.md) · [開発メモ](development-notes.md)

検索にはライブラリ内のIndexと `tools/read_analysis.py` を使用します。専用横断検索フォルダは設けません。新書式の生成対応など未実装の事項は開発メモを確認してください。
