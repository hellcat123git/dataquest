---
name: preflight
description: Verifies the environment is demo-ready (uv, Python, deps, API key, tests, git remote, app boots). Use at minute zero on every teammate's machine and whenever something "works on my machine".
disable-model-invocation: true
---

# Preflight

Run `make preflight` and show the output. For every ✗ line, explain the fix in one line:
- uv missing → `curl -LsSf https://astral.sh/uv/install.sh | sh` (Windows: `powershell -c "irm https://astral.sh/uv/install.ps1 | iex"`)
- deps → `uv sync`
- ANTHROPIC_API_KEY missing → user creates `.env` from `.env.example` and pastes their key
  (never read or edit `.env` yourself)
- tests failing → run `make test` and diagnose the first failure
- no git remote / not on a branch → explain how to set it up

- plugins not installed (Claude can't see `superpowers`/`frontend-design` skills) → `make plugins`, then restart

Finish with a one-line verdict: READY or NOT READY (list blockers).
