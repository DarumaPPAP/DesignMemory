# タイトル別デザイン知識

## 採用方式

Reference: Source & Page First。Evidence: Page & Run First。Distilled knowledge: Source & Genre First。

実物・登録・ページ分析は従来の案3を維持する。追加するタイトル別資料は登録資産ではなく、既存分析を根拠に再利用可能な技法を整理した補助資料である。AIが参照すべき知識と根拠の責務を分離する。

```text
gakuen-idolmaster/
├── gakuen-idolmaster_index.md
├── gakuen-idolmaster_layout.md
├── gakuen-idolmaster_ui-design.md
├── gakuen-idolmaster_texture-material.md
├── home/
│   ├── gakuen-idolmaster_home.md
│   ├── gakuen-idolmaster_home_analysis.md
│   └── assets/
└── system/
    ├── gakuen-idolmaster_system.md
    ├── gakuen-idolmaster_system_analysis.md
    └── assets/
```

タイトル直下は既存Index、ページフォルダ、以下の所定のジャンル資料のみ許可。Web初期版の正式名は `<source>_<genre>.md`。新たなフォルダやページ単位のジャンルファイルは作らない。

| genre | 責務 |
|---|---|
| layout | Macro / Meso、領域構成・グリッド・余白・階層・Responsive |
| ui-design | UIの形状・内部構造・配置と機能の関係 |
| texture-material | 線・面・質感・表面処理・素材を想起させる表現 |
| visual-identity | 配色・Typography・モチーフ・世界観の統一 |
| visual-effects | 静止画に見える光・発光・ぼかし・画面合成 |

資料は内容がある場合のみ作成する。Motion Designは動画・操作の観測方式を設計してから追加する。分析なしにジャンル資料を先行生成しない。

## 1技法1正本

各ジャンル内で技法ごとの小さな節を作る。新規ページで同じ技法を確認した場合は、既存項目に画像・Run参照を追加し、必要な差異だけを本文に統合する。確認範囲を超えて共通原則と断定しない。観測が異なる場合は条件・反例を残す。意味的な同一性はAgentと人間が判断する。

同じ分析を複製しない。UI DesignとTextureなどで同じ画像を参照する場合も、技法の責務は区別し、関連資料をリンクする。ページ別の観測・解釈・履歴の正本は既存 *_analysis.md とし、知識資料に全Runを転載しない。画像は既存ファイルへの相対リンクのみ。

## Markdown・Metadata

[テンプレート](../templates/design-knowledge-template.md)に従う。タイトルIndexから存在するジャンル資料に各1リンクを設ける。各知識資料の先頭にタイトルIndexへのリンクと対象範囲、各項目に代表画像、観測、解釈、応用、制約、根拠リンクを置く。

文末の閉じたMetadataはschema_version:2、kind:design-knowledge、source_id（親のUUID）、genre、title、items。登録資産数に含めない。itemsの各レコードは id（タイトル内全ジャンルで一意な安定小文字slug）、name（節見出し）、scope（page / cross-page）、evidence（配列）。evidenceは page（同タイトルのページslug）、resource_id、run_id、path（ページ相対の分析派生PNG）、sha256。元分析のRunに属する実画像を参照する。scopeは根拠ページ数による分類であり、タイトル全体への普遍化を意味しない。分析履歴はページ側に保持し、知識資料に複製しない。

## 検証・運用

登録Validatorがファイル名、所属、Indexリンク、技法ID・見出し、根拠ページ・Run・画像Hash、相対リンクを検証する。分析Validatorが参照先Runのレシピと実画像を検証する。文章の妥当性・意味的重複は自動判定しない。

初期版は [designmemory-distill](../.agents/skills/designmemory-distill/SKILL.md) による手動編集のみ。専用生成CLI・検索DB・自動統合は導入しない。まず学園アイドルマスター Home / System の Layout、UI Design、Texture & Material を試作する。既存証拠と知識の差分をレビューし、運用上の必要が明確になった時に拡張する。

全体Layoutの知識はFull Pageに由来する全体Macro Runの派生画像を優先する。個別UI・質感はDetail由来のCropを優先。Full Page未取得時は観測範囲と制約を明記する。
