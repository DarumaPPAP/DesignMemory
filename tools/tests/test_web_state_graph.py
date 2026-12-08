import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from web_state_graph import digest,safe_url


class GraphTests(unittest.TestCase):
    def test_allowlist(self):
        hosts={"example.com"}
        paths={"","/system"}
        for url in ("https://example.com/","https://example.com/system/"):
            self.assertTrue(safe_url(url,hosts,paths))
        for url in ("https://example.com.evil.org/","https://example.com/login",
                    "https://example.com/system?token=1","https://example.com:444/",
                    "https://example.com/#x","https://user@example.com/"):
            self.assertFalse(safe_url(url,hosts,paths))

    def test_identity(self):
        self.assertEqual(digest(["a",{"a":1,"b":2}]),digest(["a",{"b":2,"a":1}]))
        self.assertNotEqual(digest(["a",False]),digest(["a",True]))
