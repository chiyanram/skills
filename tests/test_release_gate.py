"""The release gate: a CORE skill ships only as the text its baseline measured, a compare kept, or the operator signed."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

from tests.support import ROOT

sys.path.insert(0, str(ROOT / "scripts"))
import check_release_gate  # noqa: E402
from skill_eval import skill_sha  # noqa: E402


class ReleaseGateTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.skill = self.root / "plugins" / "p" / "skills" / "core"
        self.skill.mkdir(parents=True)
        (self.skill / "SKILL.md").write_text("the measured text\n")
        (self.root / "plugins" / "p" / "skills" / "light").mkdir()
        settings = {"tiers": {"CORE": {"requires_approval": True}, "NORMAL": {"requires_approval": False}},
                    "skills": {"core": "CORE", "light": "NORMAL"}}
        (self.root / "evals" / "skills" / "core" / "results").mkdir(parents=True)
        (self.root / "evals" / "skills" / "settings.json").write_text(json.dumps(settings))
        self.measured = skill_sha(self.skill)
        self.baseline({"approved": "operator", "skill_sha": self.measured})

    def tearDown(self):
        self.tmp.cleanup()

    def baseline(self, data: dict) -> None:
        (self.root / "evals" / "skills" / "core" / "baseline.json").write_text(json.dumps(data))

    def change_the_skill(self) -> str:
        (self.skill / "SKILL.md").write_text("the measured text, reworded\n")
        return skill_sha(self.skill)

    def found(self) -> list[str]:
        return check_release_gate.problems(self.root)[0]

    def test_passes_the_skill_its_approved_baseline_measured(self):
        self.assertEqual(self.found(), [])

    def test_stops_a_changed_skill_with_no_proof(self):
        self.change_the_skill()
        self.assertEqual(len(self.found()), 1)
        self.assertIn("core (CORE)", self.found()[0])

    def test_stops_when_the_baseline_is_not_approved(self):
        self.baseline({"approved": None, "skill_sha": self.measured})
        self.assertEqual(len(self.found()), 1)

    def test_passes_a_change_the_operator_signed(self):
        now = self.change_the_skill()
        self.baseline({"approved": "operator", "skill_sha": self.measured,
                       "accepted": [{"skill_sha": now, "why": "wording only", "approved": "operator"}]})
        self.assertEqual(self.found(), [])

    def test_stops_a_change_no_one_signed_yet(self):
        now = self.change_the_skill()
        self.baseline({"approved": "operator", "skill_sha": self.measured,
                       "accepted": [{"skill_sha": now, "why": "wording only", "approved": None}]})
        self.assertEqual(len(self.found()), 1)

    def test_passes_a_change_a_compare_kept(self):
        now = self.change_the_skill()
        keep = {"skill": "core", "verdict": "keep", "skill_sha": now}
        (self.root / "evals" / "skills" / "core" / "results" / "2026-12-01T000000-compare.json").write_text(json.dumps(keep))
        self.assertEqual(self.found(), [])

    def test_skips_a_skill_whose_tier_needs_no_approval(self):
        self.assertFalse(any("light" in p for p in self.found()))


if __name__ == "__main__":
    unittest.main()
