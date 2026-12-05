import sys
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT

sys.path.insert(0, str(ROOT / "scripts"))
import trigger_eval  # noqa: E402


def run(passed: bool, error: str | None = None) -> dict:
    return {"error": error, "graders": [{"name": "g", "passed": passed}]}


def result(cases: dict[str, list[dict]]) -> dict:
    return {"schemaVersion": 1, "claudeVersion": "2.1.330", "startedAt": "2026-12-05T10:00:00Z", "costUsd": 1.5,
            "cases": [{"name": name, "arms": {"with": runs}} for name, runs in cases.items()]}


class ReportTest(unittest.TestCase):
    def test_counts_fire_and_quiet_per_skill(self):
        report = trigger_eval.report(result({
            "code--fire-jpa": [run(True), run(True), run(False)],
            "code--quiet-spock": [run(True), run(True), run(True)],
        }))
        self.assertEqual(report["skills"]["code"], {"fire": {"passed": 2, "runs": 3}, "quiet": {"passed": 3, "runs": 3}})

    def test_counts_a_shape_case_as_fire_for_its_group(self):
        report = trigger_eval.report(result({"shapes--rushed-testing": [run(True)]}))
        self.assertEqual(report["skills"]["shapes"]["fire"], {"passed": 1, "runs": 1})

    def test_keeps_an_errored_run_out_of_the_rate(self):
        report = trigger_eval.report(result({"obs--fire-span": [run(True), run(False, "timed out after 300s")]}))
        self.assertEqual(report["skills"]["obs"]["fire"], {"passed": 1, "runs": 1})
        self.assertEqual(report["errors"], {"obs--fire-span": ["timed out after 300s"]})

    def test_refuses_an_unknown_result_schema(self):
        with self.assertRaises(SystemExit):
            trigger_eval.report({"schemaVersion": 2, "cases": []})


class StageTest(unittest.TestCase):
    def test_flattens_each_case_under_its_group(self):
        with tempfile.TemporaryDirectory() as tmp:
            cases = Path(tmp) / "triggers"
            for folder in ("code/fire-jpa", "shapes/rushed-testing"):
                (cases / folder / "graders").mkdir(parents=True)
                (cases / folder / "prompt.md").write_text("---\nmax_turns: 3\n---\n\nhi\n")
            target = Path(tmp) / "out"
            trigger_eval.copy_cases(cases, target)
            self.assertEqual(sorted(p.name for p in target.iterdir()), ["code--fire-jpa", "shapes--rushed-testing"])


if __name__ == "__main__":
    unittest.main()
