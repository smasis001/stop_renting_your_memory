from pathlib import Path
import unittest
from app.memory_graph import memory_graph

ROOT = Path(__file__).resolve().parents[1]


class MemoryTests(unittest.TestCase):
    def test_seed_memory_links_resolve(self):
        graph = memory_graph(ROOT / "memory")
        self.assertGreaterEqual(len(graph["nodes"]), 6)
        self.assertGreaterEqual(len(graph["edges"]), 6)
        self.assertFalse(graph["unresolved"], graph["unresolved"])

    def test_source_notes_are_not_auto_memory(self):
        graph = memory_graph(ROOT / "memory")
        self.assertTrue(all("source-notes" not in n["id"] for n in graph["nodes"]))


if __name__ == "__main__":
    unittest.main()
