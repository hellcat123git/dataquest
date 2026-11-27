"""Status line: ⏱ deadline countdown · branch (* = uncommitted) · context used."""

import json
import sys

from _common import countdown, git

try:
    info = json.load(sys.stdin)
except Exception:
    info = {}
parts = []
if cd := countdown():
    parts.append(f"⏱ {cd}")
branch = git("branch", "--show-current") or "?"
parts.append(branch + ("*" if git("status", "--porcelain") else ""))
ctx = (info.get("context_window") or {}).get("used_percentage")
if ctx is not None:
    parts.append(f"ctx {float(ctx):.0f}%")
model = (info.get("model") or {}).get("display_name")
if model:
    parts.append(model)
print(" · ".join(parts))
