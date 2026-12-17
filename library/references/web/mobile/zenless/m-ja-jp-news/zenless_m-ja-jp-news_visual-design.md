# Visual Design — ゼンレスゾーンゼロ — M Ja Jp News：デザイン分析

[ページ概要](zenless_m-ja-jp-news.md) / [分析Index](zenless_m-ja-jp-news_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [全体的な視覚特徴](#run-2-item-1) | [Run 2](zenless_m-ja-jp-news_analysis_index.md#run-2) |
| [全体的な視覚特徴](#run-1-item-1) | [Run 1](zenless_m-ja-jp-news_analysis_index.md#run-1) |
| [初項の日付と蛍光色の分類札](#run-1-item-2) | [Run 1](zenless_m-ja-jp-news_analysis_index.md#run-1) |

<a name="run-2"></a>
<a name="run-2-item-1"></a>

## 全体的な視覚特徴

[Run 2・根拠と観測範囲](zenless_m-ja-jp-news_analysis_index.md#run-2)

![観測画像](assets/mobile-scroll-006.png)

ニュース末尾の配信登録と運営表記。メールアドレス欄の下に同意欄、黄緑の登録面、言語表示、白い運営ロゴが縦に続く。

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 全体的な視覚特徴

[Run 1・根拠と観測範囲](zenless_m-ja-jp-news_analysis_index.md#run-1)

![観測画像](assets/mobile-full.png)

一列の記事を日付と小札で区切る。黒い分類帯の下は横幅約350pxの写真が一列。日付、小さい分類、太い表題の順を繰り返し、最後にさらに表示がある。

<a name="run-1-item-2"></a>

## 初項の日付と蛍光色の分類札

[Run 1・根拠と観測範囲](zenless_m-ja-jp-news_analysis_index.md#run-1)

要素番号 03 · Web UI

![初項の日付と蛍光色の分類札](assets/analysis-r01-03-motif-e2.png)

[元画像](assets/mobile.png) の切り抜き / [Element Map 03](assets/analysis-r01-e2-map.png)

### 造形・配色・質感の観測

#### 構図

- 画像下に黒い日付、そのすぐ右に黄緑文字の小さな黒札があり、見出しは次の行にある。

### 解釈（仮説）

細い情報が見出しの行頭を奪わず記事の種類を示す。

### 応用方法

短い状態語だけを日付に添え、長い表題は独立した行へ流す。

### 適用上の注意

概要の行数と有無で密度が変わる。追加読込後の状態は対象外。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"0d85e130-a581-417e-87a1-0b49aeb41b7d"` |
| genre | `"visual-design"` |
| title | `"Visual Design — ゼンレスゾーンゼロ — M Ja Jp News：デザイン分析"` |
| run_ids | `["869ab923-a127-4220-9b30-d990ea540aae","a87fdc67-0521-44c8-b555-b2ca7768669a"]` |

</details>
