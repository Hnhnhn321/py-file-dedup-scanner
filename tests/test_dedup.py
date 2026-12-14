import tempfile
import unittest
from pathlib import Path
from src.dedup import find_duplicates


class TestFileDedup(unittest.TestCase):
    def test_detects_exact_duplicates_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.txt").write_text("hello world", encoding="utf-8")
            (root / "sub").mkdir()
            (root / "sub" / "b.txt").write_text("hello world", encoding="utf-8")
            (root / "c.txt").write_text("hello there", encoding="utf-8")

            groups = find_duplicates(root)
            self.assertEqual(len(groups), 1)
            self.assertEqual([p.name for p in groups[0]], ["a.txt", "b.txt"])


if __name__ == "__main__":
    unittest.main()
