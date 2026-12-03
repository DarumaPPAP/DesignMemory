# Full Page First + Detail Capture

## 目的

Full Pageはページ全体のLayout、セクション順序、余白、情報密度の変化、Visual Identityの把握に用いる。Detailは詳細UI・質感・実Viewportの固定UI・表示変化を観測する。Full Pageだけで実スクロールを省略しない。

## 手順（Desktop / Mobileそれぞれ）

1. [通常画面Gate](normal-page-gate.md)を完了。Cookie・初回告知を解消し、サイト本来の固定UIを残す。
2. 同一コンテキスト・Viewportで先頭（y=0）から末尾まで実スクロールし、遅延ロードや表示変化を確認。約20%重複するDetail画像を取得。各PNGの実測CSS pxのy、document_height、viewport width/heightを記録し、隣接画像の内容を照合。
3. 最下部到達後、同じコンテキストで先頭へ戻る。URL・Viewport・文書高・通常画面の安定を確認し、Playwrightの full_page=True / scale="css" または同等のブラウザ機能で全体を1枚撮影。スクロール前の全体撮影で代用しない。
4. Full Pageを実際に開き、先頭・途中・末尾、欠落、未ロード、異常な空白、切断、遮蔽をDetailと照合。PNG高は実測文書高、幅はViewportのCSS幅と一致させる。固定・sticky要素、動画は撮影方式・時刻で異なり得るため実Viewport画像を根拠にする。
5. 全PNGのvisual_reviewを個別に記録し、未承認画像は除外。Full Pageは原則取得するが、ブラウザ制約・容量・動的文書高・未ロード等で正常に取得できない場合は具体的理由をerrorsへ記録しDetailへフォールバック。短いページ（文書高=Viewport高）は先頭画像が全体を兼ね、重複保存しない。
6. 対象端末のViewportの同一寸法・同一文書高で実スクロール範囲が先頭〜末尾まで揃う場合のみCAPTURED。Full Pageの取得可否は別途報告し、Full Pageだけで不足範囲を補わない。対象端末の途中欠落はPARTIAL、画像なしは明示URL_ONLYまたはFAILED。別端末の結果は影響しない。

## 保存・上限

assets/直下に desktop-full.png / mobile-full.png、先頭 desktop.png / mobile.png、続き desktop-scroll-001.png / mobile-scroll-001.png 等を保存。衝突時は既存のHash suffix。旧素材で最新範囲を補わない。画像連結、DOM/CSS改変、固定UI強制削除は禁止。

自動Detail取得は各Viewport最大40枚・120秒の探索予算（個別操作timeoutは別）。文書寸法の変化時は旧pending画像を破棄し、同じ予算内で1回だけ先頭から再試行する。取得直後にPNGの形式・バイト数・実寸法を照合し、不正画像はManifestへ追加しない。Full Pageの標準安全予算は最大24,000,000画素・各辺32,767 CSS px以下・既存の登録PNG上限20 MiB。これらはDesignMemoryの暫定予算でPlaywrightの保証上限ではない。超過や表示不安定の場合は無理に撮影せず理由を報告。CLIはネイティブFull PageとDetailの中央領域を縮小比較し、広範囲に大きな差があればFull Pageだけ除外する。固定UIの端部差を減らすためのヒューリスティックであり、動画等の状態差でも除外され得る。検出漏れもあり、通常画面・意味の一致は目視必須。画像連結やDOM変更で補完しない。

```sh
python tools/capture_web.py "https://example.com/" --device pc --output .cache/web-capture/run-001 --interactive
```

Full PageはCLIの既定動作。--full-pageは互換のため使用可。--no-full-pageは制約がある場合の明示例外。--max-framesはDetailの取得予算。--interactiveは正規UI操作後に同一コンテキストで撮影する。全PNGはpendingで目視承認必須。Work等の別ブラウザでも同じ取得順序・実測・Manifest契約を使用する。
