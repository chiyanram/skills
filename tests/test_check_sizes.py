import tempfile
import unittest
from pathlib import Path

from tests.support import run_check


class CheckSizesTest(unittest.TestCase):
    def repo(self, tmp: str, notes_bytes: int) -> Path:
        skill = Path(tmp) / "plugins" / "demo" / "skills" / "demo"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("---\nname: demo\ndescription: Does one thing.\n---\n\n# Demo\n" + "x" * 20000)
        (skill / "notes.md").write_text("y" * notes_bytes)
        return Path(tmp)

    def test_passes_a_notes_file_within_the_budget(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_check("sizes", self.repo(tmp, 12 * 1024))
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_fails_a_notes_file_over_the_budget(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_check("sizes", self.repo(tmp, 12 * 1024 + 1))
        self.assertEqual(result.returncode, 1)
        self.assertIn("notes.md: 12289 bytes, over 12288", result.stdout)


if __name__ == "__main__":
    unittest.main()
