---
name: designmemory-analyze
description: Analyze actual registered DesignMemory visual references, extract evidence-grounded design observations, nuances and reusable techniques, and append a versioned analysis document. Use when asked to analyze or understand registered Web screenshots in DesignMemory. Do not use for registration, generic website browsing, generating designs, or inferring the owner's preferences.
---

# デザイン分析

既存の実物を根拠に、別の制作物へ応用可能なデザインの理解を蓄積する。初期実装は登録済みWebの静止画像に限定する。将来の動画・Game・Knowledgeは独立した観測手順を追加して拡張する。

## 手順

1. 最新の対象ブランチと固定HEADを確認し、AGENTS.md、docs/library-structure.md、docs/visual-analysis.mdを読む。通常はmainを使う。未Merge資産の検証をユーザーが指示した場合はそのブランチを明示する。別の作業ブランチを作る。
2. 指定されたResource IDまたは個別資料を特定する。登録CLIの validate と分析CLIの validate を実行する。
3. 個別資料のAssetsに対応する実画像を開いて観測する。URL_ONLYや取得できない画像は分析せず BLOCKED として報告する。元のURL・画像Hash・画面範囲を保持する。キャプチャ時点の状態を現在のWebの状態と混同しない。
4. [観測方法](references/visual-observation.md)に従い、観測事実、解釈、応用技法、限界を分離する。各観測を実画像のEvidence IDと画面領域に紐付ける。印象語だけの羅列や網羅性のための空欄は禁止。
5. [保存・検証](references/analysis-record.md)に従い、一時Manifestを作成する。tools/analyze.py append をdry-runしてから --apply で実行する。既存分析を上書きしない。同一Manifestは重複させない。
6. 分析資料を読み、根拠・記述・リンクを照合する。登録CLIと分析CLIのvalidateを実行する。既存画像・Resource ID・本人の評価・登録Metadataが不変であることをGit差分で確認する。
7. 分析資料と個別資料への分析リンク以外を変更しない。検証結果・分析対象・未観測事項を報告し、差分がある場合だけPRを作成する。Mergeは行わない。

## 禁止

- 画像を見ずにファイル名、タイトル、URL、既存タグだけから視覚分析を生成しない。
- 静止画からMotionの時間、Easing、Hover/Click、動的VFX、フレームレート、内部実装、設計者の意図を断定しない。
- ユーザーの好みや評価を推定して favorite、categories、tags を変更しない。検索語は分析資料内のAI由来情報として区別する。
- 元画像の再生成、置換、削除、別のカテゴリフォルダへの保存は禁止。
- CLIや実物が利用できない場合に、独自手順で分析完了と主張しない。
