---
name: designmemory-web-capture
description: Capture and verify real static screenshots of public DesignMemory website pages and explicitly planned UI states using existing capture tooling. Use for Full Page, Detail, viewport and screenshot collection; not video recording, registration, design analysis, or site-wide discovery.
---

# Web静的資料取得

公開Website専用。ChatGPT Work / Local Codexで、実PNGと既存取得Manifestを作る。正式登録・解析・PR作成はこのSkillの責務外。

## 手順

1. 最新対象HEAD・AGENTS.md・docs/library-structure.mdを確認。対象URL、端末（pc/mobile）、取得対象・許可された状態を明確にする。確定した収集計画があれば対象・条件に従う。承認済み計画は [収集CLI](../../../docs/material-collection.md) で実行する。計画に適合するGraph経路以外の状態・Variantは明示された正規操作で手動取得し結果契約に記録する。任意のサイト巡回は禁止。
2. [取得手順](../designmemory-register-web/references/capture.md)、[通常画面Gate](../designmemory-register-web/references/normal-page-gate.md)、[Full Page First + Detail Capture](../designmemory-register-web/references/scroll-capture.md) を使用する。既存の端末プロファイル・表示安定・画像予算・再試行規約を維持する。
3. 対象端末ごとに空の一時作業領域で `python tools/capture_web.py "<URL>" --device pc --output .cache/web-capture/<run-id> --interactive` を実行する（Mobileは --device mobile と独立出力先）。実画像を扱える別ブラウザも既存契約に従えば使用可。Cookie/告知は許可された通常UIのみ。
4. 全PNGを開く。先頭〜末尾のDetail連続性、Full Pageとの一致、固定UI・遅延ロード・寸法・遮蔽を確認。Native Full Page不正時のみ既存合成手順を使う。未承認画像はassetsから除外しerrorsに理由を残す。visual_reviewを各実PNGのSHA-256と最終URLに結び付ける。pendingを承認済みとしない。
5. 追加のHover・Menu等の静止状態は明示された対象を通常操作で取得し、対象・操作前後・端末・最終URL・時刻・実ファイルHashを作業領域で記録する。既存Manifestのrole契約に収まらない画像は別の一時素材として保持し、偽のrole・座標で正式登録しない。動的挙動の判定や静止画からのMotion推定は禁止。状態別素材が既存契約に収まらない場合は正式取込をBLOCKEDとする。
6. 取得済みPNG、既存形式manifest.json、追加素材の実ファイルと記録、未取得項目を返す。全体Layout品質Gateとスクロール範囲は独立して報告。取得済み資料の利用可否は後続の計画完了Gateで判断する。

## 境界

- 計画中・取得中に新たなVariantや予期しない状態差を発見した場合は[発見記録](../../../docs/design-discovery.md)へ観測・根拠・未確認範囲を引き継ぐ。技術的な失敗とデザイン候補を独立判定し、候補のために確定計画を無断変更しない。

- 通常画面の正式登録は [designmemory-register-web](../designmemory-register-web/SKILL.md) に引き継ぐ。登録するまでは作業領域だけに保存し、libraryを書き換えない。
- 同一端末・同一取得一式の元PNGを保持。別端末や旧取得の画像で不足を埋めない。
- 生のHTML/JS/CSSの一括保存、動画録画、デザイン分析、認証・CAPTCHA回避、DOM/CSS変更、素材の加工は禁止。
- CLI、ブラウザまたは画像確認手段が不足している場合は制約を報告し、取得完了を主張しない。