"""The live trigger check: does each model-invoked rulebook skill load on its own, with no typed slash, and stay out
when the request belongs to another skill?

Cases live in `evals/triggers/<skill>/fire-*` and `quiet-*`, and `evals/triggers/shapes/*` (a rushed request, a
skill named in words, a second message that changes the task). Each case has one free `tool_used: Skill` grader:
`min: 1` for a fire case, `max: 0` for a quiet one. The run reports fire and quiet rates per skill. It gates
nothing; a description change shows its rates in the PR body.

  python3 scripts/trigger_eval.py            stage the cases and print the eval command
  python3 scripts/trigger_eval.py --go       run it (paid model calls) and write evals/triggers/results/<time>.json

Every run is a real model call on your own Claude login, so it runs by hand: never in `make lint`, `make test` or CI.
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

from skill_eval import ROOT, copy_plugin, settings

CASES = ROOT / "evals" / "triggers"
RESULTS = CASES / "results"
WORK = ROOT / "evals" / "skills" / ".work" / "triggers"
STAGED_EVAL_DIR = "trigger-evals"
RUNS = 3


def copy_cases(cases: Path, target: Path) -> None:
    """Each case folder as `<group>--<case>`, so names stay unique in one flat eval dir."""
    target.mkdir(parents=True, exist_ok=True)
    for prompt in sorted(cases.glob("*/*/prompt.md")):
        case = prompt.parent
        shutil.copytree(case, target / f"{case.parent.name}--{case.name}")


def stage(work: Path = WORK) -> Path:
    staged = copy_plugin("code", work)
    eval_dir = staged / STAGED_EVAL_DIR
    if eval_dir.exists():
        shutil.rmtree(eval_dir)
    copy_cases(CASES, eval_dir)
    return staged


def command(staged: Path, result: Path, conf: dict) -> list[str]:
    return ["claude", "plugin", "eval", str(staged), "--eval-dir", STAGED_EVAL_DIR, "--ablation", "none",
            "--runs", str(RUNS), "--judge-model", conf["judge_model"], "--model", conf["agent_model"],
            "--trust-plugin", "--no-publish", "--json", str(result)]


def report(result: dict) -> dict:
    """Fire and quiet rates per group (a skill, or `shapes`), with errored runs kept out of the rate."""
    if result.get("schemaVersion") != 1:
        raise SystemExit(f"unknown eval result schemaVersion {result.get('schemaVersion')!r}; update trigger_eval.py")
    skills: dict[str, dict[str, dict[str, int]]] = {}
    errors: dict[str, list[str]] = {}
    for case in result["cases"]:
        group, _, name = case["name"].partition("--")
        kind = "quiet" if name.startswith("quiet-") else "fire"
        tally = skills.setdefault(group, {}).setdefault(kind, {"passed": 0, "runs": 0})
        for run in case["arms"]["with"]:
            if run.get("error"):
                errors.setdefault(case["name"], []).append(run["error"])
                continue
            tally["runs"] += 1
            tally["passed"] += 1 if all(g["passed"] for g in run["graders"]) else 0
    return {"claude_version": result.get("claudeVersion"), "started_at": result.get("startedAt"),
            "cost_usd": result.get("costUsd"), "skills": skills, "errors": errors}


def table(summary: dict) -> str:
    rows = [f"{'skill':16} {'fire':>7} {'quiet':>7}"]
    for skill, kinds in sorted(summary["skills"].items()):
        cells = [f"{kinds[k]['passed']}/{kinds[k]['runs']}" if k in kinds else "-" for k in ("fire", "quiet")]
        rows.append(f"{skill:16} {cells[0]:>7} {cells[1]:>7}")
    return "\n".join(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--go", action="store_true", help="run the eval (real model calls)")
    args = parser.parse_args()
    staged = stage()
    result_path = WORK / "result.json"
    cmd = command(staged, result_path, settings())
    if not args.go:
        print(" ".join(cmd))
        return 0
    subprocess.run(cmd, check=True)
    summary = report(json.loads(result_path.read_text()))
    RESULTS.mkdir(parents=True, exist_ok=True)
    out = RESULTS / f"{summary['started_at'].replace(':', '').split('.')[0]}.json"
    out.write_text(json.dumps(summary, indent=2) + "\n")
    print(table(summary))
    print(f"wrote {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
