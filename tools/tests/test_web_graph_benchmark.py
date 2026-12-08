import sys
import unittest
from pathlib import Path
from unittest.mock import Mock

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from cdp_graph_real import forward_benchmark_request


class BenchmarkRoutingTests(unittest.TestCase):
    def test_redirect_is_never_sent_to_browser(self):
        route=Mock()
        route.fetch.return_value.status=307
        blocked={"redirect":0}
        forward_benchmark_request(route,blocked)
        route.fetch.assert_called_once_with(max_redirects=0,max_retries=0,timeout=15000)
        route.abort.assert_called_once_with()
        route.fulfill.assert_not_called()
        route.fetch.return_value.dispose.assert_called_once_with()
        self.assertEqual(blocked["redirect"],1)

    def test_response_is_fulfilled_and_disposed(self):
        route=Mock()
        response=route.fetch.return_value
        response.status=200
        blocked={"redirect":0}
        forward_benchmark_request(route,blocked)
        route.fulfill.assert_called_once_with(response=response)
        route.abort.assert_not_called()
        response.dispose.assert_called_once_with()
        self.assertEqual(blocked["redirect"],0)
