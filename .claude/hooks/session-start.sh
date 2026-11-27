#!/bin/bash
# Cloud bootstrap: in Claude Code on the web, install everything this repo needs at session start,
# so pointing a cloud session at a fresh copy of the repo "just works". Local sessions skip it
# (run `make setup` once instead). Idempotent: reinstalls only when a dependency file changes.
set -euo pipefail

if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi

cd "${CLAUDE_PROJECT_DIR:-.}"

# Global tools, only if missing
if ! command -v uv >/dev/null 2>&1; then
  curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null
  export PATH="$HOME/.local/bin:$PATH"
fi

# Python deps into .venv (gitignored). The hash file lives inside .venv so it vanishes with it.
hashes=.venv/.session-start.sha256
if ! sha256sum --check --status "$hashes" 2>/dev/null; then
  rm -f "$hashes"
  uv sync --locked --quiet
  sha256sum .claude/hooks/session-start.sh pyproject.toml uv.lock .python-version > "$hashes"
fi

# Every session: make the venv and uv visible to Claude's shell, and enable the repo's git hooks.
if [ -n "${CLAUDE_ENV_FILE:-}" ]; then
  echo "export PATH=\"$HOME/.local/bin:$PWD/.venv/bin:\$PATH\"" >> "$CLAUDE_ENV_FILE"
fi
git config core.hooksPath .githooks 2>/dev/null || true
