"""Canonical v2 Markdown, with closed metadata at the end."""
import html
import json
import re

MARKER = "<details>\n<summary>Metadata / 登録情報</summary>\n\n"
HEADER = "| 項目 | 値 |\n|---|---|\n"
ASSET_HEADER = "| path | role | sha256 | captured_at | viewport |\n|---|---|---|---|---|\n"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def cell(value):
    text = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    for char in ("|", "<", ">", "&", chr(96)):
        text = text.replace(char, "\\u%04x" % ord(char))
    return chr(96) + text + chr(96)


def value(text):
    text = text.strip()
    if not text.startswith(chr(96)) or not text.endswith(chr(96)):
        raise ValueError("metadata cells must be inline JSON")
    return json.loads(text[1:-1])


def table_rows(text, header, width):
    if not text.startswith(header):
        raise ValueError("invalid metadata table header")
    for line in text[len(header):].splitlines():
        if not line.startswith("|") or not line.endswith("|"):
            raise ValueError("invalid metadata row")
        fields = line[1:-1].split("|")
        if len(fields) != width:
            raise ValueError("invalid metadata column count")
        yield [field.strip() for field in fields]


def read_md(path):
    raw = path.read_text(encoding="utf-8")
    if raw.startswith("---\n") or raw.count(MARKER) != 1 or not raw.endswith("</details>\n"):
        raise ValueError(f"invalid v2 metadata placement: {path}")
    body, section = raw.split(MARKER)
    if not body.endswith("\n---\n\n"):
        raise ValueError(f"missing metadata separator: {path}")
    section = section[:-len("\n</details>\n")].rstrip("\n")
    parts = section.split("\n\n### Assets\n\n")
    if len(parts) > 2:
        raise ValueError("duplicate Assets section")
    d = {}
    for key, val in table_rows(parts[0], HEADER, 2):
        if not re.fullmatch(r"[a-z][a-z0-9_]*", key) or key in d or key == "assets":
            raise ValueError(f"invalid or duplicate metadata key: {key}")
        d[key] = value(val)
    if d.get("kind") != "source":
        d["assets"] = []
        if len(parts) == 2:
            for fields in table_rows(parts[1], ASSET_HEADER, 5):
                d["assets"].append(dict(zip(("path", "role", "sha256", "captured_at", "viewport"),
                                            map(value, fields))))
    elif len(parts) == 2:
        raise ValueError("source cannot own assets")
    return d, body[:-len("\n---\n\n")].rstrip() + "\n"


def md_bytes(data, body):
    lines = [body.rstrip(), "", "---", "", MARKER.rstrip(), "", HEADER.rstrip()]
    for key, val in data.items():
        if key != "assets":
            lines.append(f"| {key} | {cell(val)} |")
    if data.get("assets"):
        lines += ["", "### Assets", "", ASSET_HEADER.rstrip()]
        for asset in data["assets"]:
            if set(asset) - {"path", "role", "sha256", "captured_at", "viewport"}:
                raise ValueError("unknown asset fields")
            lines.append("| " + " | ".join(cell(asset.get(k)) for k in
                         ("path", "role", "sha256", "captured_at", "viewport")) + " |")
    return ("\n".join(lines) + "\n\n</details>\n").encode("utf-8")


def visible(text):
    text = html.escape(" ".join(str(text).split()), quote=False).replace("|", "&#124;")
    return re.sub(r"([\\\[\]*_#])", r"\\\1", text)


def nav_name(folder):
    return folder.name + "_index.md"


def resource_stem(folder, kind="reference"):
    return folder.name if kind == "knowledge" else folder.parent.name + "_" + folder.name


def resource_name(folder, kind="reference"):
    return resource_stem(folder, kind) + ".md"


def analysis_name(folder, kind="reference"):
    return resource_stem(folder, kind) + "_analysis.md"


def capture_status(assets):
    roles = {a.get("role") for a in assets}
    return "CAPTURED" if {"desktop", "mobile"} <= roles else ("PARTIAL" if roles else "URL_ONLY")


def custom_sections(body, generated):
    parts = re.split(r"(?m)(?=^## )", body)
    return [p.rstrip() for p in parts[1:] if p.splitlines()[0][3:].strip() not in generated
            and any(line.strip() for line in p.splitlines()[1:])]


def render_page(d, folder, previous=""):
    lines = ["# " + visible(d["title"]), "",
             f"[サイト一覧](../{nav_name(folder.parent)}) / [公式ページ](<{d['source_url']}>)", ""]
    if d["assets"]:
        lines += ["## プレビュー", ""]
        labels = {"desktop": "Desktop", "mobile": "Mobile", "desktop-full": "Full Page"}
        reviews = d.get("capture_reviews", {})
        # Reviewed normal captures are shown before historical/unreviewed captures.
        for a in sorted(d["assets"], key=lambda a: a["path"] not in reviews):
            label = labels.get(a.get("role"), a.get("role") or "Asset")
            lines += ["### " + visible(label), ""]
            if a["path"] in reviews:
                lines += ["通常画面の目視確認済み。", ""]
            else:
                lines += ["旧取得画像（通常画面の確認記録なし）。", ""]
            lines += [f"![{visible(label)}]({a['path']})", ""]
    lines += ["## 取得情報", "", "| 項目 | 内容 |", "|---|---|",
              f"| ページ | {visible(d['page_label'])} |",
              "| 種別 | Webリファレンス |",
              f"| 取得状態 | {capture_status(d['assets'])} |"]
    if d.get("categories"):
        lines.append("| カテゴリ | " + visible(", ".join(d["categories"])) + " |")
    if d.get("tags"):
        lines.append("| タグ | " + visible(", ".join(d["tags"])) + " |")
    if d.get("capture_notes"):
        lines += ["", "### 取得時の注意点", ""]
        lines += ["- " + visible(s) for s in d["capture_notes"]]
    for section in custom_sections(previous, {"プレビュー", "取得情報", "分析"}):
        lines += ["", section]
    if (folder / analysis_name(folder)).is_file():
        lines += ["", "## 分析", "", f"[詳細分析]({analysis_name(folder)})"]
    return "\n".join(lines).rstrip() + "\n"


def render_source(sd, folder, pages, previous=""):
    lines = ["# " + visible(sd["title"]), "",
             f"[Web一覧](../web_index.md) / [公式サイト](<{sd['source_url']}>)", "",
             "## 登録ページ一覧", "", "| ページ | Desktop | Mobile | 取得状態 |",
             "|---|:---:|:---:|---|"]
    for path, d in sorted(pages, key=lambda pair: (pair[0].name != "home", pair[0].name)):
        roles = {a.get("role") for a in d["assets"]}
        lines.append(f"| [{visible(d['page_label'])}]({path.name}/{resource_name(path)}) | "
                     f"{'あり' if 'desktop' in roles else '—'} | "
                     f"{'あり' if 'mobile' in roles else '—'} | {capture_status(d['assets'])} |")
    for section in custom_sections(previous, {"登録ページ一覧"}):
        lines += ["", section]
    return "\n".join(lines).rstrip() + "\n"


def render_web(sources):
    lines = ["# Webリファレンス", "", "| サイト | 登録ページ |", "|---|---:|"]
    for folder, sd, count in sorted(sources, key=lambda item: item[0].name):
        lines.append(f"| [{visible(sd['title'])}]({folder.name}/{nav_name(folder)}) | {count} |")
    return "\n".join(lines) + "\n"
