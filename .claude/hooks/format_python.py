"""PostToolUse hook: auto-format and lint-fix any Python file Claude just edited.

Uses the project's ruff via uv. Never blocks: formatting failures are reported, not fatal.
"""

import json
import os
import subprocess
import sys

event = json.load(sys.stdin)
path = (event.get("tool_input") or {}).get("file_path", "") or ""
if not path.endswith(".py") or not os.path.exists(path):
    sys.exit(0)

root = os.environ.get("CLAUDE_PROJECT_DIR", ".")
for args in (["ruff", "check", "--fix", "--quiet", path], ["ruff", "format", "--quiet", path]):
    try:
        subprocess.run(["uv", "run", "--quiet", *args], cwd=root, timeout=25, capture_output=True)
    except Exception:
        pass

# Surface remaining lint errors to Claude without blocking.
res = subprocess.run(
    ["uv", "run", "--quiet", "ruff", "check", "--quiet", "--output-format", "concise", path],
    cwd=root,
    capture_output=True,
    text=True,
    timeout=25,
)
if res.returncode != 0 and res.stdout.strip():
    print(f"ruff found issues it could not auto-fix:\n{res.stdout.strip()[:1500]}", file=sys.stderr)
sys.exit(0)
