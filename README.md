# ⚡ HackathonOS

**A Claude Code-first operating system for 24-hour data & AI hackathons.**
Clone it before the event, run `/kickoff` when the problem drops, and spend the 24 hours on
your idea, not on setup.

![Explore page](docs/screenshots/explore.png)

## What you get

| | |
|---|---|
| 🧠 **A brain for Claude** | `CLAUDE.md` + `HACKATHON.md` (problem, rubric, scope, demo script) + `STATUS.md` (handoff), loaded into every session |
| 🤖 **7 specialist subagents** | `data-scout` · `data-wrangler` · `app-builder` · `ml-engineer` · `judge` · `demo-tester` · `pitch-writer` |
| ⌨️ **13 slash commands** | One per phase: `/kickoff` → `/lanes` → `/plan` → `/checkpoint` → `/judge` → `/demo-check` → `/pitch` → `/submit` |
| 🛡️ **Guard rails** | Hooks block secrets and raw-data edits, auto-format Python; safe permission defaults |
| 📊 **A working app, day 0** | Streamlit app that works on *any* CSV/Excel/Parquet: data health, exploration, one-click ML with explanations and what-if, Claude-powered insights and chat |
| 🎤 **Demo-safe AI** | Every Claude answer is cached; `DEMO_MODE=1` replays them offline when the Wi-Fi dies |
| ✅ **Tests + CI + evals** | Smoke tests for every page, unit tests, an LLM ground-truth eval, GitHub Actions |
| 📚 **Playbook** | Hour-by-hour plan, roles, data-source cheat-sheet, pitch and submission templates |

## Quickstart

Prerequisites: [uv](https://docs.astral.sh/uv/getting-started/installation/), git, Node 20+ (for browser testing), [Claude Code](https://code.claude.com).

```bash
git clone https://github.com/hellcat123git/dataquest.git && cd dataquest
make setup          # installs deps (uv) and creates .env, so add your ANTHROPIC_API_KEY
make run            # http://localhost:8501 with the sample dataset loaded
claude              # then type /doctor
```

No `make` (e.g. plain Windows)? Use `uv sync` and `uv run streamlit run app/streamlit_app.py`.

## Hackathon day in 8 commands

| When | Command | What happens |
|---|---|---|
| H0 | `/kickoff <paste problem>` | Decodes the problem, proposes 3 angles, fills `HACKATHON.md`, scouts data, plans tasks |
| H1 | `/doctor`, `/deploy` | Every laptop verified; template live on Streamlit Cloud |
| H1 | `/lanes 3` | Splits work into parallel git worktrees with no shared files, one Claude per teammate |
| H2–18 | `/plan <feature>`, `/add-page`, `/find-data` | Spec, then build, then verify loops |
| Milestones | `/checkpoint` | Lint, test, commit, push, update `STATUS.md` |
| H8, H14, H20 | `/judge` | Harsh rubric-based critique with ranked fixes |
| H18+ | `/demo-check` | Clicks through your demo script in a real browser, online and offline |
| H20+ | `/pitch`, `/submit` | Slides, voice-over, Q&A bank, judges' README, final checklist |

Full timeline and rules: [`docs/PLAYBOOK.md`](docs/PLAYBOOK.md).

## Repo map

```
CLAUDE.md, HACKATHON.md, STATUS.md   context Claude reads every session
.claude/agents/   subagents          .claude/skills/   slash commands
.claude/rules/    path-scoped rules  .claude/hooks/    guard rails
.claude/settings.json  permissions + hooks       .mcp.json  Playwright MCP
app/streamlit_app.py   entry + navigation        app/pages/  Home · Explore · Predict · Ask AI
app/core/              data · charts · ml · llm · ui · config
data/raw → scripts/ → data/clean     data/sample (synthetic)   data/cache (AI answers)
evals/   LLM ground-truth eval       tests/   smoke + unit      docs/   playbook & templates
```

## Commands

`make run` · `make test` · `make fmt` · `make lint` · `make eval` · `make doctor` · `make reqs` · `make sample`

## Configuration

`.env` (local) or Streamlit secrets (cloud):
- `ANTHROPIC_API_KEY`: enables live AI (without it the app runs on cached or offline answers)
- `LLM_MODEL` (default `claude-opus-5-5`), `LLM_EFFORT` (default `low` for snappy demos)
- `DEMO_MODE=1`: replay cached AI answers only
- `PROJECT_NAME`, `TAGLINE`, `TEAM_NAME`; `ENABLE_MODEL_PAGE` / `ENABLE_AI_PAGE` feature flags

## Why it's built this way

See [`docs/RESEARCH_REPORT.md`](docs/RESEARCH_REPORT.md): an audit of the previous version
plus a survey of hackathon kits and Claude Code workflow kits on GitHub, and the stack decision.
