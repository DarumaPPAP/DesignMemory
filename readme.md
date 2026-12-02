# DesignMemory

自分のデザイン経験・嗜好と、他者の設計思想・制作ノウハウを、現在と未来のAIが学習・参照できる形で蓄積する個人用デザイン資産基盤です。

## 基本方針

- 正式な保存方式は Source & Page First（案3、WebはPC/Mobile別）のみ。カテゴリ別・ID起点の保存や混在方式は禁止する。
- 視覚表現は実物・画像・動画を優先し、言語化を強制しない。
- AIによるニュアンス分析は補助情報として保存し、元データと本人の判断を区別する。
- 他者の思想・ノウハウは出典付きで言語化する。
- モデル非依存の資産管理と再分析を可能にする。
- 小さな足場から始め、実際の運用価値に応じて拡張する。

## 利用入口

- [ライブラリ](library/library_index.md)
- [横断検索用インデックス](indexes/readme.md)
- [登録テンプレート](templates/readme.md)
- [ファイル構造・登録規約](docs/library-structure.md)
- [プロダクトの基本方針](docs/design-principles.md)

Web登録Skillと登録・検証CLIを用意しています。[Web登録の使い方](tools/readme.md)。実URLのWork検証で登録・分析を確認しています。[デザイン分析Skill](docs/visual-analysis.md) は登録済みWebの静止画像に対応し、Layout / UI / Effect / Visual Design のページ別資料を生成します。[知識統合Skill](docs/design-knowledge.md) は既存分析から同じ4ジャンルのタイトル別知識を整理します。[動的デザイン分析](docs/dynamic-analysis.md) は録画済みの短尺MP4/WebMから時系列観測・操作・試聴記録を整理します。自動録画・音声収録・実サイト動的分析のE2E検証は未対応です。検索・活用Skill、Web Portal、自動一括分析は未実装です。

このリポジトリは非公開の個人用資産基盤です。第三者の素材・文章・コードには元の権利と利用条件が適用されます。リポジトリ全体に共通の再配布ライセンスは設定しません。

Webの登録・分析・知識は [PC](library/references/web/pc/pc_index.md) / [Mobile](library/references/web/mobile/mobile_index.md) で独立します。同一URLも別のResourceとして扱います。
