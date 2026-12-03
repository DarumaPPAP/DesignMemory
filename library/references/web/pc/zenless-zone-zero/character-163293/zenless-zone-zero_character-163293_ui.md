# UI — ゼンレスゾーンゼロ — スターライト・ビリー：デザイン分析

[ページ概要](zenless-zone-zero_character-163293.md) / [分析Index](zenless-zone-zero_character-163293_analysis_index.md)

## 概要

静止画像のみ。時間変化・操作・内部実装は未観測。

| 分析対象 | 根拠 |
|---|---|
| [斜めに傾いた選択サムネイル列](#run-1-item-1) | [Run 1](zenless-zone-zero_character-163293_analysis_index.md#run-1) |
| [黒い名前と縁取りCV表示](#run-1-item-2) | [Run 1](zenless-zone-zero_character-163293_analysis_index.md#run-1) |

<a name="run-1"></a>
<a name="run-1-item-1"></a>

## 斜めに傾いた選択サムネイル列

[Run 1・根拠と観測範囲](zenless-zone-zero_character-163293_analysis_index.md#run-1)

要素番号 01 · Web UI

![斜めに傾いた選択サムネイル列](assets/analysis-r01-01-character-selection-e1.png)

[元画像](assets/desktop-full.png) の切り抜き / [Element Map 01](assets/analysis-r01-e1-map.png)

### Anatomy / 観測した表現

#### 形状

- 黒い縁の平行四辺形に近いサムネイルが横に反復し、画像は斜辺でトリミングされる。

#### 配色

- 人物の一部が明るく見えるサムネイルと暗い隣接サムネイルが並び、赤橙系の強調が見える。

### 解釈（仮説）

斜めの連続形状で同じ種類の選択肢と認識しやすくなる。

### 応用方法

共通の斜めマスクを使い、選択面に枠や明度を追加して状態を区別する。

### 適用上の注意

全ての選択状態を静止画から断定しない。画像だけで項目を区別できない場合はラベルも必要。

<a name="run-1-item-2"></a>

## 黒い名前と縁取りCV表示

[Run 1・根拠と観測範囲](zenless-zone-zero_character-163293_analysis_index.md#run-1)

要素番号 03 · Web UI

![黒い名前と縁取りCV表示](assets/analysis-r01-03-character-title-e2.png)

[元画像](assets/desktop.png) の切り抜き / [Element Map 03](assets/analysis-r01-e2-map.png)

### Anatomy / 観測した表現

#### 文字表現

- 太い黒字の名前、近くの小さい記号、細長い輪郭線で囲ったCV表示が上下に並ぶ。

#### 表面処理

- CV行は明るい面と黒い細い外枠で本文と分離する。

### 解釈（仮説）

人物識別と付随情報をサイズ・囲いで階層化する。

### 応用方法

名前を強い太字、補助ラベルを細い枠の別行とし、本文との間に余白を置く。

### 適用上の注意

小さいCVラベルの操作・音声再生は未確認。

---

<details>
<summary>Metadata / 登録情報</summary>

| 項目 | 値 |
|---|---|
| schema_version | `2` |
| kind | `"page-analysis"` |
| resource_id | `"607b2ee8-6488-4c1e-855f-6c05b385d749"` |
| genre | `"ui"` |
| title | `"UI — ゼンレスゾーンゼロ — スターライト・ビリー：デザイン分析"` |
| run_ids | `["501f0a79-6d17-4000-9815-26c66dc31ada"]` |

</details>
