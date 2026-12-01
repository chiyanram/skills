"""Write one plugin's version into its plugin.json.

semantic-release runs it in its prepare step, once per plugin (release.config.mjs). It edits the `"version"` value in
place, so the rest of the file keeps its formatting, then reads every manifest back to prove only that plugin moved.
"""
import argparse
import json
import re
import sys
from pathlib import Path

MARKETPLACE = Path(".claude-plugin/marketplace.json")
SEMVER = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")
VERSION_FIELD = re.compile(r'("version"\s*:\s*")[^"]*(")')


def manifests(root: Path) -> dict[str, Path]:
    entries = json.loads((root / MARKETPLACE).read_text()).get("plugins", [])
    return {e["name"]: root / e["source"] / ".claude-plugin" / "plugin.json" for e in entries}


def versions(root: Path) -> dict[str, str | None]:
    return {name: json.loads(path.read_text()).get("version") for name, path in manifests(root).items()}


def set_version(root: Path, version: str, plugin: str) -> list[str]:
    if not SEMVER.match(version):
        return [f"`{version}` is not a semantic version such as 1.2.3"]
    before = versions(root)
    if plugin not in before:
        return [f"{MARKETPLACE}: no plugin `{plugin}`; plugins are {', '.join(before)}"]
    manifest = manifests(root)[plugin]
    text, count = VERSION_FIELD.subn(rf"\g<1>{version}\g<2>", manifest.read_text(), count=1)
    if not count:
        return [f"{manifest}: no version field to set for `{plugin}`"]
    manifest.write_text(text)
    after = versions(root)
    if after != {**before, plugin: version}:
        return [f"versions are {after}, expected only `{plugin}` to move to {version}"]
    return []


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("version")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--plugin", required=True, help="the marketplace name of the plugin to release")
    args = parser.parse_args()
    found = set_version(Path(args.root), args.version, args.plugin)
    if found:
        print("\n".join(found))
    sys.exit(1 if found else 0)
