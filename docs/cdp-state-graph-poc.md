# State-Flow Graph PoC — 複数状態探索・実サイト限定Smoke

PR #64 の既存検証HEAD `48867ddebec2c21e6dcbf787e5ef05a6d88525e312c5ab485e40b9f4be1ca6e8` を基点に拡張。既存Inspector/Explorerを保持。正式Skill・Library・Capture Plan・録画・予算・依存変更なし。

## 設計
- CDP DOMSnapshotから主Documentの可視Layoutと意味属性を抽出。URL＋順序付き構造/ARIA状態等をhash化。backend ID、連続CSS変化、座標を同一性から除外。二回サンプル不一致・上限超過は未確認。すべての同一見た目/内部状態を識別するものではない。
- BFS。新しいstateから候補を再発見。各edgeは新規browser contextでrootから操作pathを再実行し、各途中state hashを照合。source不一致はunverified。既知stateへの戻り・self-loopと新規stateを区別。depth/state/edge/time上限と未探索候補を記録。時間上限はedge開始前の確認であり、実行中の強制deadlineではない。
- Fixtureの正解は探索後にのみ比較。Menu→Details→Tabの3段階、同一URLの4状態、戻りedge・無変化self-loop・depth上限記録を検証。PC/Mobile独立。fixtureのみ任意の安全な合成buttonをactivateする。
- 実サイトでは事前確認済み公開リンクに限る。学園アイドルマスター Home/system/idol/media/introduction、ブルーアーカイブ Home/news/help のみ。URL allowlistは安全境界であり操作リストではない。外部遷移、query、fragment、download、popup target、任意button、ログイン・入力操作は対象外。GET/HEAD以外、WebSocket、media、非公開IPを拒否。既存public_network DNS確認・独立contextを再利用するがDNS rebinding等への完全なsandboxではない。既存通常画面Gateのrejectのみを利用し、失敗時BLOCKED。目視通常画面承認や保存許可を自動で主張しない。通信制限の影響は検証限界。各端末・サイト5 edge、5 state、深さ2。サイトごとの実行結果を別に保持し、OBSERVED / INCONCLUSIVE / BLOCKEDを区別。未知実サイトのRecallや完全なdesign state同一性は未評価。
- Graph PoCは持続的な画面状態とnavigationが中心。Hover/Canvas/Scrollの単発検出は既存PoCの責務。Graphに短時間演出、視覚差分、iframe/shadow、SPA fragment遷移（実サイト）、複数候補の安全なmenu開閉をまだ組み込まない。IDなしlocatorはlight DOM、再構成には弱い。実サイト同一destinationの候補省略はdesign equivalenceではない。メディアblockは録画品質や通常表示に影響する可能性があり、正式Captureでは使用しない。

## 実行
```sh
python tools/cdp_graph_fixture.py --device pc --output .cache/graph/fixture-pc
python tools/cdp_graph_real.py --site gakuen --device pc --output .cache/graph/gakuen-pc
```
CIはfixture 2条件・実サイト2×2条件を独立jobで実行。実サイトのBLOCKEDもJSONを保存し、job成功をサイト検証PASSと混同しない。検証Artifact期限14日。公式DevTools CLI比較は別課題。

## 初回実測と限定修正

[初回Graph CI](https://github.com/DarumaPPAP/DesignMemory/actions/runs/48015552850) (HEAD `e933efef3987d9904ce96017ded1bc1538f85511919d64ef1c6ce249394fa06f`): Fixture PC/Mobile各4 nodes/9 edges/8 checks PASS。Blue Archive両端末 Home→Help を観測 (2 nodes/1 edge)。学園アイドルマスター両端末はCookie案内未解消でBLOCKED、状態・遷移0。観測した拒否ラベル Reject All は既存 REJECT_LABELS の Reject all と大文字小文字が一致しない。これだけが全原因かは未確定。

PoC側に限り、既存 choose_button のcookieスコープ・一意性・可視性・有効性チェックをそのまま使った完全一致 Reject All の拒否操作を追加。既存capture品質規約のコード変更、同意、強制クリック、DOM改変、正常画面Gate回避は行わない。通信制限・時間上限・他のGateは不変。解消不能なら引き続きBLOCKED。初回結果を上書きしない。


## 状態再現・Locator診断
前回最終実測の学マスPC/Mobile 8 edgeのGraph JSONを回収。7件はsource replay mismatch（実操作前）、PC introduction 1件はLocator.click 3500ms timeout。DOM差分は旧Artifactにないため原因要素は未確定。
診断は同一contextの時間差と新規contextのStrict Hash、順序を無視したmultiset、追加/削除行を分離。raw DOM/本文/非許可URLは保存しない。候補ごとに旧Locatorの解決、実DOMから再発見した別経路のactionability trial、hit test、href一意性/同一要素判定を記録。許可済み公開リンクに限り、live pathから実際に遷移してready・安定Stateを検証する。Strict replay mismatchの回避を成功に数えない。Graph本体は変更せず、別実験のOBSERVEDとして記録。最大4 destination・各2 path、既存通信制限とGate維持。前回の失敗と新規診断を比較するが別時点のWeb状態であり完全な対照ではない。
