#!/usr/bin/env python3
"""Checks every skill in this checkout, and that README.md and AGENTS.md list each one.

Usage: python3 check.py

Prints each problem and exits with status 1 when there is one.
"""

import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent


def check() -> list[str]:
    validator = here / "skills" / "writing-skills" / "scripts" / "validate.py"
    readme = (here / "README.md").read_text(encoding="utf-8")
    agents = (here / "AGENTS.md").read_text(encoding="utf-8")
    problems: list[str] = []

    for skill in sorted((here / "skills").iterdir()):
        if not (skill / "SKILL.md").is_file():
            continue

        result = subprocess.run(
            [sys.executable, "-I", str(validator), str(skill)],
            capture_output=True,
            text=True,
        )

        if result.returncode != 0:
            problems.append(f"{skill.name}: {result.stdout.strip()}")

        if not (skill / "agents" / "openai.yaml").is_file():
            problems.append(f"{skill.name}: agents/openai.yaml is missing")

        if f"`{skill.name}`" not in readme:
            problems.append(f"{skill.name}: README.md doesn't list it")

        if f"`{skill.name}`" not in agents:
            problems.append(f"{skill.name}: AGENTS.md doesn't route to it")

    return problems


if __name__ == "__main__":
    problems = check()

    for problem in problems:
        print(f"error: {problem}")

    if problems:
        sys.exit(1)

    print("ok")
