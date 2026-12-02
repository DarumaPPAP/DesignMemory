# 基本方針

DesignMemory は感性・知性・経験を現在と未来のAIに提供し、学習・参照させるためのモデル非依存の永続的な資産基盤です。ここでいう学習は、参照・文脈の利用・将来的な学習手法を含み、初期からモデルの重みを更新する意味ではありません。

| 軸 | 資産 |
| --- | --- |
| 感性 | 本人の選択・評価・採用結果 |
| 知性 | 他者の設計思想・制作ノウハウ |
| 経験 | 外部の実例・自分の成果物 |

## 原則

1. Visual First：視覚表現は実物を優先する。
2. Preserve Fidelity：元データを可能な限り保持する。
3. Language Optional：本人に感性の詳細な言語化を強制しない。
4. Nuance Analysis：AI分析は補助情報として蓄積する。
5. Learn from Experts：他者の思想・知識を出典付きで言語化する。
6. Human Preference：本人の判断とAI推論を区別する。
7. Evidence First：観測・原典・推論・適用条件を明確にする。
8. Model Agnostic：モデルや検索方式に資産を依存させない。
9. Re-analyzable：元データから再分析できるようにする。
10. Progressive Evolution：足場から運用し、必要性に応じて拡張する。

## 初期の方針

GitHub Private Repositoryを正本とする。Source & Page First（案3、WebはPC/Mobile階層を追加）を唯一の正式な保存方式とし、案1・案2・案4および混在方式を禁止する。登録カテゴリはMetadataと参照専用Indexに限定する。Webの分析・統合知識は正式4ジャンル（Layout / UI / Effect / Visual Design）へ分ける。構造の変更にはユーザーの明示承認が必要。登録単位はページ・画面・演出、活用単位は任意の部分。ファイル内容の重複・変更・整合性には SHA-256 を使用する。

初期は Capture / Library / Preference / Knowledge / Application を目指すが、この変更では構造とテンプレートのみを整備する。独立したWeb PortalやAI Interfaceは後続の仕様決定対象。

## 将来構想（初期実装に含めない）

- 自動収集・再分析・検索高度化・MCP・Skills・嗜好学習。
- Design Branching：感性・知性・経験が重要な判断で衝突した際、各判断を優先する比較可能なDemoを生成し、本人の選択と適用条件を経験として蓄積する。性能等の必須要件を満たす範囲で比較する。
- 参考技術： [ECC](https://github.com/affaan-m/ECC)、[Graphify](https://github.com/Graphify-Labs/graphify)、[book-to-skill](https://github.com/virgiliojr94/book-to-skill)、[AI-reads-books-page-by-page](https://github.com/echohive42/AI-reads-books-page-by-page)、[TencentDB-Agent-Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory)。設計上の参考であり、依存関係として採用したものではない。
