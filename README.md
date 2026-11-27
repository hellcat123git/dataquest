# ⚡ HackathonOS

**A Claude Code-first operating system for 24-hour data & AI hackathons.**
Prepare before the event, run `make new-event` + `/kickoff` when the problem drops, and spend
the 24 hours on your idea, not on setup.

![Explore page](docs/screenshots/explore.png)

## What you get

| | |
|---|---|
| 🧠 **Shared brain** | `AGENTS.md` (rules for any AI tool) + `HACKATHON.md` (rules, problem, rubric, deadline, scope, demo script) + `STATUS.md` (handoff), loaded into every Claude session |
| 🤖 **6 subagents** | `data-scout` · `data-wrangler` · `ml-engineer` · `judge` · `demo-tester` · `pitch-writer`, used for isolation and fresh eyes |
| ⌨️ **14 slash commands** | One per phase: `/kickoff` → `/preflight` → `/lanes` → `/spec` → `/ship` → `/judge` → `/demo-check` → `/pitch` → `/submit` (+ `/find-data`, `/add-page`, `/web-app`, `/deploy`, `/handoff`) |
| 🧩 **Proven tools, repo-scoped** | Plugins `superpowers`, `frontend-design`, `code-simplifier`, `context7`, `session-report`, `ponytail` (`make plugins`); subagent model routing (Haiku search, Sonnet build, Opus judge, the oh-my-claudecode pattern); cloud bootstrap hook; [MCP catalog](docs/MCP_CATALOG.md) of about 40 servers by problem type |
| 🎨 **Design system** | Distinctive theme tokens, `.claude/rules/design.md` (anti-AI-slop rules + screenshot loop), `/web-app` scaffolds Next.js + Tailwind v4 + shadcn when you need a real website |
| 🛡️ **Enforced guard rails** | Hooks block secrets and raw-data edits, auto-format Python, run a lint + test gate before Claude finishes, and show a deadline countdown; a git pre-commit hook blocks leaked keys and red tests on `main` |
| 🔢 **Claims audit** | Every number shown to judges lives in `evals/claims.json` with the code that recomputes it; `make claims` fails if anything drifted |
| 📊 **A working app, day 0** | Streamlit app for *any* CSV, Excel or Parquet file: data health, exploration, one-click ML with baseline + drivers + what-if, Claude insight cards labelled computed vs inferred, and chat |
| 🎤 **Demo-safe AI** | Every Claude answer is cached; `DEMO_MODE=1` replays them offline when the Wi-Fi dies |
| ✅ **Tests, CI, evals** | Smoke tests for every page, unit tests, an LLM ground-truth eval, GitHub Actions |
| 📚 **Playbook** | Rules and disclosure guidance, hour-by-hour plan, what winners did, India data-source cheat-sheet, pitch and submission templates |

## ⚠️ Rules first
Some hackathons disqualify teams for pre-event commits, "pre-designed files", or undisclosed AI use.
Before the event, **ask the organisers in writing** whether a public starter template and Claude
Code are allowed. On the day, **don't compete from this repo**: run `make new-event NAME=<project>`
to get a fresh repo with one labelled import commit, and disclose the template and AI tools in your
README. Details: [`docs/PLAYBOOK.md`](docs/PLAYBOOK.md#before-the-event-rules-and-a-clean-repo-read-this-first).

## Quickstart

Prerequisites: [uv](https://docs.astral.sh/uv/getting-started/installation/), git, Node 20+ (browser testing), [Claude Code](https://code.claude.com).

```bash
git clone https://github.com/hellcat123git/dataquest.git && cd dataquest
make setup          # deps via uv, creates .env (add ANTHROPIC_API_KEY), enables git hooks
make plugins        # one-time: installs the repo's Claude Code plugins (project scope)
make run            # http://localhost:8501 with a synthetic sample dataset
claude              # then type /preflight
```

No `make` (plain Windows)? Use `uv sync` and `uv run streamlit run app/streamlit_app.py`.

## Hackathon day

| When | Command | What happens |
|---|---|---|
| H0 | `make new-event NAME=…`, then `/kickoff <problem>` | Checks the rules, interviews you, proposes 3 angles, fills `HACKATHON.md` (incl. `DEADLINE=`), scouts data, plans tasks |
| H1 | `/preflight`, `/deploy` | Every laptop verified; app live on Streamlit Cloud |
| H1 | `/lanes 3` | Parallel `claude -w` worktrees with clear file ownership, one per teammate |
| H2–18 | `/spec <feature>`, `/add-page`, `/find-data` | Spec, then build, then verify loops (showcase / solid / cut) |
| Milestones | `/ship` | Lint, test, commit, push, update `STATUS.md` |
| H8, H14, H20 | `/judge` | Rubric-scored critique citing files, unverified claims, generic-AI smells |
| H18+ | `/demo-check` | Clicks through your demo script in a real browser, online and offline |
| H20+ | `/pitch`, `/submit` | Deck outline, voice-over, Q&A bank, disclosure, final checklist |

## Commands
`make run` · `make test` · `make claims` · `make fmt` · `make lint` · `make eval` · `make preflight` ·
`make reqs` · `make new-event NAME=…` · `make strip-sample` · `make sample`

## Configuration
`.env` (local) or Streamlit secrets (cloud): `ANTHROPIC_API_KEY` · `LLM_MODEL` (default
`claude-opus-5-5`) · `LLM_EFFORT` (default `low`) · `DEMO_MODE=1` · `PROJECT_NAME` / `TAGLINE` /
`TEAM_NAME` · `ENABLE_MODEL_PAGE` / `ENABLE_AI_PAGE`.

Using **Claude Code on the web**? Point a session at the repo: `.claude/hooks/session-start.sh`
installs uv and the Python deps automatically. See [`docs/TOOLING.md`](docs/TOOLING.md).

## Why it's built this way
- [`docs/RESEARCH_REPORT.md`](docs/RESEARCH_REPORT.md): audit of the previous version, survey of starter kits, stack decision.
- [`docs/TOOLING.md`](docs/TOOLING.md): plugins, model routing, cloud bootstrap, optional token savers, and what we skipped.
- [`docs/INSIGHTS_REPORT.md`](docs/INSIGHTS_REPORT.md): how winners use AI agents, what experienced Claude Code users configure, what Indian hackathons reward and forbid, competing "hackathon OS" kits, and what changed as a result.
