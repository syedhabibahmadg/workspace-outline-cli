import tempfile
import unittest
from pathlib import Path

from workspace_outline import outline


class OutlineTests(unittest.TestCase):
    def test_order_and_depth(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "src").mkdir()
            (root / "src" / "app.py").touch()
            (root / "README.md").touch()
            self.assertEqual(outline(root, 1, 10), ["README.md", "src/"])
            self.assertEqual(outline(root, 2, 10), ["README.md", "src/", "  app.py"])

    def test_limit_and_exclusions(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in (".env.local", ".git", "a.py", "b.py"):
                (root / name).touch()
            self.assertEqual(outline(root, 2, 1), ["a.py", "... (entry limit reached)"])
            self.assertEqual(outline(root, 2, 2), ["a.py", "b.py"])
