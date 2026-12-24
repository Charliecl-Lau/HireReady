"""Install, check or update the HireReady skill in a local agent's skills directory."""

import argparse
import re
import shutil
from datetime import datetime
from pathlib import Path

AGENTS = {"claude": ".claude", "codex": ".agents", "gemini": ".gemini", "grok": ".grok", "muse": ".agents"}
SKILL = Path(__file__).resolve().parent / "skills" / "benchmark-resume"


def version(folder):
    """Return the version in SKILL.md, or None for copies older than version 2."""
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    found = re.search(r'^\s+version:\s*"?([\w.-]+)"?\s*$', text.split("\n---", 1)[0], re.M)
    return found and found[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agent", choices=AGENTS)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--check", action="store_true", help="show the installed version and change nothing")
    action.add_argument("--update", action="store_true", help="replace an existing copy and keep a backup")
    args = parser.parse_args()
    home = Path.home() / AGENTS[args.agent]
    target = home / "skills" / SKILL.name
    installed = (target / "SKILL.md").is_file()
    current = (version(target) or "older than 2.0.0") if installed else "not installed"
    if args.check:
        print(f"Installed: {current}. This download: {version(SKILL)}. Location: {target}")
        parser.exit(0 if installed and version(target) == version(SKILL) else 1)
    if target.exists():
        if not args.update:
            parser.exit(1, f"HireReady is already installed ({current}) in {target}\nRun again with --update to replace it.\n")
        # Keep the backup outside skills/ so the agent does not load two copies.
        backup = home / f"{SKILL.name}-backup-{datetime.now():%Y%m%d-%H%M%S}"
        shutil.move(target, backup)
        print(f"Moved the previous copy to {backup}")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SKILL, target, ignore=shutil.ignore_patterns("__pycache__"))
    print(f"Installed HireReady {version(target)} in {target}")
    print(f"Next: show the user the Quick start section of {target / 'playbook.md'}, then let them choose a feature.")


if __name__ == "__main__":
    main()
