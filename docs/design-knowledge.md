# タイトル別デザイン知識

[説明書の目次](docs_index.md) / [前の章](dynamic-analysis.md)

## 採用方式

Reference: Device & Source & Page First（Web）。Analysis: Device & Source & Page & Genre。Knowledge: Device & Source & Genre。Indexから直接参照する。

実物・登録・ページ分析は端末別の案3を維持する。タイトルとは同一端末内のタイトルを指す。PC/Mobileを横断した根拠や知識の混在は禁止。追加するタイトル別資料は登録資産ではなく、既存分析を根拠に再利用可能な技法を整理した補助資料である。AIが参照すべき知識と根拠の責務を分離する。

```text
pc/gakuen-idolmaster/
├── gakuen-idolmaster_index.md
├── gakuen-idolmaster_layout.md
├── gakuen-idolmaster_ui.md
├── gakuen-idolmaster_effect.md
├── gakuen-idolmaster_visual-design.md
├── home/
│   ├── gakuen-idolmaster_home.md
│   ├── gakuen-idolmaster_home_analysis_index.md
│   ├── gakuen-idolmaster_home_layout.md
│   ├── gakuen-idolmaster_home_ui.md
│   ├── gakuen-idolmaster_home_visual-design.md
│   └── assets/
└── system/
    ├── gakuen-idolmaster_system.md
    ├── gakuen-idolmaster_system_analysis_index.md
    ├── gakuen-idolmaster_system_layout.md
    ├── gakuen-idolmaster_system_ui.md
    ├── gakuen-idolmaster_system_effect.md
    ├── gakuen-idolmaster_system_visual-design.md
    └── assets/
```

タイトル直下は既存Index、ページフォルダ、以下の所定のジャンル資料のみ許可。Web初期版の正式名は `<source>_<genre>.md`。タイトル知識とページ分析は別の責務とする。独自フォルダは作らない。

| genre | 責務 |
|---|---|
| layout | Macro / Meso、領域構成・グリッド・余白・階層・Responsive |
| ui | UIの形状・構造・質感・操作・状態・Motion・Feedback |
| effect | VFX・SFX・画面効果・映像Transition・操作連動演出 |
| visual-design | イラスト・背景・グラフィック・配色・文字・質感・世界観 |

資料は内容がある場合のみ作成する。静止画像では動的演出・SFX・操作の時間変化を未観測とする。録画Runでは実際に観測・試聴した範囲のみ扱う。分析なしにジャンル資料を先行生成しない。

## 1技法1正本

各ジャンル内で技法ごとの小さな節を作る。新規ページで同じ技法を確認した場合は、既存項目に画像・Run参照を追加し、必要な差異だけを本文に統合する。確認範囲を超えて共通原則と断定しない。観測が異なる場合は条件・反例を残す。意味的な同一性はAgentと人間が判断する。

同じ分析を複製しない。UIとVisual Designなどで同じ画像を参照する場合も、技法の責務は区別し、関連資料をリンクする。ページ別の観測・解釈・履歴の正本は *_analysis_index.md のRunと既存画像とし、知識資料に全Runを転載しない。画像は既存ファイルへの相対リンクのみ。

## Markdown・Metadata

[テンプレート](../templates/template_ui.md)に従う。タイトルIndexから存在するジャンル資料に各1リンクを設ける。各知識資料の先頭にタイトルIndexへのリンクと対象範囲、H2の技法名、代表画像、H3の「観測した特徴」「抽出した技法（解釈）」「応用方法」「適用上の注意」「根拠」をこの順で置く。旧太字ラベル形式は読み取り互換として検証する。根拠の分析Indexにはgenre-v2のRunアンカー（`#run-N`）も使用できる。具体的な分析への追加リンクは同じ根拠Runのジャンル資料・固定要素アンカー（`#run-N-item-M`）に限定し、存在しないアンカーを拒否する。根拠リンクの許可範囲は技法ごとに判定し、他の技法だけが参照するRun・素材を根拠として流用しない。

文末の閉じたMetadataはschema_version:2、kind:design-knowledge、source_id（親のUUID）、genre、title、items。登録資産数に含めない。itemsの各レコードは id（タイトル内全ジャンルで一意な安定小文字slug）、name（節見出し）、scope（page / cross-page）、evidence（配列）。evidenceは page（同タイトルのページslug）、resource_id、run_id、path（ページ相対の分析派生PNG）、sha256。元分析のRunに属する実画像を参照する。scopeは根拠ページ数による分類であり、タイトル全体への普遍化を意味しない。分析履歴はページ側に保持し、知識資料に複製しない。

## 検証・運用

登録Validatorがファイル名、所属、Indexリンク、技法ID・見出し、根拠ページ・Run・画像Hash、相対リンクを検証する。分析Validatorが参照先Runのレシピと実画像を検証する。文章の妥当性・意味的重複は自動判定しない。

[designmemory-web-distill](../.agents/skills/designmemory-web-distill/SKILL.md) による手動編集を行う。専用生成CLI・検索DB・自動統合は未実装。元分析との対応と技法の意味的な差異は人間・Agentがレビューする。

全体Layoutの知識はFull Pageに由来する全体Macro Runの派生画像を優先する。個別UI・質感はDetail由来のCropを優先。Full Page未取得時は観測範囲と制約を明記する。

## 動的技法

v4の派生フレームを根拠にできる。元動画へのリンクも必須とし、記述する時間区間・操作・状態変化と参照フレームの対応を確認する。音声は収録済みで実際に試聴した範囲のみ。静止フレームだけで音声やEasing関数を断定しない。
