# Tooling: what's installed, what's optional, and why

Everything here is **scoped to this repo**. Clone it (or `make new-event`) and the same setup
comes along. Nothing touches your global Claude Code config unless you choose to.

## How "clone and it works" happens

| Layer | Where | How it reaches a teammate |
|---|---|---|
| Rules, brief, status | `AGENTS.md`, `CLAUDE.md`, `HACKATHON.md`, `STATUS.md` | Committed; loaded every session |
| Subagents, skills, path rules | `.claude/agents`, `.claude/skills`, `.claude/rules` | Committed; available immediately |
| Hooks, permissions, status line | `.claude/settings.json` | Committed; applies after you trust the folder |
| MCP servers | `.mcp.json` (Playwright) | Committed; approve once per clone |
| **Plugins** | `.claude/settings.json` → `enabledPlugins` | Committed and turned on, but Claude Code still needs a **one-time install per clone**: run `make plugins` |
| Python deps | `pyproject.toml` + `uv.lock` | `make setup` locally; **automatic in Claude Code on the web** via `.claude/hooks/session-start.sh` |
| Git guard | `.githooks/pre-commit` | `make setup` (or the cloud hook) sets `core.hooksPath` |

**Claude Code on the web:** point a cloud session at the repo and the SessionStart hook installs
uv and the Python deps (cached; it reinstalls only when `pyproject.toml`/`uv.lock` change). Cloud
sessions honour `enabledPlugins` only for marketplaces already added for your account, so add
third-party plugins (e.g. ponytail) once at claude.ai → Customize → Plugins.

## Plugins enabled for this repo (`make plugins`)

| Plugin | Why | Cost |
|---|---|---|
| `superpowers` (obra) | Proven skill library: brainstorming → plans → verification-before-completion, systematic debugging, TDD when you want it | Skills load on demand |
| `frontend-design` (Anthropic) | Distinctive, non-generic UI; pairs with `.claude/rules/design.md` and `/web-app` | Loads when doing UI |
| `code-simplifier` (Anthropic) | Simplifies recently changed code without changing behaviour; use before `/ship` | On demand |
| `context7` | Current docs for fast-moving libraries (pandas 3, Streamlit, Next.js) instead of stale memory | MCP tools load lazily |
| `session-report` (Anthropic) | HTML report of where your tokens went (expensive prompts, cache efficiency) | On demand |
| `ponytail` | "Laziest senior dev" mode: writes less code. `/ponytail lite\|full\|ultra\|off`, `/ponytail-review`. Its own benchmark claims −45% tokens (**unverified**) | Prompt-only |

**Measured cost** (`claude plugin details`, Nov 2026). Always-on tokens added to every session:

| Plugin | Always-on | Hooks | Notes |
|---|---|---|---|
| superpowers | ~848 | SessionStart (injects its "using-superpowers" guide) | 15 skills on demand. CLAUDE.md says our phase commands win any conflict |
| ponytail | ~641 | SessionStart, SubagentStart, UserPromptSubmit | Defaults to `full` mode; **we set `PONYTAIL_DEFAULT_MODE=lite`** in settings `env` so it never cuts demo features |
| frontend-design | ~80 | none | |
| session-report | ~72 | none | |
| code-simplifier | ~66 | none | agent |
| context7 | ~0 | none | MCP schemas load lazily |
| **Total** | **~1.7k** | | Under 1% of a 200k window. Disable superpowers and ponytail if you want it near zero |

To opt out locally, set a plugin to `false` in `.claude/settings.local.json` (gitignored).
`claude plugin details <name>` shows each plugin's always-on token cost.

## Model routing (the oh-my-claudecode idea, without the framework)
The orchestration system with Haiku for search, Sonnet for implementation and Opus for planning is
**oh-my-claudecode** (github.com/Yeachan-Heo/oh-my-claudecode, about 41k stars). We copied its routing
into our own subagents' `model:` field:

| Model | Agents | Why |
|---|---|---|
| haiku | `data-scout` | Search and fetch; cheap and fast |
| sonnet | `data-wrangler`, `ml-engineer`, `demo-tester`, `pitch-writer` | Building and testing |
| opus | `judge` | Judgement and review; worth the cost |

**Why we didn't install OMC itself:**
- It registers about 30 hooks across 11 events, which would overlap our secret guard, raw-data guard,
  formatter and Stop test gate.
- Its setup writes to CLAUDE.md (by default `--global` overwrites `~/.claude/CLAUDE.md`).
- Its `/team`, `/autopilot` and `/ralph` modes duplicate our `/spec` → `/ship` → `/judge` flow.
- It ships frequent releases, and its 30–50% token-saving claim is unmeasured.

If you want to try it, install it at **user scope on one laptop**, never in the event repo:
`/plugin marketplace add https://github.com/Yeachan-Heo/oh-my-claudecode`, then `/plugin install oh-my-claudecode@omc`.

## Optional per-person tools (not committed)
- **RTK (Rust Token Killer)**: a hook that compresses Bash output (pytest, ruff, git) before Claude
  reads it. Its README claims up to 90% (estimated). `brew install rtk` / `winget install rtk-ai.rtk`, then `rtk init -g`.
- **ccusage**: `npx ccusage daily` shows spend from local logs.
- **Serena**: a symbol-level code-navigation MCP. Worth it on large codebases, not on a 24h project.
- **oh-my-claudecode**: see above.

## Deliberately skipped
- claude-mem: runs a background service; overkill for 24h.
- claude-context: needs OpenAI and Milvus keys.
- ruflo/claude-flow and SuperClaude: a heavy install footprint and unverified claims.
- Mega-catalogs of 100+ agents: they cost context and time spent choosing.
- `ralph-loop` / "keep going until done": token burn without a pass/fail check. Our Stop hook is the safe version.

## MCP servers
See [`MCP_CATALOG.md`](MCP_CATALOG.md) for about 40 verified servers by problem type. `/kickoff` recommends
which to add. Keep the committed set to 2–4.
