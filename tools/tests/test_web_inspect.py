import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from web_inspect import normalize_snapshot, STYLES


class NormalizeTests(unittest.TestCase):
    def test_layout_and_truncation(self):
        raw = {"strings": ["BUTTON", "id", "test", "block"],
               "documents": [{"nodes": {"nodeType": [1, 1], "nodeName": [0, 0],
                            "backendNodeId": [10, 11], "attributes": [[1, 2], []]},
                            "layout": {"nodeIndex": [0, 1], "bounds": [[0, 0, 10, 10], [0, 0, 5, 5]],
                                       "styles": [[3] * len(STYLES), [3] * len(STYLES)]}}]}
        result = normalize_snapshot(raw, 1)
        self.assertEqual(result["layout_count"], 2)
        self.assertEqual(result["omitted_rows"], 1)
        self.assertEqual(result["layout_rows"][0]["id"], "test")
        self.assertEqual(result["layout_rows"][0]["style"]["display"], "block")

    def test_hidden_zero_size_not_counted(self):
        raw = {"strings": ["DIV"], "documents": [{"nodes": {"nodeType": [1], "nodeName": [0],
                "backendNodeId": [9], "attributes": [[]]}, "layout": {"nodeIndex": [0],
                "bounds": [[0, 0, 0, 0]], "styles": [[]]}}]}
        self.assertEqual(normalize_snapshot(raw)["layout_count"], 0)


@unittest.skipUnless(os.environ.get("DESIGNMEMORY_CDP_TESTS") == "1", "browser fixture is opt-in")
class BrowserTests(unittest.TestCase):
    def test_pc_and_mobile(self):
        from cdp_inspector_fixture import run_fixture
        for device in ("pc", "mobile"):
            with self.subTest(device=device):
                report = run_fixture(device, os.environ.get("CHROMIUM_EXECUTABLE"))
                self.assertEqual(report["status"], "PASS", report["checks"])
