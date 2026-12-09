# DesignMemory

デザインの実物、観測した視覚表現、制作に再利用できる技法を蓄積し、人間とAIが参照するための個人用デザイン資産基盤です。

## できること

| 機能 | 内容 |
|---|---|
| Webリファレンス登録 | PC/Mobileを独立して取得・保存。Full PageとDetailの両方を保持 |
| デザイン分析 | Layout / UI / Effect / Visual Designの4ジャンルで実画像を分析 |
| 動的デザイン分析 | 取得済み短尺録画から操作・時系列・演出を観測 |
| デザイン知識の統合 | ページ別分析を根拠に、タイトル別の再利用可能な技法を整理 |
| デザイン発見の記録（Agent運用） | [探索時の事象・Variant](docs/design-discovery.md)をアイデア候補として保持し、収集計画へ反映。正式Plan SchemaとValidatorに対応。自動Explorer・機械実行・Material Gate CLIは未実装 |
| 選択的な参照 | 各Indexと検索CLIで、必要なページ・ジャンル・Runを選択 |

## 利用入口

| 目的 | 入口 |
|---|---|
| 資料を見る | [ライブラリ](library/library_index.md) · [PC](library/references/web/pc/pc_index.md) · [Mobile](library/references/web/mobile/mobile_index.md) |
| 仕組みと使い方を知る | [説明書](docs/docs_index.md) |
| 資料の書式を確認する | [テンプレート](templates/readme.md) |
| CLIを使う | [操作リファレンス](tools/readme.md) |
| 開発状況を確認する | [開発メモ](docs/development-notes.md) |

## 基本方針

実物を優先し、元素材と本人の判断を保持します。観測事実、AIの解釈、作者の主張は区別します。登録・分析・知識はSource & Page Firstの構造で管理し、PC/Mobileは同一URLでも別のResourceとして扱います。

自動録画、音声収録、Web Portal、横断検索DBは未実装です。C案の書式を登録・分析CLIに反映し、旧genre-v1も検証できます。実サイトでの表示確認・検証状況は開発メモに記載します。

このリポジトリは非公開の個人用資産基盤です。第三者の素材・文章・コードには元の権利と利用条件が適用されます。リポジトリ全体に共通の再配布ライセンスは設定しません。
