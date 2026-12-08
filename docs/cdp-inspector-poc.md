# CDP Inspector PoC — Phase 01

基点 main `2edc0a8787f329efa9f7c6998135b4b5286e657a59401fbe90a2939ceab0526c`。検証専用PR。Website限定。CDPの取得能力を確認し、正式Skillを固定する前に証拠と限界を明らかにする。Library/既存Skill/CLI/Schema/予算を変更しない。録画なし。

## 実行

```sh
python -m pip install -r tools/requirements.txt
python -m playwright install chromium
python tools/web_inspect.py --fixture --device pc --output .cache/cdp-poc/pc
python tools/web_inspect.py --fixture --device mobile --output .cache/cdp-poc/mobile
python -m unittest discover -s tools/tests -p test_web_inspect.py -v
```

ブラウザ検証は DESIGNMEMORY_CDP_TESTS=1。出力先は未作成ディレクトリ。既存端末設定 context_options を再利用。fixtureは Playwright route.fulfill で単一HTMLを供給し、それ以外を遮断。実URL受付なし、実サイトの探索・操作は未実装。CDP Sessionは独立contextでページ遷移前に監視開始。保存するのは限定した属性/Style/座標、AX role集計、イベント種別/受信時刻、候補要素のCSS/Listenerのみ。生DOM/JS/通信本文/認証情報は出力しない。行数・イベント上限超過や取得失敗は明示。汎用利用時のネットワーク隔離・リダイレクト/サブリソース制約・URL/属性の秘密除去は別途設計必須。

## Gate

PC: DOM/Layout、AX、Viewport、responsive領域、初回CSS animation、navigation/lifecycle/network、委譲click listener、hover style/適用ルール/transition event、menu状態、同一Document遷移。Mobile: 同じ観点からhoverを除きtapでmenu/navigation。プロトコルエラー・切り捨てゼロ。既知fixtureの観測能力を検証するもので、未知の候補発見率や全サイト網羅を測定しない。CSS疑似要素自体の変化、iframe/OOPIF、Shadow DOM、Canvas/WebGL、独自JS motion、複雑な初回Loading、Scroll探索、replay、State Graph、Plan Gateは後続。イベント受信時刻はPTS/実提示時刻ではない。

## 公式CLIとの比較（仕様調査、実測とは区別）

| 観点 | Playwright + CDP Session | Chrome DevTools CLI |
|---|---|---|
| 既存依存 | Python/Playwrightを再利用 | Node/npm、CLI/daemonの導入が必要 |
| 構造・操作 | DOMSnapshot、AX、明示した操作 | take_snapshot、hover/click、evaluate_script |
| CDPイベント購読 | Sessionから直接選択 | 公開Skillの標準コマンドで同等の任意購読は確認できず。追加調査が必要 |
| 出力 | 必要な根拠に正規化 | JSON/Markdown、UIDを使った操作 |
| 状態維持 | 同一Context・Session | daemon経由でページ状態維持 |
| 実行比較 | このPRでfixture計測 | 未実行。環境・CLI Version固定後に同じfixture、同じ操作・観測単位で比較 |

公式 [CDP DOMSnapshot](https://chromedevtools.github.io/devtools-protocol/tot/DOMSnapshot/) / [CSS](https://chromedevtools.github.io/devtools-protocol/tot/CSS/) / [DOMDebugger](https://chromedevtools.github.io/devtools-protocol/tot/DOMDebugger/) / [Animation](https://chromedevtools.github.io/devtools-protocol/tot/Animation/) / [Chrome DevTools CLI](https://developer.chrome.com/docs/devtools/agents/cli) / [公式Skill](https://github.com/ChromeDevTools/chrome-devtools-mcp/tree/main/skills/chrome-devtools-cli)。公式CLIは実行比較完了まで採用判断を確定しない。既存依存を優先したPoCであり、恒久的な追加依存は導入しない。
