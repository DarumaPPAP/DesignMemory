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
| CAPTURED | 対象端末の通常画面を先頭から最下部まで連続取得し検証済み |
| PARTIAL | 長いページの先頭のみ、途中欠落、文書高不一致等。範囲と制約を記載 |
| URL_ONLY | 画像は今回取得できなかった。理由と明示的なfallbackが必要 |
| FAILED | 登録・検証失敗、または許可された保存手段がない |

CLIは形式・ファイルと通常画面の確認記録を検証するが、画像の意味や真正性までは保証しない。過去のcapture_reviewsがない素材のCAPTUREDは通常画面の承認を意味しない。今回の取得では通常画面の承認済み画像のみを数える。目視を含むSkillのGate完了後に最終状態を報告する。

登録報告には最終URL、Resource ID、保存先、実画像のrole/件数、重複・再利用数、取得できなかった項目、validate結果、PR URLを含める。関連ページ候補は登録済み資産と区別する。実行環境がGitHubのバイナリをアップロードできない場合は、ローカル変更または未登録を明示する。Markdownだけで画像を登録したことにしない。

## 次段階のWork E2E

実際の公開URLを1件渡し、初回登録、同一画像を用いた再登録、実物の再取得、PR差分確認を行う。再キャプチャは動的サイトではバイト列が変わり得るため、重複検証は同一Manifestでも実施する。

資料品質Gate: サイトIndex・ページ名の可読性、小文字命名、プレビュー先頭、空見出しなし、末尾の閉じたMetadata v2、URL_ONLYの理由、全実リンクを確認する。元のタイトル・ID・Hashを失わない。

全スクロール画像を開いて末尾・連続性・実際の表示を確認する。scroll_coverageの各範囲・枚数・状態を報告する。旧画像で不足を補わない。

Full Page品質Gate: Desktop/Mobile別に全体画像の有無、実寸法、先頭/途中/末尾の一致、遅延ロード・切断・固定UI差を確認する。短いページは先頭画像を兼用。Native不正時は検証付き合成を試す。合成は全継ぎ目・固定UI反復・遮蔽を目視し、単一時刻の画像と誤認しない。両方式が取得不能なら理由とDetailの代替範囲、全体Layout品質Gate未達を報告する。登録CLIのfull_page（native / stitched / viewport-equivalent / missing）を確認する。CAPTUREDは既存のスクロール範囲判定であり、Full Page取得成功と同義ではない。

検証対象は指定したdeviceのIndex・source・pageのみ。両端末を依頼された場合も結果・UUID・取得状態を分けて報告する。
