# Layout — Template / Home

[ページ概要](template_home.md) / [分析Index](template_home_analysis_index.md)

## 概要

![ヒーロー領域](assets/hero.svg)

一覧を左、キャラクターを中央、情報を右に配置し、操作・視覚的な主役・詳細の役割を分けています。ページ下部は横方向のカード群と広い導線に切り替わります。

## 全体構成

### Layout Map

[![全体構成と領域番号](assets/layout-map.svg)](assets/layout-map.svg)

### Wireframe

[![領域の抽象化](assets/wireframe.svg)](assets/wireframe.svg)

| 番号 | 領域 | 役割 |
|:---:|---|---|
| 01 | Header | サイト全体の移動 |
| 02 | Selection | キャラクター選択 |
| 03 | Illustration | 選択対象を大きく表示 |
| 04 | Detail | 名前・説明・操作 |
| 05 | News | 更新情報 |
| 06 | World | 世界観への導線 |
| 07 | Footer | 補助情報 |

## 領域間の関係

### ヒーロー：選択・表示・詳細

[冒頭のヒーロー領域](assets/hero.svg)を参照します。

#### 配置と視覚的階層

中央の立ち絵はカード一覧や説明パネルより大きな面積を占めています。左側の一覧は小さな矩形を反復し、右側の情報は大きな名前と細い区切り線で階層を作ります。

この構成は、中央のイラストを主役にしつつ、左右を操作と情報の補助にする意図として解釈できます。視線計測による裏付けはありません。

#### 整列と余白

左右の操作領域には外周から一定の距離を取り、中央との間に境界を設けています。カードの内側と詳細の文字は左端を基準に整列します。

### 下部：情報密度の切り替え

[全体図のNews・World領域](assets/full-page.svg)

Newsは均等幅のカードが横に並び、Worldは横長の単一面に切り替わります。反復する小さな情報と、強い単独導線を交互に見せることでページのリズムを変える構成です。

## 応用方法

キャラクター、装備、車両など、選択対象を大きく見せたい画面に応用できます。操作領域と表示領域のサイズを固定すると、選択対象の切り替えによる配置の変化を抑えられます。

画面幅が不足する場合は、同じ3列を維持するのではなく、別途Mobileの構成を検討します。この見本から実サイトのResponsive挙動や内部CSSは判断できません。


---

<details>
<summary>Metadata / 登録情報</summary>

以下はMetadata v2の構造例です。未取得のID・Hash等は正式データとして使用できません。

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `null` |
| genre | `"layout"` |
| title | `"Layout — Template / Home"` |
| run_ids | `[]` |

</details>
