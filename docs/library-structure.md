# ファイル構造・登録規約

## 物理構造

```text
library/
├── references/
│   ├── web/<source>/<page>/
│   ├── game/<source>/<screen-or-scene>/
│   ├── graphics/<source>/<work>/
│   └── video/<source>/<work-or-scene>/
├── creations/<project>/<creation>/
└── knowledge/<document>/
```

出典・プロジェクトと個別リソースには index.md を置く。個別リソースは以下の構造を基本とする。

```text
<resource>/
├── index.md
├── assets/       # 実ファイルが存在するとき
└── analysis.md   # 分析が存在するとき
```

カテゴリ（Layout、UI Design、Motionなど）は物理フォルダではなく metadata に記録する。同じ元データをカテゴリ別に複製しない。

## 登録単位・命名

- Webはサイトとページ、Gameはタイトルと画面・シーン・演出、Creationはプロジェクトと成果物を基本とする。ページ全体を優先し、部分参照は任意。
- フォルダは人間が理解できる名前とし、半角英数字・ハイフンを推奨する。元の正式名称は title に保持する。名前衝突時は識別可能な接尾辞を付ける。
- 空フォルダや空分析を量産しない。実ファイルがある場合のみ assets/ を作る。
- 外部資料と本人の制作物を分離する。独立したノウハウは knowledge/ に登録し、関連する ID を記録できる。

## メタデータ v1（初期の規約）

各登録用 index.md の YAML front matter を機械検索の入口とする。単なるカテゴリ・ナビゲーション index.md はリソースではない。対象は library/ 以下の kind を持つ登録用 index.md のみ（kind: source は親グループ、残りは検索結果となる個別資産）。templates/ は対象外。

| フィールド | ルール |
| --- | --- |
| schema_version | 整数 1 |
| kind | source / reference / creation / knowledge |
| id | 全登録エントリで一意な UUID v4。更新・移動でも固定 |
| title | 空でない表示名 |
| source_id | reference / creation に必須。親の source ID |
| domain | source に必須。web / game / graphics / video / creation |
| source_url | 判明している原典・対象URL。reference はURLまたは実ファイルと出典記述を持つ。その他は不明・非該当なら null |
| registered_at | 個別資産の登録日時（ISO 8601、タイムゾーン付き） |
| categories / tags | 任意の文字列配列。複数指定可、初期は空で可 |
| favorite | true / false / null（未評価）。false は否定的嗜好を意味しない |
| assets | 実ファイルの配列。未取得の場合は空で可 |
| related_ids | 任意の関連 Resource ID 配列 |
| version / author | creation / knowledge の任意情報 |

上記はテンプレートを使うための初期契約であり、自動検証は未実装。

assets の例（説明用。実登録では実ファイルから算出する）：

```yaml
assets:
  - path: assets/desktop.png
    sha256: "<64桁の小文字16進数>"
    captured_at: null
```

path は当該 index.md からの相対パス。外部の絶対パスや親フォルダへの移動参照は不可。sha256 は実ファイルのバイト列から算出する。captured_at は既知の場合 ISO 8601、未知なら null。GitのオブジェクトIDとは別に管理する。Resource ID はハッシュとは独立させる。

- SHA-256一致は同一バイト列の検出に用いる。類似画像・再圧縮画像の判定はしない。同一ファイルの検出だけで異なる出典を削除・統合しない。
- 元の素材を再取得できない場合に備えて保存可能な原本を保持する。更新時は古い版と紐付けた評価・分析を失わないようにする。
- 画像や動画の部分参照は、対応する相対パス・領域・時間区間などで記述できる。詳細な機械可読形式は後続で決める。

## 分析・嗜好・知識

本人の評価は index.md、AI分析は任意の analysis.md を基本とする。分析記録には対象、分析主体・モデル、日時、観点を残す。再分析は追記を基本とし、本人の判断を変更しない。他者の知識は原典と要約・応用案を区別する。

## 検索・インデックス

元データは Markdown と assets。カテゴリ・タグ・タイトル・出典・分析から横断検索する。indexes/ は再生成可能な派生情報専用とし、生成物を正本にしない。初期はファイル参照で利用する。

## 保存上の注意

第三者の権利・利用条件を確認し、保存できない素材は参照URLのみ保持する。認証情報・秘密情報を登録しない。大容量素材は登録前にGitHubの制限と取得可能性を確認する。LFS・外部Storageの正式方針は運用状況に応じて決める。

## 変更時の確認

必須項目、IDの一意性、相対リンク、実ファイルのハッシュ、テンプレート混入、ファイル容量を確認する。テンプレート内の null 等は未入力の指示であり、実登録時の必須値として許容する意味ではない。
