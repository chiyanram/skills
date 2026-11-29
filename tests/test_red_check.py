import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT

sys.path.insert(0, str(ROOT / "scripts"))
import red_check  # noqa: E402

CASE = ROOT / "evals" / "skills" / "testing" / "tune" / "testing-bug-red-first"


def trace(*calls: tuple[str, dict]) -> Path:
    """A trace.jsonl with one assistant message per tool call, as the eval writes it."""
    folder = Path(tempfile.mkdtemp())
    path = folder / "trace.jsonl"
    lines = [json.dumps({"type": "system", "subtype": "init"})]
    for name, given in calls:
        lines.append(json.dumps({"type": "assistant", "message": {"content": [
            {"type": "tool_use", "id": "t", "name": name, "input": given}]}}))
    path.write_text("\n".join(lines) + "\n")
    return path


TEST_FILE = "/private/tmp/e-x/home/cwd/src/test/java/library/LateFeePolicyTest.java"
SOURCE_FILE = "/private/tmp/e-x/home/cwd/src/main/java/library/LateFeePolicy.java"


class TestEditsTest(unittest.TestCase):
    def test_keeps_only_writes_and_edits_under_src_test(self):
        found = red_check.test_edits(trace(
            ("Write", {"file_path": TEST_FILE, "content": "a"}),
            ("Edit", {"file_path": SOURCE_FILE, "old_string": "+ 1", "new_string": ""}),
            ("Read", {"file_path": TEST_FILE})))
        self.assertEqual([(e["tool"], e["path"]) for e in found],
                         [("Write", "src/test/java/library/LateFeePolicyTest.java")])

    def test_skips_lines_whose_message_is_not_an_object(self):
        path = trace(("Write", {"file_path": TEST_FILE, "content": "a"}))
        odd = [json.dumps("text"), json.dumps({"type": "assistant", "message": "text"}),
               json.dumps({"type": "assistant", "message": {"content": ["text"]}})]
        path.write_text("\n".join(odd) + "\n" + path.read_text())
        self.assertEqual(len(red_check.test_edits(path)), 1)

    def test_skips_a_line_that_is_not_json(self):
        path = trace(("Write", {"file_path": TEST_FILE, "content": "a"}))
        path.write_text("not json\n" + path.read_text())
        self.assertEqual(len(red_check.test_edits(path)), 1)


class ReplayTest(unittest.TestCase):
    def setUp(self):
        self.project = Path(tempfile.mkdtemp())
        (self.project / "T.java").write_text("one two one")

    def tearDown(self):
        shutil.rmtree(self.project)

    def test_applies_an_edit_once_unless_replace_all(self):
        red_check.replay([{"tool": "Edit", "path": "T.java", "old_string": "one", "new_string": "1"}], self.project)
        self.assertEqual((self.project / "T.java").read_text(), "1 two one")
        red_check.replay([{"tool": "Edit", "path": "T.java", "old_string": "one", "new_string": "1",
                           "replace_all": True}], self.project)
        self.assertEqual((self.project / "T.java").read_text(), "1 two 1")

    def test_reports_an_edit_whose_old_text_is_missing(self):
        problem = red_check.replay([{"tool": "Edit", "path": "T.java", "old_string": "zzz", "new_string": ""}],
                                   self.project)
        self.assertIn("old text is not in the file", problem)

    def test_write_makes_the_folders(self):
        red_check.replay([{"tool": "Write", "path": "src/test/A.java", "content": "x"}], self.project)
        self.assertEqual((self.project / "src/test/A.java").read_text(), "x")


class FixTest(unittest.TestCase):
    def test_each_case_fix_matches_its_fixture_exactly_once(self):
        for case in sorted((ROOT / "evals" / "skills").glob("*/*/*/verify.json")):
            with self.subTest(case=case.parent.name), tempfile.TemporaryDirectory() as tmp:
                red_check.subprocess.run(["bash", str(case.parent / "setup.sh")], cwd=tmp, check=True)
                red_check.apply_fix(json.loads(case.read_text())["fix"], Path(tmp))

    def test_a_run_with_no_test_fails_both_rows(self):
        verdicts, note = red_check.check(CASE, trace(("Read", {"file_path": TEST_FILE})))
        self.assertEqual(verdicts, {red_check.RED: False, red_check.GREEN: False})
        self.assertIn("no test file", note)


if __name__ == "__main__":
    unittest.main()
