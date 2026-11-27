# Agent instructions (shared by Claude Code, Codex, Cursor, Copilot…)

Team project at a 24-hour data/AI hackathon. Optimise for **a working, honest, impressive demo
at the deadline**. `main` must always be demoable.

## Stack (decided, do not relitigate)
- Python 3.12 + **uv** (`uv add`, `uv run`; never `pip install`).
- **Streamlit** app in `app/`; pages registered in `app/streamlit_app.py` with `st.navigation`.
- pandas + Plotly (`app/core/charts.py`) + scikit-learn (`app/core/ml.py`).
- Claude via the `anthropic` SDK, only through `app/core/llm.py` (caching + offline replay).
- Deploy: Streamlit Community Cloud from `main` (reads `requirements.txt`).

## Commands
| Task | Command |
|---|---|
| Run app | `make run` → http://localhost:8501 |
| Tests (before every push) | `make test` |
| Verify every number we show judges | `make claims` |
| Format / lint | `make fmt` / `make lint` |
| LLM ground-truth eval (costs credits) | `make eval` |
| Machine check | `make preflight` |
| After `uv add` | `make reqs` |

## Rules that are not obvious from the code
- `data/raw/` is immutable. Transformations are re-runnable scripts in `scripts/` that write to `data/clean/`.
- **Every number shown to judges** (app copy, deck, README, demo script) gets an entry in
  `evals/claims.json` with the pandas expression that recomputes it. Never quote a number that
  `make claims` does not verify. Label anything else as an estimate.
- The LLM never computes statistics: code computes, the model narrates. Feed it
  `data.llm_context(df)` or computed results, never raw full datasets.
- Pages must not crash: use `ui.require_df()`, guard optional columns, wrap LLM/model calls.
- Prefer a feature flag in `app/core/config.py` over deleting a half-broken page near the deadline.
- Secrets live in `.env` / Streamlit secrets only. Never read, print or commit them.
- Scope lives in `HACKATHON.md`. Work outside the "Building" list needs the user's OK.
- Never fake a feature in the demo. Cut it or label it "prototype" instead.

## Gotchas (append one line whenever an agent or teammate trips)
- pandas 3: strings are `str` dtype, not `object`. Use `core.data.schema()` for column typing.
- Streamlit: `width="stretch"`, not the deprecated `use_container_width=True`.
- AppTest `switch_page` paths are relative to `app/` (e.g. `pages/explore.py`).
- App LLM settings are `LLM_MODEL` / `LLM_EFFORT`; Claude Code sets `CLAUDE_EFFORT` in its own shell.
- Streamlit Cloud reads `requirements.txt`, not `uv.lock`.
