# ゼンレスゾーンゼロ — Layout

[サイト一覧](zenless_index.md) / PC 日本語版の各項目に示す画面に限定。録画の番号は映像内のフレームで、操作時計との同期や音声は評価対象外。

## 上段で次を予告し、下段に比較用の列を収める

![ニュース 上段で次を予告し、下段に比較用の列を収める](ja-jp-news/assets/analysis-r02-e1-layout-map.png)

![映像資料 上段で次を予告し、下段に比較用の列を収める](ja-jp-video/assets/analysis-r01-e1-layout-map.png)

![ニュース情報 上段で次を予告し、下段に比較用の列を収める](ja-jp-news/assets/analysis-r03-e1-layout-map.png)

![映像資料 上段で次を予告し、下段に比較用の列を収める](ja-jp-video/assets/analysis-r02-e1-layout-map.png)

### 観測した特徴

ニュース上段は大判二枚の先にも画像が見え、映像資料も右端で大判が切れる。分類帯より下はどちらも三列で揃う。

今回の一覧はいずれも三列三段で、記事は分類札と日付、映像は日付が題名の先にある。分類は四つと五つで異なる。

### 抽出した技法（解釈）

一部だけ見せる領域と全幅を見渡せる領域を上下で分けると、おすすめと総覧の読み方を切り替えやすい。

大判の左端を分類帯と一列目に揃えると、横へ続く候補を見た後に同じ起点から縦に比較できる。

### 応用方法

新作と全商品が同居するページで、下段の列幅から左端を決める。上段だけ倍率を変え、次の写真の縁を残す。

一段目と一覧の開始位置を揃え、分類数の差は帯の右端で吸収する。

### 適用上の注意

横送りの動作はこの比較からは分からない。価格や期限など必読の文字を切れる側に置かない。

右側の予告が見えない幅では送り方向を別の印で示す。

### 根拠

- [ニュース Run 2](ja-jp-news/zenless_ja-jp-news_analysis_index.md#run-2)
- [映像資料 Run 1](ja-jp-video/zenless_ja-jp-video_analysis_index.md#run-1)

- [ニュース情報 Run 3](ja-jp-news/zenless_ja-jp-news_analysis_index.md#run-3)
- [映像資料 Run 2](ja-jp-video/zenless_ja-jp-video_analysis_index.md#run-2)

## 人物と所属の候補を直交する二辺に置く

![ニコ 人物と所属の候補を直交する二辺に置く](ja-jp-character/assets/analysis-r02-e1-layout-map.png)

![ビリー 人物と所属の候補を直交する二辺に置く](ja-jp-character-b80d86903413d303/assets/analysis-r02-e1-layout-map.png)

![ニコ・デマラ 人物と所属の候補を直交する二辺に置く](ja-jp-character/assets/analysis-r03-e1-layout-map.png)

![スターライト・ビリー 人物と所属の候補を直交する二辺に置く](ja-jp-character-b80d86903413d303/assets/analysis-r03-e1-layout-map.png)

### 観測した特徴

二人とも左に大きな人物、右に名前と説明があり、その下に顔の列、さらに右端に紋章の列がある。

ニコでは中央、ビリーでは左の顔が明るい。人物が変わっても右端の陣営列と説明下の顔列は動かない。

### 抽出した技法（解釈）

小窓と紋章を別の軸に沿わせると、同じ階層の候補と、集合を変える入口を位置から見分けやすい。

現在の顔の位置が異なっても所属は同じ辺から探せる。

### 応用方法

クラス別のユニット図鑑なら、本文の下に同職の顔、外側にクラス記号を置く。最長の説明でも両列が接触しない幅を検証する。

親と子のそれぞれに固定の探索方向を割り当てる。

### 適用上の注意

紋章だけでは所属名は読めない。初見の利用者には文字の補足とキーボード移動順が必要。

説明が縦に伸びたときに顔列が押し出されないかを調べる。

### 根拠

- [ニコ Run 2](ja-jp-character/zenless_ja-jp-character_analysis_index.md#run-2)
- [ビリー Run 2](ja-jp-character-b80d86903413d303/zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-2)

- [ニコ・デマラ Run 3](ja-jp-character/zenless_ja-jp-character_analysis_index.md#run-3)
- [スターライト・ビリー Run 3](ja-jp-character-b80d86903413d303/zenless_ja-jp-character-b80d86903413d303_analysis_index.md#run-3)

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"design-knowledge"` |
| source_id | `"4e943526-36b5-442c-b55a-947846400bd7"` |
| genre | `"layout"` |
| title | `"ゼンレスゾーンゼロ — Layout"` |
| items | `[{"id":"preview-grid","name":"上段で次を予告し、下段に比較用の列を収める","scope":"cross-page","evidence":[{"page":"ja-jp-news","resource_id":"ba9c2f75-be89-4a07-983d-15c9075c3045","run_id":"b1be4b6a-9091-490d-a264-abd485631939","path":"assets/analysis-r02-e1-layout-map.png","sha256":"44726b261e7fc5f925b9832025cfdc0080cf09bc4a9e70b39d884d13a06e6c4d"},{"page":"ja-jp-video","resource_id":"485bef03-229e-40bf-8462-a0924ff97928","run_id":"c7d9bfba-a593-4495-bb05-7dcec6460c2f","path":"assets/analysis-r01-e1-layout-map.png","sha256":"b65dcbbcd205b451884b79e8825d348e573f79b1019e42e4e1607c99ba42812b"},{"page":"ja-jp-news","resource_id":"ba9c2f75-be89-4a07-983d-15c9075c3045","run_id":"a0cdb5ca-5070-495a-be84-7d5a3ff077dc","path":"assets/analysis-r03-e1-layout-map.png","sha256":"cab2a77fa6b4a40f8037bbd289545f5a97ad2a77ca8121ce31bd5e26373b6e39"},{"page":"ja-jp-video","resource_id":"485bef03-229e-40bf-8462-a0924ff97928","run_id":"030d3bf7-307d-42d3-8a72-9799029ed296","path":"assets/analysis-r02-e1-layout-map.png","sha256":"ec236020ada2cbb650e68d0ee95eba7db0020449e3f5be2dfdade29724a1fe26"}]},{"id":"two-axes","name":"人物と所属の候補を直交する二辺に置く","scope":"cross-page","evidence":[{"page":"ja-jp-character","resource_id":"cfa02c53-4d36-4059-808f-fa4fc0469b95","run_id":"38b314a4-a132-46c7-9590-e62f06ac00e7","path":"assets/analysis-r02-e1-layout-map.png","sha256":"487e8f1fc5d6ada2d1a410f0d30756d4a36f720caa97d51706abfa02e81ca4e5"},{"page":"ja-jp-character-b80d86903413d303","resource_id":"4c3cb172-c307-4a29-a146-129ea33b92ab","run_id":"ec78f5c3-751f-4f96-ace4-db8564630ddf","path":"assets/analysis-r02-e1-layout-map.png","sha256":"66d469f7944f9e8514cb2dfbc2d1329f34f80b1f38b7d211210f33a22e441f6f"},{"page":"ja-jp-character","resource_id":"cfa02c53-4d36-4059-808f-fa4fc0469b95","run_id":"4c56a6ea-0b65-4f5a-a86f-4f5b2b679a47","path":"assets/analysis-r03-e1-layout-map.png","sha256":"6d5fafb76a79a46d5c29faf42002947a99c822b830129d3d7b2d38d6352247cf"},{"page":"ja-jp-character-b80d86903413d303","resource_id":"4c3cb172-c307-4a29-a146-129ea33b92ab","run_id":"8f10c21c-4a02-42fc-b356-84236fa10f7b","path":"assets/analysis-r03-e1-layout-map.png","sha256":"6dfeccd729b2386dc5f6ef5c9018e6e10c0f3d6da5853a4d04cc9e8ea8e7734b"}]}]` |

</details>
