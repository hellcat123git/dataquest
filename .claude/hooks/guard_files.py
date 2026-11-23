"""PreToolUse hook: block reading/editing secrets and editing raw data.

Exit code 2 blocks the tool call and shows stderr to Claude.
"""

import json
import sys
from pathlib import PurePath

event = json.load(sys.stdin)
tool = event.get("tool_name", "")
path = (event.get("tool_input") or {}).get("file_path", "") or ""
p = PurePath(path.replace("\\", "/"))
name = p.name

SECRET_NAMES = {".env", "secrets.toml", "kaggle.json", "credentials.json"}
is_secret = name in SECRET_NAMES or (name.startswith(".env.") and name != ".env.example")
if is_secret:
    print(
        f"Blocked: {name} holds secrets. Ask the user to edit it themselves; "
        "read config values through app/core/config.py instead.",
        file=sys.stderr,
    )
    sys.exit(2)

parts = p.parts
if tool in ("Edit", "Write") and "data" in parts and "raw" in parts:
    i = parts.index("data")
    if i + 1 < len(parts) and parts[i + 1] == "raw" and name != ".gitkeep":
        print(
            "Blocked: data/raw/ is immutable. Write a script in scripts/ that reads data/raw/ "
            "and writes its output to data/clean/.",
            file=sys.stderr,
        )
        sys.exit(2)

sys.exit(0)
