# 検証と報告

## Gate

1. [通常画面の取得Gate](normal-page-gate.md) に従い、Desktop/Mobile/Full Pageの各最終PNGを開く。対象URLの主コンテンツ、Cookie案内・初回告知・遮蔽・読み込みの解消を確認。エラー・認証・challenge・空白・関係のない画像を除く。各画像のvisual_review、SHA-256、最終URLが一致することを確認する。
2. CLI計画の対象パス・既存ID・素材数を確認し、--applyで登録する。プログラムの失敗時は修正して再実行し、成功を自称しない。
3. python tools/designmemory.py validate が終了コード0であることを確認する。SHA-256、ID、親子関係、案3の階層、素材の存在・対応を確認。
4. Git status/diffを確認する。変更は library/references/web/ 以下の対象site/pageとその一覧indexのみ。既存の画像・評価・分析の削除や、他の登録ルートを許可しない。
5. 実ファイルがGitに含まれることを確認し、PRの差分で再確認する。PRは自動Mergeしない。

## 状態

| 状態 | 意味 |
| --- | --- |
| CAPTURED | Desktop・Mobileの実画像が今回取得され検証済み |
| PARTIAL | Desktop/Mobileの片方のみ等。取得制約を記載 |
| URL_ONLY | 画像は今回取得できなかった。理由と明示的なfallbackが必要 |
| FAILED | 登録・検証失敗、または許可された保存手段がない |

CLIは形式・ファイルと通常画面の確認記録を検証するが、画像の意味や真正性までは保証しない。過去のcapture_reviewsがない素材のCAPTUREDは通常画面の承認を意味しない。今回の取得では通常画面の承認済み画像のみを数える。目視を含むSkillのGate完了後に最終状態を報告する。

登録報告には最終URL、Resource ID、保存先、実画像のrole/件数、重複・再利用数、取得できなかった項目、validate結果、PR URLを含める。関連ページ候補は登録済み資産と区別する。実行環境がGitHubのバイナリをアップロードできない場合は、ローカル変更または未登録を明示する。Markdownだけで画像を登録したことにしない。

## 次段階のWork E2E

実際の公開URLを1件渡し、初回登録、同一画像を用いた再登録、実物の再取得、PR差分確認を行う。再キャプチャは動的サイトではバイト列が変わり得るため、重複検証は同一Manifestでも実施する。

資料品質Gate: サイトIndex・ページ名の可読性、小文字命名、プレビュー先頭、空見出しなし、末尾の閉じたMetadata v2、URL_ONLYの理由、全実リンクを確認する。元のタイトル・ID・Hashを失わない。
