"""Run the test an eval reply wrote, outside the agent, and see it go red on the bug and green on the fix.

A testing case that claims a red test carries `setup.sh`, which writes a small Maven project with the bug, and
`verify.json`, which names the fix as text edits. After a run, this module builds the project again in a fresh
directory, replays the agent's writes and edits to files under `src/test/` from the run's trace, and runs the tests
twice: on the source as given, then with the fix applied. The agent's own source edits are not taken, so the test is
judged on the real bug and the real fix.

Two grader rows come out of each run:
  red-before-the-fix   the tests compile and at least one fails on the source with the bug
  green-after-the-fix  the tests compile and all pass once the fix is applied
A red that comes from a compile error is not red, because a test that does not compile says nothing about the bug.

The tests run with `mvn -o`, so nothing is fetched; the project's dependencies must be in the local Maven cache.
"""
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

RED = "red-before-the-fix"
GREEN = "green-after-the-fix"
WORKSPACE_MARK = "/home/cwd/"
TEST_ROOT = "src/test/"
MVN_TIMEOUT_SECONDS = 300


def applies(case_dir: Path) -> bool:
    return (case_dir / "setup.sh").is_file() and (case_dir / "verify.json").is_file()


def test_edits(trace: Path) -> list[dict]:
    """The agent's Write and Edit calls on files under src/test/, in order, with paths relative to the workspace."""
    edits = []
    for line in trace.read_text(errors="replace").splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict):
            continue
        message = event.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if event.get("type") != "assistant" or not isinstance(content, list):
            continue
        for block in content:
            if not isinstance(block, dict) or block.get("type") != "tool_use" or block.get("name") not in ("Write", "Edit"):
                continue
            path = str(block.get("input", {}).get("file_path", ""))
            _, mark, rel = path.partition(WORKSPACE_MARK)
            if mark and rel.startswith(TEST_ROOT):
                edits.append({"tool": block["name"], "path": rel, **block["input"]})
    return edits


def replay(edits: list[dict], project: Path) -> str | None:
    """Apply the edits to the project; the reason it failed, or None."""
    for edit in edits:
        target = project / edit["path"]
        if edit["tool"] == "Write":
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(edit.get("content", ""))
            continue
        if not target.is_file():
            return f"edit of {edit['path']}, which does not exist"
        text, old = target.read_text(), edit.get("old_string", "")
        if old not in text:
            return f"edit of {edit['path']}: its old text is not in the file"
        new = edit.get("new_string", "")
        target.write_text(text.replace(old, new) if edit.get("replace_all") else text.replace(old, new, 1))
    return None


def apply_fix(fix: list[dict], project: Path) -> None:
    for change in fix:
        target = project / change["file"]
        text = target.read_text()
        if text.count(change["from"]) != 1:
            raise SystemExit(f"verify.json: {change['from']!r} is not in {change['file']} exactly once")
        target.write_text(text.replace(change["from"], change["to"]))


def outcome(project: Path) -> str:
    """green, red, or compile: what `mvn -o test` did."""
    try:
        done = subprocess.run(["mvn", "-o", "-q", "-B", "test"], cwd=project, capture_output=True, text=True,
                              timeout=MVN_TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired:
        return "timeout"
    if done.returncode == 0:
        return "green"
    log = done.stdout + done.stderr
    if "COMPILATION ERROR" in log or "Compilation failure" in log:
        return "compile"
    return "red" if "There are test failures" in log or "Tests run:" in log else "build"


def check(case_dir: Path, trace: Path) -> tuple[dict[str, bool], str]:
    """Each row's verdict for one run, and a one-line explanation."""
    edits = test_edits(trace)
    if not edits:
        return {RED: False, GREEN: False}, "no test file written under src/test/"
    fix = json.loads((case_dir / "verify.json").read_text())["fix"]
    with tempfile.TemporaryDirectory(prefix="red-check-") as tmp:
        project = Path(tmp) / "project"
        project.mkdir()
        subprocess.run(["bash", str(case_dir.resolve() / "setup.sh")], cwd=project, check=True,
                       capture_output=True)
        problem = replay(edits, project)
        if problem:
            return {RED: False, GREEN: False}, problem
        fixed = Path(tmp) / "fixed"
        shutil.copytree(project, fixed)
        apply_fix(fix, fixed)
        before, after = outcome(project), outcome(fixed)
    return {RED: before == "red", GREEN: after == "green"}, f"with the bug: {before}; with the fix: {after}"
