"""Check that every linked GitHub repository still exists."""

import re
import subprocess
import sys
from pathlib import Path

PATTERN = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+)")


def exists(repository: str) -> bool:
    command = ["git", "ls-remote", f"https://github.com/{repository}.git", "HEAD"]
    for _ in range(3):
        try:
            if subprocess.run(command, capture_output=True, timeout=30).returncode == 0:
                return True
        except subprocess.TimeoutExpired:
            pass
    return False


def main() -> int:
    text = Path("README.md").read_text(encoding="utf-8")
    repositories = sorted(set(PATTERN.findall(text)))
    broken = [name for name in repositories if not exists(name)]
    for name in broken:
        print(f"broken: {name}")
    print(f"checked {len(repositories)} repositories, {len(broken)} broken")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
