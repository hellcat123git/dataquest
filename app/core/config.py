"""Single source of truth for project identity, paths and feature flags.

Edit PROJECT / TAGLINE here (or in .env) during kickoff. Everything else reads from this module.
"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")


def _secret(name: str, default: str | None = None) -> str | None:
    """Read from env first, then Streamlit secrets (for Streamlit Community Cloud deploys)."""
    value = os.getenv(name)
    if value:
        return value
    try:
        import streamlit as st

        return st.secrets.get(name, default)  # type: ignore[no-any-return]
    except Exception:
        return default


# ── Identity ──────────────────────────────────────────────────────────────
PROJECT_NAME = os.getenv("PROJECT_NAME", "HackathonOS Demo")
TAGLINE = os.getenv("TAGLINE", "From raw data to insight in minutes")
TEAM_NAME = os.getenv("TEAM_NAME", "Team Alpha")
PAGE_ICON = os.getenv("PAGE_ICON", "⚡")

# ── Paths ─────────────────────────────────────────────────────────────────
DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
CLEAN_DIR = DATA_DIR / "clean"
SAMPLE_DIR = DATA_DIR / "sample"
# Committed demo extract (< ~20 MB) of your real data, so CI, fresh clones and Streamlit
# Cloud have data even though data/raw and data/clean are gitignored.
DEMO_DIR = DATA_DIR / "demo"
CACHE_DIR = DATA_DIR / "cache"  # cached LLM responses for offline demo

# ── LLM ───────────────────────────────────────────────────────────────────
ANTHROPIC_API_KEY = _secret("ANTHROPIC_API_KEY")
CLAUDE_MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")
# low | medium | high | xhigh | max. "low" keeps the demo snappy; raise for deeper analysis.
CLAUDE_EFFORT = os.getenv("LLM_EFFORT", "low")

# ── Feature flags: flip to False to hide a page cleanly if it breaks before the demo ──
ENABLE_MODEL_PAGE = os.getenv("ENABLE_MODEL_PAGE", "1") == "1"
ENABLE_AI_PAGE = os.getenv("ENABLE_AI_PAGE", "1") == "1"
