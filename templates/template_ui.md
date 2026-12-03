# UI — Template：再利用技法

[サイト一覧](template_index.md)

ページ分析をそのまま転載するのではなく、別の制作で再利用できる設計方法として整理した見本です。

## 形状を変えずに選択状態を伝える

![選択と通常のカード](home/assets/card-detail.svg)

### 観測した特徴

合成カードの通常・選択状態では外形が同じで、面と外枠・下辺の線の明度が異なります。

### 技法（解釈）

カードの外形とサイズを共通にし、面・輪郭・補助線を状態に応じて変更します。選択中の要素を強調しながら、周囲の要素の配置を保つ方法です。

### 適用条件

選択一覧が一定のグリッドに並ぶ場合や、選択状態と詳細表示が連動する画面に適しています。選択中の要素を物理的に拡大することが主演出の場合は別の方式が必要です。

### 応用例

キャラクター選択、装備選択、スキル一覧。色の差に加え、補助線や状態表示を組み合わせると識別しやすくなります。

### 適用上の注意

選択状態が色覚の違いなどで識別できるかは実際のUIで確認します。合成例から実装方式や操作の有効性は断定しません。

### 元分析

[HomeのCharacter Card](home/template_home_ui.md#character-card) / [分析Index](home/template_home_analysis_index.md) / [比較図](home/assets/card-detail.svg)

この技法は合成例からの抽象化であり、正式なDistillのRun参照・UUID・Hashはありません。


---

<details>
<summary>Metadata / 登録情報</summary>

以下はMetadata v2の構造例です。未取得のID・Hash等は正式データとして使用できません。

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"design-knowledge"` |
| source_id | `null` |
| genre | `"ui"` |
| title | `"UI — Template：再利用技法"` |
| items | `[]` |

正式登録では items に技法の安定ID・name・scope・evidence（page / resource_id / run_id / path / sha256）を記録します。合成例は根拠として登録しません。

</details>
