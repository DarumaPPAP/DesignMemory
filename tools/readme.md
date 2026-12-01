# 共通処理・Web登録

Python 3.10以降。Repositoryルートから実行する。

```sh
python -m pip install -r tools/requirements.txt
python tools/designmemory.py validate
python -m unittest discover -s tools/tests -v
```

ブラウザ自動取得を行う場合のみ Chromium を導入する。

```sh
python -m playwright install chromium
python tools/capture_web.py "https://example.com/" --output .cache/web-capture/run-001
python tools/designmemory.py register-web --manifest .cache/web-capture/run-001/manifest.json
python tools/designmemory.py register-web --manifest .cache/web-capture/run-001/manifest.json --apply
python tools/designmemory.py validate
```

Skill: [designmemory-register-web](../.agents/skills/designmemory-register-web/SKILL.md)。

validate は library/ の構造、命名、末尾Metadata v2、ID、親子関係、assetパス・実バイト列Hashを検証する。登録はWebのみ。--applyなしは計画で、新規IDは仮の値（実登録時に確定）。URLのみ登録には --allow-url-only とManifestのerrorsが必要。

Playwrightは取得の補助であり、Workのブラウザで実ファイルを取得してManifestを作る方法でも登録可能。実際に表示された画面か、保存可否、本人の嗜好、関連性はAI/人間が確認する。SkillがPR作成・報告を担当し、CLIはGitHubに書き込まない。ブラウザのDNS検査はネットワーク隔離の代替ではない。ネットワーク実行は隔離環境で行う。
