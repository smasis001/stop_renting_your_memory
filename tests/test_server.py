"""Smoke tests for the offline web app. Does not require network access."""
import json
import threading
from http.server import ThreadingHTTPServer
from urllib.request import urlopen
import unittest

from app.server import Handler


class AppServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=3)

    def fetch(self, path):
        with urlopen(f"http://127.0.0.1:{self.port}{path}", timeout=4) as response:
            return json.load(response)

    def test_places_and_graph(self):
        self.assertEqual(len(self.fetch("/api/places")["places"]), 10)
        self.assertGreaterEqual(len(self.fetch("/api/memory/graph")["nodes"]), 6)

    def test_itinerary_api_before_or_after_solution(self):
        result = self.fetch("/api/itinerary?ids=cathedral,gediminas")
        self.assertEqual(result["places"], ["cathedral", "gediminas"])
        self.assertIn("ready", result)
        self.assertEqual(result["unit"], "km")
        self.assertEqual(result["method"], "straight-line")
        if result["ready"]:
            self.assertGreater(result["total_km"], 0)
            self.assertEqual(len(result["segments"]), 1)
        else:
            self.assertIsNone(result["total_km"])


if __name__ == "__main__":
    unittest.main()
