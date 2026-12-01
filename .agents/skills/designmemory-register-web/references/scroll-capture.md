# 縦長ページ・スクロール取得

先頭Viewportだけでは下部のセクション、配置変化、UI、固定要素を分析できない。長さに関係なく、Desktop・Mobileの通常画面を先頭から最下部まで実際にスクロールして観測する。

## 手順

1. [通常画面Gate](normal-page-gate.md)を完了。学マスHomeの提示例では橙のヘッダー、メインビジュアル、縦書きコピーが見える。左下のショップ・配信バナー、右下の上向きボタンなどサイト本来の固定UIは残す。現在のデザインが例と異なる場合も対象ページの通常状態を確認する。
2. 同一コンテキスト・同一Viewportで先頭（y=0）を撮影。下へスクロールし遅延ロード・演出の表示を待ち、約20%重複する画面を順に撮影。最終位置は下端に合わせる。画像の連結やDOM/CSS変更は行わない。
3. 各PNGの実測CSS pxのy、document_height、viewport width/heightを記録。CSSピクセルスケールで撮影する。固定UIが反復する状態も保存する。重複区間で実際に内容が連続することを確認。
4. 全セクションと末尾を目視。スクロールロック、別URL、空白、読み込み途中、遮蔽を検出したら撮り直すか未取得とする。文書高が途中で変わる場合は安定後に再取得するかPARTIAL。内部スクロール領域や無限スクロールで完全な観測ができない場合も制約を記載。
5. 各PNGを目視承認し未承認画像を除外。両Viewportの同一寸法・同一文書高で先頭〜末尾の範囲が隙間なく揃う場合のみCAPTURED。片方不足・先頭のみ・途中欠落はPARTIAL。両方失敗は明示URL_ONLYまたはFAILED。

## 保存・上限

先頭は desktop.png / mobile.png、続きは desktop-scroll-001.png / mobile-scroll-001.png 等。roleも同じ小文字名。案3のassets/直下。衝突時は既存規約のHash suffix。最新の一式だけで範囲を算出し旧画像で不足を補わない。Full Pageは高さ12000 CSS px以下の任意の補足（desktop-full / mobile-full）であり、実スクロールの代替ではない。

自動取得は各Viewport最大40枚・120秒の探索予算（個別操作timeoutは別）。上限到達や表示不安定は未取得範囲と理由を報告。CLIは幾何学的範囲と画像寸法を検証するが、固定UIによる遮蔽、内容の真正性、すべての動的状態を自動保証しない。

```sh
python tools/capture_web.py "https://example.com/" --output .cache/web-capture/run-001 --interactive
```

--interactiveは手元の隔離ブラウザを操作できる場合のみ。正規UIで通常画面にした後Enterし同一コンテキストで撮影する。ヘッドレスはスクロールを試すだけで、全PNGはpending。Work等の別ブラウザでも同じ契約のManifestを使用する。--max-framesで上限を減らせる。--full-pageは任意。
