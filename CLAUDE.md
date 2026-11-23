# HackathonOS: operating manual for Claude

We are a team at a 24-hour data/AI hackathon. Optimise for **a working, impressive demo at
the deadline**, not for perfect code. Every hour matters; so does never breaking `main`.

@HACKATHON.md
@STATUS.md

## Stack (decided, do not relitigate)
- Python 3.12, **uv** for everything (`uv add`, `uv run`). Never `pip install`.
- **Streamlit** multipage app in `app/`, pages registered in `app/streamlit_app.py` via `st.navigation`.
- pandas + Plotly (via `app/core/charts.py`) + scikit-learn (via `app/core/ml.py`).
- Claude via the `anthropic` SDK, only through `app/core/llm.py` (has caching + offline fallback).
- Deploy: Streamlit Community Cloud from `main` (reads `requirements.txt`; run `make reqs` after `uv add`).

## Commands
| Task | Command |
|---|---|
| Run app | `make run` (http://localhost:8501) |
| All tests | `make test` (must pass before every commit to main) |
| Lint + format | `make fmt` |
| LLM eval | `make eval` (spends API credits) |
| Env check | `make doctor` |
| Regenerate sample data | `make sample` |

## Layout
```
app/streamlit_app.py   entry + navigation        app/core/data.py    load/schema/profile/clean
app/pages/*.py         one file per page         app/core/charts.py  branded Plotly factories
app/core/config.py     identity, paths, flags    app/core/ml.py      train/explain/what-if
app/core/ui.py         header/kpis/sidebar       app/core/llm.py     Claude + cache + offline
data/raw/              original files, NEVER edit   data/clean/  outputs of scripts/
data/sample/           synthetic demo data           data/cache/  cached LLM answers (commit before demo)
scripts/               reproducible data prep     evals/       LLM ground-truth checks
tests/                 smoke + unit tests         docs/        playbook, pitch, submission
```

## How to work
1. **Read `HACKATHON.md` first.** If the problem statement section is empty, tell the user to run `/kickoff`.
2. **Thin vertical slices.** Get a feature working end-to-end and ugly, then make it pretty.
3. **Reuse `app/core/`** before writing new helpers. Pages should be mostly layout.
4. **Verify, do not assume.** After UI changes run `make test`; for visual changes, screenshot with the
   Playwright MCP (`make run` first). Say what you verified and how.
5. **Small commits** with clear messages. Run `/checkpoint` at milestones; it tests, commits, pushes and updates `STATUS.md`.
6. **Respect scope.** If a request falls outside the "Building" list in `HACKATHON.md`, say so and ask before doing it.
7. **Update `STATUS.md`** (via `/handoff`) before a long task ends or context runs low, so a teammate or fresh session can continue.

## Code rules
- Pages call `ui.require_df()` and handle empty/missing data gracefully. A crash on stage is the worst outcome.
- Never put secrets in code. Keys live in `.env` (local) or Streamlit secrets (cloud), read via `core.config`.
- Don't send raw full datasets to the LLM. Use `data.llm_context(df)` (schema + stats + sample).
- New LLM features go through `llm.stream_text` / `llm.structured` so they get caching and offline fallback.
- Every new page gets covered automatically by `tests/test_app.py`; add a targeted test for new core logic.
- Prefer feature flags in `config.py` over deleting a half-broken page near the deadline.

## Gotchas (append when Claude or a teammate trips on something)
- pandas 3: string columns are `str` dtype, not `object`. Use `core.data.schema()` instead of `select_dtypes("object")`.
- Use `width="stretch"`, not the deprecated `use_container_width=True`.
- AppTest `switch_page` paths are relative to `app/`, e.g. `pages/explore.py`.
- App LLM settings are `LLM_MODEL` / `LLM_EFFORT`, not `CLAUDE_*`: Claude Code sets `CLAUDE_EFFORT` in its own shell.
- Streamlit Community Cloud reads `requirements.txt`, not `uv.lock`. Run `make reqs` after adding a dependency.

## Team agents (in `.claude/agents/`)
`data-scout` finds datasets · `data-wrangler` cleans/features · `app-builder` Streamlit UI ·
`ml-engineer` models + evals · `judge` harsh rubric review (read-only) · `demo-tester` clicks
through the demo script in a browser · `pitch-writer` deck, script, Q&A.
Run independent work in parallel subagents; use `/lanes` to split work across teammates' worktrees.
