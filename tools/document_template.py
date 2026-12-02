"""Render trusted Markdown templates without evaluating expressions."""
import re
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parents[1] / "templates" / "render"
PLACEHOLDER = re.compile(r"\{\{([A-Z][A-Z0-9_]*)\}\}")


def render_template(name, **fields):
    if not re.fullmatch(r"[a-z]+(?:-[a-z]+)*", name):
        raise ValueError("invalid template name")
    template = (TEMPLATES / (name + ".md")).read_text(encoding="utf-8")
    required = set(PLACEHOLDER.findall(template))
    if required != set(fields) or not all(isinstance(v, str) for v in fields.values()):
        raise ValueError("template fields mismatch: " + name)
    # One pass: inserted source text is never evaluated as another template.
    return PLACEHOLDER.sub(lambda match: fields[match[1]], template).rstrip() + "\n"


def blocks(*parts):
    return "\n\n".join(part.strip() for part in parts if part.strip())
