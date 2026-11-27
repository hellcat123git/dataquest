# HackathonOS research report

> This is the v1 report. Skill renames (`/doctor`→`/preflight`, `/plan`→`/spec`, `/checkpoint`→`/ship`), the neutral retail sample data, and other v2 changes are explained in [INSIGHTS_REPORT.md](INSIGHTS_REPORT.md).

_November 2026. Why this repo was rebuilt, what we learned from other hackathon kits on GitHub, and what HackathonOS v1 contains._

## 1. Verdict on the original starter kit

The original "HackathonOS" (commits `86c5901` to `baf7f5f`) had good intentions (role agents,
MCP servers, a dashboard) but it **was not usable as shipped**:

| Problem | Evidence | Impact |
|---|---|---|
| App crashed on launch | Every page imported `src/components/visuals.py`, which did not exist. Its code lived only inside `agents/graphic-designer/SKILL.md`. Reproduced: `ModuleNotFoundError: No module named 'src.components.visuals'` | Nothing ran |
| README described files that didn't exist | `lottie_loader.py`, `openai_client.py`, `huggingface_client.py`, `data_pipeline/`, `assets/`, `LICENSE` | Misleading onboarding |
| Pinned stale versions | `streamlit==1.32`, `numpy==1.26`, `google-generativeai==0.5.4` (deprecated SDK), `gemini-1.5-flash` | Breaks on Python 3.13; dead model name |
| 27 dependencies, ~10 used | folium, wordcloud, reportlab, fpdf2, kaggle, datasets… | Slow installs, more breakage |
| "Agents" were prompts to paste into a chat | `agents/*/SKILL.md` used no Claude Code format (no frontmatter, wrong location) | Claude Code could not auto-delegate to them |
| 8 MCP servers via `uvx` with wrong package names | e.g. `mcp-server-brave-search`, `mcp-server-kaggle` | Most would fail to start; Claude Code already has web search/fetch built in |
| AI page fabricated statistics in "demo mode" | Hard-coded "23.7% upward trend", "R² = 0.78" | Dangerous in front of judges |
| LLM saw only the first 50 rows | `df.head(50).to_json()` | Answers not grounded in the whole dataset |
| Fake prediction | Linear regression of a metric on a date ordinal | Weak ML story |
| No tests, no CI, no lockfile | n/a | No way to know `main` works |
| Inconsistent decisions | `DECISIONS.md` said "Healthcare" while the problem statement was career guidance | Confusing shared context |

**Conclusion:** keep the *idea* (a team operating system around AI agents), and rebuild
the implementation from scratch on Claude Code's native primitives.

## 2. What exists on GitHub (landscape survey)

Three research agents surveyed the ecosystem in parallel.

### Hackathon starter kits
- **sahat/hackathon-starter** (~35k★): a Node/Express app with auth and OAuth. Its API-key guides and "delete what you don't need" advice are worth copying. But it needs MongoDB, OAuth apps and lots of auth code that a data hackathon never demos.
- **vercel/ai-chatbot** (~21k★): polished Next.js and AI SDK. Good for chat products, but needs Postgres, migrations and a gateway key before the first run.
- **cookiecutter-data-science** (~10k★): its *data hygiene* ideas are excellent (immutable `data/raw`, numbered scripts, a Makefile). The package scaffolding is overkill.
- **Claude-Code-native hackathon kits** (melizalde-ds/hackathon-starter, juanlizarazo/hackathon-starter-kit) are tiny but the most on-target. They have a brief file with the rubric, slash commands for each phase, guard rails on push, a "gotchas" list that grows, and a short root instruction file with topic rules.

### Claude Code workflow kits
- **anthropics/skills**: the reference skill format.
- **obra/superpowers**: brainstorm, then plan, then subagent execution, then verification. Used by a winner of an Anthropic hackathon. Its strict TDD is too slow for demo code.
- **everything-claude-code**: also grew out of a hackathon win. Its useful idea is to "optimise the context window, persist everything else" (save/resume sessions). The full install advertises hundreds of skills, which costs context.
- **github/spec-kit**, **BMAD**: thorough, but too much ceremony for 24 hours. **OpenSpec** and **PRP** (context-engineering-intro) are the right weight: one small spec per change with validation gates.
- **wshobson/agents**, **VoltAgent subagents**, **davila7 templates**: huge catalogs. Pick 2–3 ideas; don't install the catalog.
- **ruflo (claude-flow)**, **SuperClaude**: swarm and persona frameworks with a large install footprint and unverified claims. Avoid during a hackathon.
- **Native agent teams and worktrees**: Claude Code now supports parallel sessions in git worktrees and experimental agent teams. The docs recommend 3–5 parallel workers with clear file ownership.

### What winners actually did
- Planned first and wrote the demo script early.
- Ran separate Claude sessions per domain to keep contexts clean.
- Built a ground-truth eval early ("would do it first next time").
- Reviewed every diff.
- Reserved far more time for the demo video than expected.

### Anti-patterns to avoid
- Installing mega-catalogs of agents or skills.
- Heavy spec ceremony for every feature.
- Swarm frameworks.
- Strict TDD on throwaway UI.
- Boilerplate that needs infrastructure (databases, OAuth) before it runs.
- Many MCP servers enabled by default.
- Unbounded parallel agents editing the same files.
- Leaving the demo for last.

## 3. Stack decision

| Option | Verdict |
|---|---|
| **Streamlit 1.67** + pandas + Plotly + scikit-learn | ✅ **Default.** Fastest path from dataset to an interactive demo; `st.navigation`, theming, `AppTest` for tests; one-click free deploy on Community Cloud |
| Gradio 6 | Good for "model in, output out" demos; weaker for multi-page dashboards |
| Next.js 16 + shadcn + AI SDK 7 | Best polish for consumer or chat products; needs a JS-fluent teammate. Use only if the problem is product-heavy |
| Reflex / NiceGUI | Promising but pre-1.0 or less battery-included; risky in 24 hours |

Tooling: **uv** (lockfile, `uv sync --locked` in CI), **ruff**, **pytest + Streamlit AppTest**.
LLM: **Claude via the `anthropic` SDK** (`claude-opus-5-5`), streaming, structured output via pydantic,
server-side refusal fallbacks, and a response cache so the demo works offline.

## 4. What HackathonOS v1 contains, and why

| Feature | Why (source of idea) |
|---|---|
| `HACKATHON.md` brief with rubric, user, wow moment, scope and demo script, imported into every Claude session | Both Claude-native hackathon kits and the winners' write-ups put the brief and rubric first |
| Short `CLAUDE.md` (~80 lines) plus path-scoped `.claude/rules/` (streamlit, data, llm) | Rules load only when relevant files are touched, saving context |
| `STATUS.md` with `/handoff` and `/ship` | Session and shift handoff that survives compaction (everything-claude-code's save/resume) |
| Subagents (v1 had 7; v2 keeps 6: data-scout, data-wrangler, ml-engineer, judge, demo-tester, pitch-writer) | Mapped to the real hackathon roles; model tiering (opus for judgement, sonnet for building) |
| 13 skills: `/kickoff`, `/preflight`, `/find-data`, `/spec`, `/lanes`, `/add-page`, `/ship`, `/handoff`, `/judge`, `/demo-check`, `/pitch`, `/deploy`, `/submit` | One command per phase of the 24-hour timeline; `/plan` is OpenSpec-weight, `/lanes` uses worktrees with file ownership |
| Hooks: block secrets (`.env`, `secrets.toml`, `kaggle.json`), make `data/raw` immutable, auto-ruff on every Python edit | Guard rails from the hackathon kits; data hygiene from cookiecutter-data-science |
| Permissions: common dev commands pre-approved; push/merge/reset need confirmation; force-push denied | Fewer prompts without losing safety |
| One MCP server (Playwright) for browser verification | Claude Code already has web search/fetch; only browser testing adds real value |
| A **working** app: Home (data health + clean), Explore (filters, trend, breakdown, correlations), Predict (auto ML, baseline, importances, what-if), Ask AI (structured insight cards + streaming chat) | Domain-agnostic: drop in any CSV, Excel, Parquet or JSON file and it works |
| `core/llm.py` with caching, offline replay, `DEMO_MODE`, refusal fallbacks | A broken network on stage can't kill the demo |
| `data.llm_context()`: schema + stats + group means + a random sample instead of raw rows | Grounded answers, about 3k tokens for a 1.5k-row dataset |
| `evals/` ground-truth harness (`make eval`) | The winners' top regret was not building evals first |
| Synthetic sample dataset with planted signal (v1: student careers; v2: neutral retail orders, to avoid resembling a likely problem statement) | Demoable before real data arrives; teaches the leakage and fairness checks |
| Tests: every page renders, model trains from the UI, cleaning persists, LLM live/offline/cache paths | `make test` before every push; CI on GitHub Actions |
| `requirements.txt` exported from uv | Streamlit Community Cloud doesn't read `uv.lock` |
| Docs: playbook (hour-by-hour), data-sources cheat-sheet, pitch template, submission checklist, judges' README template | The non-code work that wins hackathons |

## 5. Verification performed
- `make test`: 17 tests passed in v1 (18 in v2, which adds the claims audit) (page smoke tests, UI interactions, core units, LLM paths with a fake client).
- `make lint`: clean.
- Ran the real Streamlit server and drove it with Playwright: all 4 pages render with no exceptions; model training from the UI works and recovers the planted drivers (v1 data: affordability, parent-student conflict; re-verified on the v2 retail data).
- Checked the Anthropic SDK request serialization against a local stub server (beta header, `fallbacks`, structured output schema).
- Hooks tested with simulated payloads (`.env` blocked, `.env.example` allowed, `data/raw` edits blocked, formatter applied).
- **Not verified here:** a live Claude API call (no API key in the build environment). Run `make eval` with your key to confirm.

## 6. Recommended next steps (before the event)
1. Every teammate: install uv, Node and Claude Code; clone; `make setup`; `make preflight`.
2. Create Kaggle, data.gov.in and Streamlit Community Cloud accounts; get an Anthropic API key with credit.
3. Do a dry run: pick an old problem statement (e.g. `docs/examples/prism_problem_statement.md`), run `/kickoff`, and build for 3 hours. Fix whatever slows you down.
4. Run `make eval` once with a key to confirm the live AI path.
5. If the problem is likely to be product or chat heavy, prepare a Next.js variant in advance.
