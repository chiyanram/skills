"""Each plugin carries one version, in its plugin.json; its marketplace entry carries none. Plugins version apart.

Claude Code reads the manifest's version first, so a second copy in the marketplace entry can only drift from it.
"""
import json
import sys
from pathlib import Path

MARKETPLACE = Path(".claude-plugin/marketplace.json")


def plugin_problems(root: Path, entry: dict) -> list[str]:
    where = f"{MARKETPLACE} plugins[{entry['name']}]"
    manifest = Path(entry["source"]) / ".claude-plugin" / "plugin.json"
    found = []
    if "version" in entry:
        found.append(f"{where}: has a version; keep it only in {manifest}")
    if not json.loads((root / manifest).read_text()).get("version", ""):
        found.append(f"{manifest}: no version")
    return found


def problems(root: Path) -> list[str]:
    entries = json.loads((root / MARKETPLACE).read_text()).get("plugins", [])
    return [p for entry in entries for p in plugin_problems(root, entry)]


if __name__ == "__main__":
    found = problems(Path(sys.argv[1] if len(sys.argv) > 1 else "."))
    if found:
        print("\n".join(found))
    sys.exit(1 if found else 0)
