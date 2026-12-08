# State Explorer 改善検証

[PoCの設計と履歴](cdp-state-graph-poc.md) / [PR #64](https://github.com/DarumaPPAP/DesignMemory/pull/64) / [Discovery運用案 PR #65](https://github.com/DarumaPPAP/DesignMemory/pull/65)

改善フェーズは継続中。新規Fixtureで、固定画面の複数回入力、横方向のScroll Snap、入れ子の縦スクロール、遅延候補の発見を確認した。実サイト上の操作・再現性・未探索範囲は別の判定を持つ。

## 比較条件と結果

引継ぎHEAD `86020986c92619aad27ebad835d24491b67594d9fa32e5685a7dce758207899f` と修正後を、同じPC/Mobileプロファイル、同じFixtureと評価コード、Chromium 143.0.7499.0で各1回実行した。正解は探索後に候補のIDハッシュと操作前後の観測を照合して判定した。候補IDや期待範囲は探索器に渡していない。

| 観測 | PC 前 → 後 | Mobile 前 → 後 |
| --- | --- | --- |
| 固定画面の既知パネル発見 | 2/3 → 3/3 | 2/3 → 3/3 |
| 固定画面への実入力 | 1 → 3 | 1 → 3 |
| 固定画面で開始時の可視構造を再観測 | なし → あり | なし → あり |
| 横・入れ子の縦スクロールで現れる既知操作候補 | 0/2 → 2/2 | 0/2 → 2/2 |
| Scrollportの正方向境界まで観測した軸 | 0/2 → 2/2 | 0/2 → 2/2 |
| リスナーだけを持つ非セマンティック候補 | 0/1 → 1/1 | 0/1 → 1/1 |
| 入力後に動作中のWeb Animations API演出を検出 | なし → あり | なし → あり |
| 未探索の描画・DOM境界を種別で記録 | 0/4 → 4/4 | 0/4 → 4/4 |
| 同一オリジンiframe／open Shadow内から候補を読取 | 0/2 → 2/2 | 0/2 → 2/2 |
| 固定画面の変化とMotionをDiscovery Logへ引き継ぎ | 0/2 → 2/2 | 0/2 → 2/2 |
| 拡張Fixtureの合格項目 | 18/27 → 27/27 | 14/23 → 23/23 |
| Graph JSONのサイズ | 108,527 → 175,937 B | 76,937 → 135,035 B |

固定画面の構造再訪・構造無変化・試験期限は明示する。可視構造が同一でも画素や内部状態が変わり得る。Scrollport境界は現在のレイアウトに対する測定値。画面外の領域や別コンテキストでの再現は未観測として扱う。絶対的な `coverage_complete` は立てず、`document_scroll_complete` と `observed_scope_drained` を報告する。

## 既存サイトの引継ぎ結果

[引継ぎHEADのGraph CIとArtifacts](https://github.com/DarumaPPAP/DesignMemory/actions/runs/48054786268) を集計した。遷移数は `new_state` と `existing_state` の合計。候補数はexpanded scanだけの値で、推定Recallを含まない。

| サイト | PC | Mobile |
| --- | --- | --- |
| 学園アイドルマスター | 6状態・13/14遷移確定 | 6状態・14/14遷移確定 |
| ブルーアーカイブ | 2状態・1/1遷移確定 | 2状態・1/1遷移確定 |
| 鳴潮 | 1状態・遷移0、3ビューポート・1候補 | 2状態・1/1遷移確定、3ビューポート・30候補 |
| ゼンレスゾーンゼロ | 1状態・遷移0、7ビューポート・158候補 | 1状態・遷移0、5ビューポート・85候補 |

ゼンゼロMobileは引継ぎArtifactで初期コンテキストのReadinessを通過し、スキャンを実行した。旧HEADでは同端末で成功と別コンテキストでのReadiness timeoutの両方が確認済み。Workflowには同じ試験条件の独立ジョブを追加した。ローカルの公開サイト試行は外部名前解決およびリクエスト段階で停止し、現行Readinessの失敗と分類していない。

[独立2試行](https://github.com/DarumaPPAP/DesignMemory/actions/runs/48058529858) では、ゼンゼロMobileは1試行でReadinessを通過（5ビューポート、85候補）。もう1試行は操作前にtimeout。失敗試行は約4.3秒でCookie案内が確認され、通常の許可操作後に7.044秒と7.555秒の2サンプルが適格だった。幾何条件の不一致は0件。許可された案内操作が成功した直後から標本を取り直し、遅い解決でも既存3標本を採れる時間を一度だけ確保する。保護Dialogの操作条件、標本間隔、正式CaptureのGateを変更しない。鳴潮Mobileでは自然な入力で文書URLが変わる事例もあり、スキャン中断と許可範囲の判定を記録する。

## 未知サイトの比較対象

| 対象 | 構造 | 入口・選定根拠 |
| --- | --- | --- |
| fullPage.js Default | 固定ViewportでのWheel／Touch、セクション切替 | [公式デモ](https://alvarotrigo.com/fullPage/examples/default.html) |
| Swiper CSS Mode | ネイティブ横スクロール、Carousel、Scroll Snap | [公式の単独デモ](https://swiperjs.com/demos/145-css-mode/core) |
| three.js Animation Keyframes | WebGLと時間変化 | [公式デモ](https://threejs.org/examples/webgl_animation_keyframes.html) |
| three.js Geometry Shapes | WebGLの候補検出を異なるシーンで検証 | [公式デモ](https://threejs.org/examples/webgl_geometry_shapes.html) |
| Vue Router Docs | 読み取り専用のVitePress内リンクと履歴遷移を評価 | [Programmatic Navigation](https://router.vuejs.org/guide/essentials/navigation) |
| MDN Scroll Snap | 外部依存の少ないネイティブScroll Snapを評価 | [公式デモ](https://mdn.github.io/css-examples/scroll-snap/mandatory-proximity.html) |

既知サイトと同じ探索器を使う。公開ベンチマークは明示HTTPSパス、同一ホストのリソース、原ページで確認した外部のscript/stylesheet/imageの個別URLに限りGET/HEADを許可する。redirectは追従せず、WebSocketは遮断する。別ホストに依存する埋め込み・リソースは範囲外として記録するため、この設定下の観測だけで通常アクセスと同等の表示を主張できない。ベンチマークのCIアーティファクトはGraphと実行時間・CPU・最大RSSを含む。厳密な全プロセス同時RSSや通信バイト数は未計測。

[初回のベンチマークCI](https://github.com/DarumaPPAP/DesignMemory/actions/runs/48057824240) では、fullPage.jsはPC／Mobileとも候補0件。原HTMLを調べると外部CDNにUIの本体があり、初回試験の通信条件では遮断されていた。Swiper一覧はPC／Mobileとも画像・フォント等のReadinessを通過しなかった。原因の切り分けとして、必要な公開CSS/JSの個別URLを許可リストに追加し、Swiperは公式の単独デモを別条件として追加した。Readiness条件は維持する。この二試行の差に一般的なスコア改善を帰属させない。

[次の試験](https://github.com/DarumaPPAP/DesignMemory/actions/runs/48058529858) のfullPage.jsは、PC両試行で4回の構造変化（5候補）、Mobile両試行で2回の構造変化（4候補）を観測。次の操作で無変化となり、スキャンの判定は未完了。Swiper単独デモは入口からのredirect拒否、three.jsはPC/Mobileとも適格標本が2件にとどまり操作前に停止した。描画・全経路のRecallは算出していない。

[案内操作後に標本を取り直す修正の試験](https://github.com/DarumaPPAP/DesignMemory/actions/runs/48059372322) では、ゼンゼロMobileの2試行で5ビューポート・85候補を再観測。Vue Routerの最初の構成では、原HTMLが参照する外部の画像が遮断された。確認済みの画像3点だけを追加し、広告・計測のスクリプトは引き続き遮断する。Swiperの307応答の送信先を確認し、200を返す正規の入口を使う。redirectの遮断は維持する。three.js Animation Keyframesはこの試験でPC／Mobileとも表示を観測した。画素の動きと操作領域は計測の対象外だった。MDNのネイティブScroll Snapと別のWebGLシーンを追加した。

## 技術調査と採用判断

| 技術 | 採用判断と根拠 |
| --- | --- |
| Playwright | 通常のactionabilityを持つ入力とstrict locatorを継続。座標入力は画面上のhitを先に確認する。スクロール入力の結果は位置・構造・証跡で検証する。[Actionability](https://playwright.dev/docs/actionability) |
| Playwright Route | 未レビューの遷移先を避けるため、未知サイトでは `fetch(max_redirects=0)` と3xx拒否を使用。既存サイトとネットワーク条件が異なる。[Route API](https://playwright.dev/python/docs/api/class-route) |
| CDP | 既存DOMSnapshot、入力、Animation購読を再利用。flattenされたDOMの観測範囲と、Frame/Shadow内での実操作の再現性を区別する。[DOMSnapshot](https://chromedevtools.github.io/devtools-protocol/tot/DOMSnapshot/) / [Target](https://chromedevtools.github.io/devtools-protocol/tot/Target/) |
| Web Animations API | ビューポートの各標本に進行中の演出を記録。標本間だけで発生したアニメーションや画像・Canvasの画素はこの観測に含まれない。[Document.getAnimations()](https://developer.mozilla.org/en-US/docs/Web/API/Document/getAnimations) |
| Crawljax | 既存のState-Flow Graphと操作列replayに整合する。Runtime DOMの状態遷移を扱えるが、見た目の同一性を保証しない。新規依存は追加していない。[研究論文](https://people.ece.ubc.ca/amesbah/resources/papers/tweb-final.pdf) |

## 現行の能力と境界

| 項目 | 確認済み範囲と残件 |
| --- | --- |
| P0 | Readinessの分離・動的Geometry・初期Contextの再利用・初期証跡固定・連続サンプル・LocatorとReplayを既存コードおよびFixtureで確認。今回、入力後に失敗したHoverにもイベント区間を残す。ゼンゼロMobileの実サイト再現性を継続確認。 |
| P1 | Anchor、Button、Summary、Canvasホスト、ARIA、pointer cursor、単純CSS Hover、直接イベントハンドラー、出現した候補。CDP `isClickable` でリスナーだけの要素もGraph候補として保持する。CDP信号だけでは委譲ハンドラー配下の正しい操作対象を決められない。複雑CSS、汎用の委譲対象推定は残件。 |
| P2 | 許可リンク、限定Fragment、合成FixtureのMenu→Details→Tab、Self-loop／Cycle、失敗診断。未知サイトの非リンクUIの一般的な操作許可、SPA Historyの分岐、実サイトの多段Replayを未確認。 |
| P3 | Document縦、固定Viewportの複数回Wheel／Touch、可視Scrollportの横・入れ子の縦、Scroll Snap、IntersectionObserverによる遅延候補。真横に長いDocument、逆方向、仮想化や同一DOMで描画だけ変化するUIは完全性を判定できない。 |
| P4 | Animation区間、対象Computed Styleと疑似要素、Idle対照、可視構造差を既存Graphで観測。Web Animations APIによる対象・再生状態・時刻・進捗の読取を追加。短時間・継続的な画像・動画・WebGLの画素証拠と因果・演出価値の判定は残件。 |
| P5 | Graphの操作は主Document。同一オリジンiframeとopen Shadowから候補、ホスト経路を読取専用で得る。識別できる境界の内側での入力・Replayは未実装。既存InspectorのCanvas 2D単発fixtureは維持。OOPIFと閉じたShadow、Canvas/WebGLの操作領域は未対応。open Shadowの非検出からclosed Shadowの不在は推論できない。 |

## Capture Planへの受け渡し

候補ごとに端末と読取時URL、source state key、操作対象のlocatorとidentity hash、操作種別と前後状態、イベント区間、根拠ファイルとSHA-256、失敗した段階、未探索範囲を引き継ぐ。固定画面の入力前後の構造差とビューポートで動作中の演出は、観測位置を指すJSON Pointer付きでDiscovery Logに出す。因果・見た目・フレームの継続時間・採否は未判定として残す。スクロールに依存する候補ではScrollportのlocatorと入力軸、位置・可視領域の観測が追加で必要。見た目の根拠・再現経路・人間の判断を後段で確認する。正式なPlan Schema、登録、録画、Material Gateの実装は別工程。Firefox/WebKitはこの検証の対象外。

## 完了条件

| # | 判定 | 根拠 |
| --- | --- | --- |
| 1 | 部分確認 | P0〜P5の現行範囲と残件を確認。 |
| 2 | 未達 | 未知の非リンク操作、多段Replay、描画面への到達に未解決問題。 |
| 3 | 最終CIで確認 | 引継ぎHEADでValidatorとPoC CI成功。 |
| 4 | ローカル合格 | 拡張Fixture PC 27/27、Mobile 23/23。 |
| 5 | 最終CIで確認 | 既存8条件の引継ぎArtifactを確認。修正後結果はCIで計測。 |
| 6 | 部分確認 | fullPage.jsで構造変化を実測。Swiper・three.jsの初回再試験は操作前に停止。Vue Router Docsを追加。 |
| 7 | 部分確認 | fullPage.jsはPC／Mobile各2試行で再現。ゼンゼロMobileは同条件2試行で成功と失敗を再現。 |
| 8 | 部分確認 | コンテナ、入力失敗、期限、未探索Surfaceを出力。網羅性の独立評価は不足。 |
| 9 | 部分確認 | 後続が参照するデータと不足を整理。全候補に再現可能な経路がそろう段階かは未確認。 |
| 10 | 部分確認 | 実装、ローカル数値、手順、制約を記載。最終CIの生データが残る。 |
| 11 | 最終CIで確認 | このファイルの比較条件は修正前と修正後のローカル実行。 |
