"""Shared helpers for hooks and the status line (stdlib only: hooks run via `uv run --no-project`)."""

import re
import subprocess
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def git(*args: str) -> str:
    try:
        return subprocess.run(
            ["git", *args], cwd=ROOT, capture_output=True, text=True, timeout=5
        ).stdout.strip()
    except Exception:
        return ""


def deadline() -> datetime | None:
    """Parse `DEADLINE=2026-12-06T09:00+05:30` from HACKATHON.md (set during /kickoff)."""
    try:
        m = re.search(r"DEADLINE=(\S+)", (ROOT / "HACKATHON.md").read_text())
        if not m:
            return None
        dt = datetime.fromisoformat(m.group(1).strip("`"))
        return dt if dt.tzinfo else dt.astimezone()
    except Exception:
        return None


def countdown() -> str | None:
    dl = deadline()
    if dl is None:
        return None
    secs = int((dl - datetime.now(UTC)).total_seconds())
    if secs <= 0:
        return "DEADLINE PASSED"
    h, m = divmod(secs // 60, 60)
    phase = "🧊 FEATURE FREEZE" if h < 6 else ("⛳ checkpoint soon" if h % 6 == 0 else "")
    return f"T-{h}h{m:02d}m {phase}".strip()
