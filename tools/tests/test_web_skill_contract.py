"""Static contract regression for flat Website skills (not an execution eval)."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / ".agents" / "skills"


class WebSkillContractTests(unittest.TestCase):
    def test_flat_unique_skill_names(self):
        expected = {
            "designmemory-register-web",
            "designmemory-web-capture",
            "designmemory-web-record",
            "designmemory-web-analyze",
            "designmemory-web-distill",
            "designmemory-web-workflow",
        }
        found = {}
        for path in SKILLS.rglob("SKILL.md"):
            frontmatter = path.read_text(encoding="utf-8").split("---", 2)
            self.assertEqual(frontmatter[0], "", path)
            self.assertEqual(len(frontmatter), 3, path)
            match = re.search(r"^name: ([a-z0-9-]{1,64})$", frontmatter[1], re.M)
            self.assertIsNotNone(match, path)
            name = match.group(1)
            self.assertEqual(name, path.parent.name)
            self.assertEqual(path.parent.parent, SKILLS)
            self.assertNotIn(name, found)
            self.assertRegex(frontmatter[1], r"(?m)^description: .+")
            found[name] = path
        self.assertTrue(expected.issubset(found))
        self.assertFalse({"designmemory-analyze", "designmemory-distill"} & found.keys())

    def test_workflow_handoff_contract(self):
        workflow = (SKILLS / "designmemory-web-workflow" / "SKILL.md").read_text(encoding="utf-8")
        docs = (ROOT / "docs/web-workflow.md").read_text(encoding="utf-8")
        for specialist in ("designmemory-register-web","designmemory-web-capture",
                           "designmemory-web-record","designmemory-web-analyze","designmemory-web-distill"):
            self.assertIn("../"+specialist+"/SKILL.md",workflow)
        for marker in ("WAITING_APPROVAL","READY_TO_ANALYZE","--material-scope","OBS WGC","本人承認",
                       "approval_basis=delegated_request","権利者・公式窓口への問い合わせを行わない"):
            self.assertIn(marker,workflow)
        self.assertIn("単独登録CLIの既存仕様は変えない",docs)

    def test_local_markdown_links_in_skills(self):
        for path in SKILLS.rglob("*.md"):
            for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                target = target.split("#", 1)[0]
                if not target or "://" in target or target.startswith("mailto:"):
                    continue
                if not target.endswith(".md"):
                    continue
                self.assertTrue((path.parent / target).is_file(), (str(path), target))

    def test_explicit_material_gate_and_recording_boundary(self):
        analyze = (SKILLS / "designmemory-web-analyze" / "SKILL.md").read_text(encoding="utf-8")
        gate = (SKILLS / "designmemory-web-analyze" / "references" / "material-gate.md").read_text(encoding="utf-8")
        record = (SKILLS / "designmemory-web-record" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("references/material-gate.md", analyze)
        self.assertIn("BLOCKED", gate)
        self.assertIn("READY_TO_ANALYZE", gate)
        self.assertIn("tools/material_gate.py", gate)
        self.assertIn("--material-scope", gate)
        self.assertIn("Local Codex限定", record)
        self.assertIn("OBS WGC", record)
        self.assertIn("正式分析・libraryへの書込", record)

    def test_discovery_workflow_preserves_material_gate(self):
        paths = {
            "spec": ROOT / "docs/design-discovery.md",
            "log": ROOT / "templates/design-discovery-log.md",
            "plan": ROOT / "templates/capture-plan-template.md",
            "gate": SKILLS / "designmemory-web-analyze/references/material-gate.md",
        }
        docs = {k: p.read_text(encoding="utf-8") for k, p in paths.items()}
        self.assertIn("独立", docs["spec"])
        self.assertIn("未実装", docs["spec"])
        self.assertIn("Discovery Log", docs["gate"])
        self.assertIn("BLOCKED", docs["plan"])
        self.assertIn("READY_TO_ANALYZE", docs["plan"])
        self.assertIn("未承認", docs["plan"])
        self.assertIn("正式知識への昇格", docs["log"])
        for name, path in paths.items():
            for target in re.findall(r"\]\(([^)]+)\)", docs[name]):
                target = target.split("#", 1)[0]
                if target.endswith(".md") and "://" not in target:
                    self.assertTrue((path.parent / target).is_file(), (str(path), target))



if __name__ == "__main__":
    unittest.main()
