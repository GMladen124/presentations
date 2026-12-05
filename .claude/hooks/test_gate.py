"""Stop hook: do not let Claude say "done" while the tests fail.

Runs pytest. On failure prints the report to stderr and exits 2, which sends it
back to Claude to fix. `stop_hook_active` prevents an endless loop: after one
forced retry Claude is allowed to stop and explain.
"""

import json
import subprocess
import sys


def main():
    try:
        if json.load(sys.stdin).get("stop_hook_active"):
            return 0
    except json.JSONDecodeError:
        pass
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-x", "--no-header"],
        capture_output=True,
        text=True,
    )
    if result.returncode not in (0, 5):  # 5 = no tests collected
        print("Tests are failing. Fix them before finishing:\n", file=sys.stderr)
        print(result.stdout[-3000:], file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
