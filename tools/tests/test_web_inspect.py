import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from web_inspect import normalize_snapshot, STYLES, Inspector
from collections import Counter


class NormalizeTests(unittest.TestCase):
    def test_layout_no_truncation(self):
        raw = {"strings": ["BUTTON", "id", "test", "block"],
               "documents": [{"nodes": {"nodeType": [1, 1], "nodeName": [0, 0],
                            "backendNodeId": [10, 11], "attributes": [[1, 2], []]},
                            "layout": {"nodeIndex": [0, 1], "bounds": [[0, 0, 10, 10], [0, 0, 5, 5]],
                                       "styles": [[3] * len(STYLES), [3] * len(STYLES)]}}]}
        result = normalize_snapshot(raw)
        self.assertEqual(result["layout_count"], 2)
        self.assertEqual(result["omitted_rows"], 0)
        self.assertEqual(result["layout_rows"][0]["id"], "test")
        self.assertEqual(result["layout_rows"][0]["style"]["display"], "block")

    def test_above_old_row_limit(self):
        n = 1000
        raw = {"strings": ["DIV", "block"], "documents": [{"nodes": {
            "nodeType": [1]*n, "nodeName": [0]*n, "backendNodeId": list(range(n)),
            "attributes": [[] for _ in range(n)]}, "layout": {
            "nodeIndex": list(range(n)), "bounds": [[0,0,10,10]]*n,
            "styles": [[1]*len(STYLES)]*n}}]}
        result = normalize_snapshot(raw)
        self.assertEqual(len(result["layout_rows"]), n)
        self.assertEqual(result["omitted_rows"], 0)

    def test_above_old_event_limit(self):
        # No browser needed; simulate callback receipt in original order.
        obj = Inspector.__new__(Inspector)
        obj.start = 0
        obj.events = []
        obj.event_counts = Counter()
        obj.dropped_events = 0
        for n in range(1500):
            obj.event("Network.requestWillBeSent", {"sequence": n})
        obj.event("Animation.animationStarted", {"animation_name":"after_burst"})
        self.assertEqual(len(obj.events), 1501)
        self.assertEqual(obj.events[-1]["animation_name"], "after_burst")
        self.assertEqual(obj.dropped_events, 0)
        self.assertEqual(obj.event_counts["Network.requestWillBeSent"], 1500)

    def test_report_is_frozen_before_later_callbacks(self):
        obj = Inspector.__new__(Inspector)
        obj.start = 0
        obj.events = []
        obj.event_counts = Counter()
        obj.dropped_events = 0
        obj.capabilities = {"Page.enable": True}
        obj.errors = []
        obj.event("Page.frameNavigated", {"main_frame": True})
        report = obj.report()
        obj.event("Network.loadingFinished", {})
        obj.capabilities["Page.enable"] = False
        obj.errors.append({"method":"Page.enable","error":"Error"})
        self.assertEqual(report["event_count"], 1)
        self.assertEqual(len(report["events"]), 1)
        self.assertEqual(report["event_counts"], {"Page.frameNavigated":1})
        self.assertTrue(report["capabilities"]["Page.enable"])
        self.assertEqual(report["errors"], [])
        self.assertEqual(obj.report()["event_count"], 2)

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
