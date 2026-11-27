"""Stop hook: before Claude finishes a turn, lint + run tests if code changed.

Turns "make test must pass" from advice into enforcement. Exit 2 sends the failure back to
Claude so it fixes it. Skips when nothing relevant changed or the same tree already passed.
Gives up after 3 consecutive blocks per session so it can never trap a session.
"""

import hashlib
import json
import subprocess
import sys

from _common import ROOT, git

event = json.load(sys.stdin)
session = event.get("session_id", "default")
state_dir = ROOT / ".claude" / ".state"
state_dir.mkdir(exist_ok=True)
strikes_file = state_dir / f"stop-strikes-{session}"

changed = [line[3:] for line in git("status", "--porcelain").splitlines() if line]
relevant = [
    p
    for p in changed
    if p.endswith(".py") or p.startswith(("app/", "tests/", "evals/", "data/sample/"))
]
if not relevant:
    sys.exit(0)

tree = hashlib.sha256((git("status", "--porcelain") + git("diff", "HEAD")).encode()).hexdigest()
green = state_dir / "last-green"
if green.exists() and green.read_text() == tree:
    sys.exit(0)

strikes = int(strikes_file.read_text()) if strikes_file.exists() else 0
if strikes >= 3:
    strikes_file.unlink(missing_ok=True)
    print(
        "Stop gate: still failing after 3 attempts; letting you stop. Tell the user tests are red.",
        file=sys.stderr,
    )
    sys.exit(0)

failures = []
for name, cmd in (
    (
        "ruff",
        ["uv", "run", "--quiet", "ruff", "check", "--quiet", "--output-format", "concise", "."],
    ),
    (
        "pytest",
        ["uv", "run", "--quiet", "pytest", "-x", "-q", "--no-header", "-p", "no:cacheprovider"],
    ),
):
    res = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=170)
    if res.returncode != 0:
        failures.append(f"## {name} failed\n{(res.stdout + res.stderr).strip()[-2500:]}")
        break

if failures:
    strikes_file.write_text(str(strikes + 1))
    print("Checks failed. Fix these before finishing:\n\n" + "\n\n".join(failures), file=sys.stderr)
    sys.exit(2)

strikes_file.unlink(missing_ok=True)
green.write_text(tree)
sys.exit(0)
