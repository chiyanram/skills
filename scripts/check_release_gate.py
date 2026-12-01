"""The release gate: each CORE skill ships only as the text its proof measured or the operator signed.

For each skill whose tier requires approval, the hash of its plugin folder (`skill_eval.skill_sha`) must match one of:
- the approved `baseline.json`'s `skill_sha`, the skill the baseline measured;
- a committed `results/*-compare.json` with verdict keep, a candidate that was not worse than that baseline;
- an `accepted` entry in `baseline.json` with `approved` set, a change the operator signed as needing no run, such as
  a wording fix.
Otherwise the release stops and names the skill and the three ways to clear it. No model is called.
"""
import json
import sys
from pathlib import Path

from skill_eval import approved, skill_sha

WAYS = ("record a new baseline (skill_eval.py baseline), commit a keep from skill_eval.py compare, "
        "or sign a wording-only change (skill_eval.py accept --why ...)")


def cleared_by(evals: Path, current: str) -> str | None:
    baseline_file = evals / "baseline.json"
    if not baseline_file.is_file():
        return None
    baseline = json.loads(baseline_file.read_text())
    if not baseline.get("approved"):
        return None
    if baseline.get("skill_sha") == current:
        return "its baseline"
    for entry in baseline.get("accepted", []):
        if entry.get("skill_sha") == current and approved({"approved": str(entry.get("approved") or "")}):
            return f"a signed change: {entry.get('why')}"
    for result in sorted((evals / "results").glob("*-compare.json")):
        found = json.loads(result.read_text())
        if found.get("verdict") == "keep" and found.get("skill_sha") == current:
            return f"a keep in {result.name}"
    return None


def problems(root: Path) -> tuple[list[str], list[str]]:
    settings = root / "evals" / "skills" / "settings.json"
    if not settings.is_file():
        return [], []
    conf = json.loads(settings.read_text())
    found, cleared = [], []
    for skill, tier_name in sorted(conf.get("skills", {}).items()):
        if not conf.get("tiers", {}).get(tier_name, {}).get("requires_approval"):
            continue
        folders = sorted(root.glob(f"plugins/*/skills/{skill}"))
        if not folders:
            found.append(f"{skill} ({tier_name}): no plugin ships this skill")
            continue
        current = skill_sha(folders[0])
        reason = cleared_by(root / "evals" / "skills" / skill, current)
        if reason:
            cleared.append(f"{skill} ({tier_name}) {current}: cleared by {reason}")
        else:
            found.append(f"{skill} ({tier_name}) {current}: changed since its proof; {WAYS}")
    return found, cleared


if __name__ == "__main__":
    found, cleared = problems(Path(sys.argv[1] if len(sys.argv) > 1 else "."))
    print("\n".join(cleared + found))
    sys.exit(1 if found else 0)
