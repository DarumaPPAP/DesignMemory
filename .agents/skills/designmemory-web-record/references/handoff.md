# 録画結果の受け渡し

[収集・Material Gate](../../../../docs/material-collection.md) の承認済み計画・recording-handoff.jsonに対応づける。安全に展開後、元動画・実操作Trace・実確認結果を各results/<task-id>.jsonとして照合する。ZIP自動取込は未実装。下記はZIPの最小構成であり、正式Library構造の変更ではない。

```text
recording-result/
  readme.md
  recording-results.json
  sha256.txt
  videos/
    <task-id>.mp4
  logs/
  validation/
```

- recording-results.jsonには計画への参照（実ファイルHashまたは確定参照）、録画ごとのtask識別、実URL/終了URL・device・viewport・操作/時刻基準・取得日時・OBS/Chrome/Encoder情報・元動画の相対pathとSHA-256・品質確認結果と根拠・失敗理由を記録する。既存v4 Manifestを偽造しない。
- 操作ログ、ffprobe/品質結果、連続再生レビュー（確認者・観測範囲）、必要な元コンテナを保持。失敗素材は明示区別。秘密、Cookie、認証情報、無関係な画面は除外。
- ZIPを新しい場所へ展開し、相対pathの逸脱、ファイルの存在・Hash・形式、元MP4のデコード、計画との対応を確認。ZIP名、サイズ、SHA-256、録画数、失敗・未確認の一覧を返す。第三者入力のZIPはサイズ・展開先を検査し、安全な隔離環境で扱う。
- GitHubへ成果物を無断Pushしない。Chat/Workへの受け渡し後に別工程で資料Gateと既存登録・分析Validatorを使用する。録画時の計画変更・不足を報告し、Agentの判断だけで必須資料を削除しない。