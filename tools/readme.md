# CLI操作リファレンス

[説明書](../docs/docs_index.md) / [資料テンプレート](../templates/readme.md)

C案の書式はテンプレートに集約しています。新規分析はgenre-v2、旧genre-v1は読み取り・検証互換。既存Runへの新規追加で新書式を再生成し、同一ManifestではUNCHANGEDです。

Python 3.10以降。Repositoryルートから実行する。

```sh
python -m pip install -r tools/requirements.txt
python tools/designmemory.py validate
python -m unittest discover -s tools/tests -v
```

ブラウザ自動取得を行う場合のみ Chromium を導入する。

```sh
python -m playwright install chromium
python tools/capture_web.py "https://example.com/" --device pc --output .cache/web-capture/run-001
python tools/designmemory.py register-web --manifest .cache/web-capture/run-001/manifest.json
python tools/designmemory.py register-web --manifest .cache/web-capture/run-001/manifest.json --apply
python tools/designmemory.py validate
```

静的取得Skill: [designmemory-web-capture](../.agents/skills/designmemory-web-capture/SKILL.md)。正式登録Skill: [designmemory-register-web](../.agents/skills/designmemory-register-web/SKILL.md)。

validate は library/ の構造、命名、末尾Metadata v2、ID、親子関係、assetパス・実バイト列Hashを検証する。登録はWebのみ。--applyなしは計画で、新規IDは仮の値（実登録時に確定）。URLのみ登録には --allow-url-only とManifestのerrorsが必要。

Playwrightは取得の補助であり、Workのブラウザで実ファイルを取得してManifestを作る方法でも登録可能。実際に表示された画面か、保存可否、本人の嗜好、関連性はAI/人間が確認する。SkillがPR作成・報告を担当し、CLIはGitHubに書き込まない。ブラウザのDNS検査はネットワーク隔離の代替ではない。ネットワーク実行は隔離環境で行う。

## Capture Plan

[計画v1の契約](../docs/capture-plan.md) に従い、オフラインで `python tools/capture_plan.py <plan.json> --approval <approval.json>` を実行する。改訂版は `--previous <直前版JSON>` を追加。承認未添付はVALID_DRAFT、記録一致はAPPROVAL_RECORD_MATCHED。いずれも素材完了・正式分析の許可ではない。

全工程は [統括Workflow](../docs/web-workflow.md) を参照。個別CLIの責務・既存保存規約は維持する。

## 探索・Capture Plan候補

[State Explorer](../docs/state-explorer.md) のCLIで許可範囲の探索、Discovery Log、未承認Capture Planを生成する。正式取得・承認・分析は実行しない。実行環境・URL許可・Evidence保管は規約に従う。

```sh
python tools/state_explorer.py https://example.com/ --device pc --max-seconds 60 --output .cache/web-workflow/job-001
```

## 資料収集・Material Gate

[収集・完了判定の契約](../docs/material-collection.md) を参照。

```sh
python tools/capture_execute.py .cache/web-workflow/pc
python tools/material_gate.py .cache/web-workflow/scope.json
```

## 視覚分析

新規Web分析は [資料完了Gate](../.agents/skills/designmemory-web-analyze/references/material-gate.md) 通過後にのみ実行する。appendでは全対象scopeを必須とし、実素材を再照合する。保存契約・validateは従来どおり。

[分析Skill](../.agents/skills/designmemory-web-analyze/SKILL.md) の手順で実画像を観測してManifestを作成する。

```sh
python tools/analyze.py append --material-scope .cache/web-workflow/scope.json --manifest .cache/analysis/run-001.json
python tools/analyze.py append --material-scope .cache/web-workflow/scope.json --manifest .cache/analysis/run-001.json --apply
python tools/analyze.py validate
```

静的分析CLIはWebの登録済みPNGに対応。既存Run・素材・登録Metadataを維持する。CLIはEvidenceの整合性を検証するが、観測文章の正しさは実画像と照合する。

新規静的分析は analysis_version:3 のMacro/Meso/Micro Manifestを使用する。Layout Map、Wireframe、番号付き要素マップとCropはCLIが生成する。v2の既存Runは変更せず検証する。旧Runは保持し、新規静的分析はv3のみ。CLIは *_analysis_index.md と内容がある *_layout.md / *_ui.md / *_effect.md / *_visual-design.md、タイトルIndexのページ別分析欄を生成する。ジャンル資料はRunの本文ビューで、Indexのrunsが正本。既存画像は複製しない。派生画像は登録Assets表から分離し、分析Validatorはピクセルとレシピを照合する。

## タイトル別デザイン知識

[designmemory-web-distill](../.agents/skills/designmemory-web-distill/SKILL.md) に従い知識資料を手動編集する。登録Validator（designmemory.py validate）がジャンル資料の所属・技法ID・根拠Run・画像Hash・相対リンクを検証し、分析Validatorが元の分析Runを検証する。専用生成CLI・意味的重複判定は未実装。

## 通常画面の取得確認

capture_web.pyは表示・可視画像・フォント・寸法の安定を待ち、既知の遮蔽と不一致PNGを除外する。必要に応じ `--ready-selector` / `--loading-selector`、既定で専用一時コンテキストのCookie自動同意（拒否・必須Cookie優先）と非必須告知の閉じる操作に対応する。`--reject-cookies` はCookie拒否のみ、`--no-auto-consent` / `--interactive` は自動クリックなし。出力画像は visual_review.state=pending。登録前に[通常画面の取得Gate](../.agents/skills/designmemory-register-web/references/normal-page-gate.md)に従い、正規UIでCookie案内・初回告知を解消して再撮影し、最終PNGごとに目視確認、実SHA-256、最終URL、cookie/overlayの状態、具体的なnoteを記録する。CLIは承認記録なし・pending・未解消・Hash/URL不一致を拒否する。意味判定はAgentが行う。実画像を開けない場合は承認しない。

## 縦長ページ

capture_web.pyは指定端末のViewportで約20%重複のスクロール撮影を実行。--interactiveは通常UI操作後に同一コンテキストで撮影。--max-frames 1〜40。最下部到達後に先頭へ戻りFull Pageを既定で撮影する。--full-pageは互換、--no-full-pageは明示例外。短いページは先頭画像を兼用。Nativeが不正なら同一Detailの検証付き合成を試す。目視拒否後は `python tools/capture_composition.py <manifest.json> --reject-native "実際の欠落理由"`。合成もpendingで、固定UI・継ぎ目・欠落の目視が必要。登録結果のfull_pageを独立確認する。暫定予算は最大24,000,000画素・各辺32,767 CSS px・既存PNG上限20 MiB。各PNGにscroll/viewportを記録し、CLIが最新一式の連続範囲を検証する。全PNGはpendingのため目視承認必須。

4ジャンル構造の検証では登録Validatorがジャンル本文とIndexリンクをManifestから再生成して照合し、分析Validatorが従来のRun・派生画像のピクセルを検証する。短尺の目視確認済み録画を取り込むv4の時系列分析に対応。ブラウザ録画自動化・音声収録自動化は未実装。

## 選択的な分析参照

```bash
python tools/read_analysis.py --device pc --source gakuen-idolmaster --page idol --genre ui --query プロフィール
python tools/read_analysis.py --device pc --source gakuen-idolmaster --page idol --genre ui --run 7 --detail
```

検索対象は観測済み要素・領域・グループ名。全Run Metadataではなく該当Run番号・取得世代・要素名・リンクを返す。--detailは明示したRunのみ本文を返す。genre-v2では検索語に一致する要素・領域の節だけを返し、固定アンカーとRun全体の観測制約を付ける。複数の語がRun内の別々の節に一致する場合はRun全体にフォールバックしたことを明示する。検索語の意味的同義語展開は未対応。新規静的Runの描画はrecipe 3、既存recipe 1/2はそのまま検証。

## 動的分析（v4）

新規録画は [designmemory-web-record](../.agents/skills/designmemory-web-record/SKILL.md) に従うLocal Codex / OBS WGC限定。Chat/Workは取得済み素材のみを取り込む。

FFmpeg/ffprobeをPATHに用意（録画Runの生成・分析Validator・動的テストに必要）。外部メディアの取得は行わない。録画は許可済みWebページを通常UI操作して取得したローカルMP4/WebMを入力する。

```sh
python tools/dynamic_analysis.py --clip .cache/motion/clip.mp4 --output .cache/motion/samples --frames 0,4,10,20
python tools/analyze.py append --material-scope .cache/web-workflow/scope.json --manifest .cache/motion/analysis.json --clip .cache/motion/clip.mp4
python tools/analyze.py append --material-scope .cache/web-workflow/scope.json --manifest .cache/motion/analysis.json --clip .cache/motion/clip.mp4 --apply
python tools/designmemory.py validate
python tools/analyze.py validate
```

フレーム番号は実際の録画の範囲内を選ぶ。最初は --frames なしで均等サンプルを取得し、必要な範囲を精査する。観測Manifestは [動的観測手順](../.agents/skills/designmemory-web-analyze/references/dynamic-observation.md) に従う。動画20 MiB、30秒、最大1920×1080相当、1,800フレーム、2〜12サンプルは暫定予算。音声の有無はprobeで検査するが内容の判断は試聴必須。登録・分析Validatorを両方実行する。

端末は `--device pc` または `--device mobile` を必須とする。両方を取得する場合は出力ディレクトリを分けて2回実行し、各Manifestを独立して登録する。Manifestのdeviceとroleが一致しない場合は拒否される。検索CLIも端末指定必須。分析・Distillは対象端末のResource UUIDと根拠のみを使用する。
