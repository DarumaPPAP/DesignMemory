import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from document_template import render_template, blocks


class DocumentTemplateTest(unittest.TestCase):
    def test_exact_fields_and_one_pass(self):
        result = render_template("analysis-run", NUMBER="1", ITEMS="literal {{NUMBER}}")
        self.assertEqual(result, "## Run 1\n\nliteral {{NUMBER}}\n")
        with self.assertRaisesRegex(ValueError, "fields mismatch"):
            render_template("analysis-run", NUMBER="1")
        with self.assertRaisesRegex(ValueError, "fields mismatch"):
            render_template("analysis-run", NUMBER="1", ITEMS="x", EXTRA="y")
        with self.assertRaisesRegex(ValueError, "invalid template"):
            render_template("../analysis-run", NUMBER="1", ITEMS="x")

    def test_optional_empty_blocks(self):
        self.assertEqual(blocks(" a\n", "", "  ", "b"), "a\n\nb")


if __name__ == "__main__":
    unittest.main()
