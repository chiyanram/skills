"""The gh commands that crq's notes give an agent. `gh search` accepts only open or closed for --state, and returns
both when the flag is left out, so `--state all` makes the command exit with an error."""
import re
import unittest
from pathlib import Path

CRQ = Path(__file__).resolve().parent.parent / "plugins" / "rulebook" / "skills" / "crq"
BAD = re.compile(r"gh search [^;\n]*--state[ =]all")


def bad_lines(text: str) -> list[str]:
    return [line for line in text.splitlines() if BAD.search(line)]


class CrqCommandsTest(unittest.TestCase):
    def test_finds_the_invalid_flag(self):
        planted = '- Search: gh search issues "<words>" --repo <owner>/<repo> --state all; gh search prs "x"\n'
        self.assertEqual(len(bad_lines(planted)), 1)

    def test_keeps_a_valid_state(self):
        self.assertEqual(bad_lines('gh search prs "x" --state=open\ngh pr list --state all\n'), [])

    def test_no_crq_note_passes_state_all_to_gh_search(self):
        found = {str(p.relative_to(CRQ)): bad_lines(p.read_text()) for p in sorted(CRQ.rglob("*.md"))}
        self.assertEqual({k: v for k, v in found.items() if v}, {})


if __name__ == "__main__":
    unittest.main()
