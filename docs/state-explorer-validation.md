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

## 継続検証 — 非リンク操作、Scroll Navigation、画素の観測

比較元はレビュー済みHEAD `41d1e253c779afc46d0138fee32f8b7521b5652f627a4687f2b95b8ef7bce8a5` と [Graph CI](https://github.com/DarumaPPAP/DesignMemory/actions/runs/48060510158)。既存の公開ベンチマーク6件は回帰用として維持する。

### 操作許可とReplay

候補の収集、意図の判定、Source状態とLocatorの照合、通常入力、操作効果とGraph遷移の確定を分離した。対象はnative details、tablistとtabpanelが対応するTab、現在の表示とaria-expandedが一致する開閉UI、対象と方向を識別できるCarousel操作。委譲リスナーの有無だけで許可しない。無効、曖昧、未分類、保護対象を別に記録する。公開検証の非リンク入力は事前確認した公開デモでのみ有効。入力前に対象Contextからの新規リクエストを遮断し、そのContextの終了まで維持する。後続にネットワークが必要な経路は未確認として残る。DOM変更・強制発火・直接URLへの移動による操作代用は行わない。

Stateには分類済みUIの離散値を含める。画素と連続Scroll位置はEvidenceに記録する。前提・効果の確認には、操作前後の状態、独立Contextでの経路照合、Motionイベント範囲を使う。DOM内の直接Locatorが失効したHoverには、現在表示されている一意のIDと同じtag・role・hrefが揃う場合に限り再解決を試す。

同一オリジンのiframeとopen Shadow DOMでは、フレームの経路と各Shadow境界の構造を照合して通常入力を再現する。クロスオリジン／opaque frameは内部を読まず、境界にある候補の制約を記録する。OOPIFとclosed Shadowの内部操作は未対応。公開範囲に含まれるホスト座標と画素の観測が代替候補となる。隠れた内部Stateの等価性は判定できない。

### ScrollとVisual Motion

鳴潮と独立Fixtureで、DocumentへのWheel／TouchをGraph操作として再生する。主フレームのCDPイベント、許可範囲、URL、前後のScroll位置を照合し、Fragment、History API、同一オリジンDocument、許可範囲外、外部オリジン、未確認を区別する。Scroll Containerの入力は従来の観測Evidenceに残す。複数回のContainer操作を含む一般的なReplayは残件。

一時的なPNGをメモリ内で小さい色画像へ変換し、Idle前後と入力後の三標本を比較する。Idleで動く領域との重なり、別領域の変化、取得時間を記録し、画像ファイルは保存しない。Canvas 2D FixtureではDOM Stateが増えない画素変化を評価する。三標本の間に始まり終わる演出、周期位相、背景動画、視点変化とShader変化の分離、ROI単位の因果判定は未確定。

操作分類は [WAI-ARIA APG Tabs](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/) と [Disclosure](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/) の関係・Stateを利用した。実入力は [Playwright Actionability](https://playwright.dev/docs/actionability)、境界の照合は [Locators](https://playwright.dev/python/docs/locators) を参照した。遷移の分類は [Chrome DevTools Protocol Page](https://chromedevtools.github.io/devtools-protocol/tot/Page/) のイベントに基づく。

### 前回失敗の内訳と比較条件

| 条件 | レビュー時Artifactから確認した事実 | 今回の切り分け |
| --- | --- | --- |
| three.js Animation | PCは候補発見前に適格2標本でtimeout。最初の2標本間隔は3.152秒。Mobileも同系統 | 1回のReadiness Probe所要時間を記録し、内容不適格と標本処理の遅れを区別する。タイムアウト・必要標本数は維持 |
| Vue Router | MobileはLocator・実入力を通過し、2件とも目的URLの待機で失敗。PCは先行の探索が時間を消費 | 実操作Graphを先に処理。後段スキャン開始前に元ContextとStateを照合する |
| 学園アイドルマスター Mobile | 3件中2件はSource、1件はRootのReplay一致前に停止 | 不一致理由を再観測する。State比較の一致条件を拡大しない |
| ゼンゼロ PC | 失敗13件の内訳はIdentity/曖昧8、Hover timeout3、表示位置への移動timeout2 | 同一候補の一意ID経路の回復だけを追加し、移動や遮蔽の根拠は維持 |

公開UIの比較は同じURL・サイズ・ルート範囲・期限で `--anchor-only` と許可付き実行を別Contextで行う。[APG Tabs](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/examples/tabs-manual/) は開発用。[APG Disclosure Card](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-card/) と別運営の [USWDS Accordion](https://designsystem.digital.gov/components/accordion/) は比較対象に加えた。正解判定は原典の選択・開閉の契約と実測した効果に基づく。デモ固有のボタンIDを探索器に渡さない。サイト全体のRecallの母集団は未確定。

当該改善の進捗はINCOMPLETE。許可UIの種類と実サイト適用、初期表示から継続するWebGLや動画の検出、通信が必要なUI、Portalの多段操作、保護対象外Modalの開閉、Tooltipの独立Replay、closed Shadow／OOPIFの観測範囲は別々に評価する。

### 最初の実サイト比較と追加の検証

[最初の継続CI](https://github.com/DarumaPPAP/DesignMemory/actions/runs/48139009136) の比較では、許可済み非リンク経路の確定数はAPG TabsでPC 0 → 22、Mobile 0 → 20、USWDS AccordionのPCで0 → 27になった。この数字はページ内の全許可操作であり、例題の全パネルを操作した証明には使わない。次の比較では、APGのtabpanelとUSWDSの5例題を原典から選び、実行後の別CLIで照合する。指定パネルのIDを探索器に入力しない。APG Tabsを両端末で再試行し、既存の390×844に加えて、画面幅でブロックした比較対象には430×932も同条件の前後ペアで計測する。

APG Disclosure CardのPCで確定した3遷移はnative detailsだった。記事内の3枚の例題カードは開閉先に登録フォームを含むため、保護対象とした。Mobileの前後ペアは実Viewport 394×853、期待390×844の差でGateに止まった。条件変更と実測値を分け、保護条件と正式Captureの判定を維持する。

three.js AnimationのPC失敗は、適格だった2回のProbe自体が2,916msと4,165msかかっていた。ブラウザ内処理時間をホスト側の所要時間と別に計測する。鳴潮Mobileでは7秒台にようやくフォント待ちが終わり、2標本で期限に達した。フォントが準備できた時点から既存の標本間隔で観測を始める。標本の個数、閾値、タイムアウト値は同じ。

Canvas 2DとWebGLの独立Fixtureでは入力で左側の領域、Idleで別領域を変え、DOM Stateは維持した。Floating UIのFixtureでは別領域にあるパネルを開き、Carouselを切り替え、同じContext内の検出と独立ContextでのReplayを分けて検証した。TooltipはDesktopで自然なHoverを行い、Mobileの未実施を別に評価する。通信が必要なUIや保護Dialogを使う経路は操作なしとして記録する。

後続の資料では `verified_ui_effect`、`scroll_navigation`、`viewport_pixel_difference` それぞれのJSON PointerをDiscovery Logに付ける。目的の状態、操作列、時刻、画素差を別々に確認できる。最終CIの結果が揃っても、未探索経路を探索済みにしない。

Graph先行によりVue RouterのPCでも2件の実入力まで進んだ。Mobileと同様、目的URLの照合で未確定。各操作ウィンドウにCDPの同一Document遷移イベントが2件あり、main-frame外のリソース失敗や未許可Document Navigationが直接原因だという根拠は得られていない。失敗時に実URLのHash・同一Origin・同一path・.html差・query/fragment有無・許可判定を追加で記録する。遷移の結果を既存Graphへ無条件に取り込まない。

学マスMobileの最初の再試行は12/13。残り1件はSource Stateの照合で停止した。前回の10/13と合わせ、ライブ状態での再現失敗は継続。退行や改善の因果を単一試行から帰属しない。ゼンゼロPCの再試行は通常HoverとNested Hoverで計12件未確認（Identity/曖昧7、Hover timeout4、表示位置への移動timeout1）。旧結果13件とは候補構成が異なる。新規FixtureのPC／Mobileは各18/18。

### 例題単位の評価と複数Scroll入力

[例題判定付きの比較CI](https://github.com/DarumaPPAP/DesignMemory/actions/runs/48140780108) では、APG Tabsの4パネルすべてをPC／Mobileで通常操作により確認した。PCの再試行でも4/4。USWDS Accordionは430×932のMobile比較で、検証対象5パネルを5/5確認した。対照の許可済みAnchorのみの実行では、これらのパネルに対する確定した状態変化は0件。APG Disclosure CardのPCでは3/3が保護対象と判定され入力0件。Mobileでは390×844と430×932のいずれもViewport不一致。端末条件を変えただけでは解消しなかった。

同じCIのthree.js Animation PCでは、ブラウザ内のReadiness関数は各0.5〜1.3ms、ホスト側の往復は約3.45〜6.33秒だった。DOM検査そのものより、ブラウザと外側の間の待機に時間を使っている。待機の内部内訳までは未確定。同じ三標本をブラウザ内で500ms以上空けて一度に返す比較を追加した。ホスト側で従来の期限を過ぎた結果、短い標本間隔、標本不足は不合格にする。

旧鳴潮ArtifactではPCの3回目、Mobileの2回目の入力後に許可範囲内のURL変化を観測した。最終的に許可済み遷移を観測した固定Viewportスキャンだけを複数入力候補へ変換し、途中の可視構造と末尾URLを独立Contextで照合する。1回の入力で進まないライブ試行に対し、推測で入力を追加しない。合成Fixtureでは、2回入力でのHistory遷移、その後のUI操作、Canvas 2DとWebGLの画素差を各端末で確認した。拡張した独立FixtureはPC／Mobile各19/19。

### Vue RouterのURL照合修正

[追加診断CI](https://github.com/DarumaPPAP/DesignMemory/actions/runs/48142070845) のMobileでは、2件とも入力後のURL Hashが、許可済みの2記事に対応する実際の `.html` 付きURLと一致した。両URLが公開記事として200を返すことを確認した。既知の2つの完全一致だけを目的URLの照合に使用し、別の記事、外部Origin、query、未許可Fragmentには適用しない。Graphと証跡ではブラウザが観測したURLをそのまま保持する。PCの同じ試行は1件が入力の安定性、1件が元ページを開く段階で止まり、別の失敗として記録した。[Composition API](https://router.vuejs.org/guide/advanced/composition-api.html) / [Navigation Failures](https://router.vuejs.org/guide/advanced/navigation-failures.html)

同CIでthree.js Animation PCはブラウザ内の3標本が適格でも、受信に12.759秒かかったため8秒のGateで停止した。Geometry Shapesの画素観測、合成WebGLの検証とは区別する。APG Tabsは両端末の観測済み試行で4/4、USWDS Accordionは標準PC／Mobileで5/5を確認。いずれも各例題に対して一度以上、他のState経路を新規Contextから再現して実操作を確認した。APG Disclosure CardではMobileの両Viewport条件が引き続き不適格。ゼンゼロMobileでは独立2試行とも各85候補、PCのHover未確認は前回13件に対し11件だった。サイト変動と差分の因果は未確定。
