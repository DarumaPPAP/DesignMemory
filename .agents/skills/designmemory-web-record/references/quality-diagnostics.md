# 録画品質の診断・比較（問題発生時のみ）

正式な新規録画はLocal Codex / Windows / OBS WGCのみ。これは品質不足を診断する補助手順であり、別Backendの採用・自動導入・Cloud録画を許可するものではない。適切な既存元動画がある場合は再取得不要。

## 構図と初回状態

- 基準録画とViewport、DPR、ブラウザ枠、対象要素、表示状態を照合する。操作距離は実座標や視覚ランドマークの正規化位置・占有率から補正する。予備観測は別コンテキストで行い、初回Loaderや登場演出を温めない。単一ランドマーク一致を全構図の一致としない。実画像で主役の見切れ・固定UI・終了状態を確認する。
- #53のZZZでのランドマーク誤差351→7pxは成功1組（2試行cancelled）の過去実測。1106px等はサイト固有で既定値にしない。

## Scroll / Swipe が停止構図を通過した場合

同じ端末・計画revision・対象タスクの予備観測、確定計画、録画引継ぎ、実操作ログ、元動画と判定記録を対応付ける。異なる世代の記録を混ぜず、最初に差が出た箇所と見落とした箇所を別々に報告する。

1. **計画**：開始状態とViewportを揃え、予備観測で目的の構図に達した操作と、確定した操作・終了条件を比べる。探索操作が残った計画や停止位置が曖昧な計画は改訂・再確定に戻す。引継ぎだけが古ければ現行計画から再生成する。
2. **実行**：引継ぎと実入力の順序・量・反復を比べる。動画で最後の入力後の惰性やスナップも確認し、追加入力と区別する。時刻が未同期なら前後関係を断定しない。初期状態やページ側の変化も候補に残す。
3. **判定**：目的の構図を一瞬通っただけか、演出が落ち着いた終了時にも満たすかを連続再生で確認する。通過を合格にしていた場合は、超過の原因とは別に判定根拠を見直す。証跡不足は原因未確定とし、品質を確認できるまで該当録画を引き渡さない。

## 描画と録画の切り分け

1. 同じサイト状態・端末・Viewport・正規操作・予算・合格条件を事前固定。録画なし/あり、計測なし/ありを分ける。同一条件を原則3反復以上、順序変更し、環境差・欠測を明示する。
2. BrowserのGPU実デバイスとfeatureStatus、CPU/GPU利用状況、Encoder、OBS rendering/encoding lag、実CPU時間、実FPSを可能な範囲で記録。Software fallbackを実GPUと混同しない。ブラウザ描画、画面取得、Encoder入力/出力の時刻・欠落は分離する。
3. 必要時のみ短時間の別診断試行でrAF、LoAF、CDP Trace（FrameSequenceTracker、PipelineReporter、FramePresented等、実際に取得したもの）を確認する。rAFは物理提示ではない。LoAFは50ms超のMain Thread関連診断で全描画欠落を表さない。Traceイベントの定義・区間を確認できない場合はDrop率を合算せず未観測とする。Trace欠落や上限超過は範囲を絞る。正式録画と重い計測を同時に実施しない。
4. 元動画全フレームの縮小ROI差分・連続近静止区間・表示状態順を必要に応じ機械診断する。ROI/閾値/区間/時刻基準を比較前に固定し、意図的停止と欠落候補を区別する。全フレームをAIに送らず既存2〜12サンプル予算を守る。PTS/CFR・デコード成功だけで忠実性を保証しない。
5. 実動画を連続視聴した人間または動画対応Agentが元Hash・範囲・観測結果を記録する。再生ツール動作、再生側Drop、静止フレームだけでは連続視聴済みとしない。未確認はplayback_reviewed=false、品質不足はBLOCKED。正式取込に不採用素材を混ぜない。
6. WGC設定・Hardware Encoder・FPSの変更は1要因ずつ、計画と既存予算の範囲で比較。別方式の研究、追加費用・依存・権限・予算拡大はユーザー承認が必要。[比較検証規約](../../../../docs/dynamic-analysis.md#取得方式ai分析品質の比較検証)に従い、視覚品質・独立正解・AI観測精度・コストを別判定する。

## 過去検証の参照（正式録画の候補ではない）

- [#49](https://github.com/DarumaPPAP/DesignMemory/pull/49)：旧X11の時刻安定性、Native CDPの不安定性。全サイト保証なし。
- [#52](https://github.com/DarumaPPAP/DesignMemory/pull/52)：旧3録画の技術的v4 E2E通過。連続視聴未実施。
- [#53](https://github.com/DarumaPPAP/DesignMemory/pull/53)：構図補正・全フレーム差分の試作。
- [#54](https://github.com/DarumaPPAP/DesignMemory/pull/54)：2 vCPU、2反復のCPU競合調査。Encoder 1 threadでCPU時間中央値24.1%減、近静止改善は不一致。録画なしにも描画遅延、実提示間隔未取得。
- [#56](https://github.com/DarumaPPAP/DesignMemory/pull/56)〜[#61](https://github.com/DarumaPPAP/DesignMemory/pull/61)：旧Cloud方式の追加比較。現行WGC運用とは区別し、検証コードを正式mainへ導入しない。
- [#55の旧バックエンド資料（固定SHA）](https://github.com/DarumaPPAP/DesignMemory/blob/aa121c13e8fe30593930a84667e61ff1e8c6062fd5a2f2a01bc47cef6ac7f546/.agents/skills/designmemory-analyze/references/dynamic-capture-backends.md)：Playwright Screencast、Cap、TabCapture、Kap、RecordMateの公開実装・資料調査。旧候補表は履歴として保持し、現在の採用・性能の根拠にしない。依存追加なし。

参考：[Chromium jank調査](https://chromium.googlesource.com/chromium/src/+/main/docs/speed/debug-janks.md) / [LoAF](https://developer.chrome.com/docs/web-platform/long-animation-frames) / [Perfetto CPU Scheduling](https://perfetto.dev/docs/data-sources/cpu-scheduling)。