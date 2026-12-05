"""PostToolUse hook: format and lint a Python file right after Claude edits it.

Reads the hook JSON from stdin. Fixes what ruff can fix by itself; if problems
remain, prints them to stderr and exits 2 so Claude sees them and fixes them.
"""

import json
import subprocess
import sys
from pathlib import Path


def run(*args):
    return subprocess.run(
        [sys.executable, "-m", "ruff", *args], capture_output=True, text=True
    )


def main():
    try:
        path = json.load(sys.stdin).get("tool_input", {}).get("file_path", "")
    except json.JSONDecodeError:
        return 0
    if not path.endswith(".py") or not Path(path).is_file():
        return 0

    run("check", "--fix", "--quiet", path)
    run("format", "--quiet", path)
    remaining = run("check", "--output-format", "concise", path)
    if remaining.returncode != 0:
        print(remaining.stdout or remaining.stderr, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
