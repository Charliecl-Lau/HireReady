"""Install the shared HireReady skill into a local agent's skills directory."""

import argparse
import shutil
from pathlib import Path

AGENTS = {"claude": ".claude", "gemini": ".gemini", "grok": ".grok"}
SKILL = Path(__file__).resolve().parent / "skills" / "benchmark-resume"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agent", choices=AGENTS)
    args = parser.parse_args()
    target = Path.home() / AGENTS[args.agent] / "skills" / SKILL.name
    if target.exists():
        parser.exit(1, f"Skill directory already exists: {target}\n")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SKILL, target)
    print(f"Installed HireReady in {target}")


if __name__ == "__main__":
    main()
