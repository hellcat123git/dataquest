@AGENTS.md
@HACKATHON.md
@STATUS.md

# Claude Code specifics

- If `HACKATHON.md` still has `_TBD_` in the problem statement, tell the user to run `/kickoff`.
- **Verify with evidence.** After a change, run the relevant check and show the result: `make test`
  for logic, a Playwright screenshot of http://localhost:8501/<page> for UI (start `make run`
  in the background first), `make claims` for any number. Don't say "done" without one.
- For anything touching more than 3 files, write a `/spec` first or use plan mode.
- Use subagents for isolation, not for smarter answers: `data-scout` (noisy web search),
  `data-wrangler` (bulk data prep), `ml-engineer` (modelling + evals), `judge` (fresh-eyes
  review), `demo-tester` (browser run-through), `pitch-writer` (story + Q&A).
- Phase commands: `/kickoff` → `/preflight` → `/lanes` → `/spec` → `/ship` → `/judge` →
  `/demo-check` → `/pitch` → `/submit`. `/handoff` before ending a session.
- Hooks enforce secrets protection, immutable raw data, auto-formatting and a fast test gate on
  stop. If one blocks you, fix the cause; never work around it.
- Data scripts run via Bash are not covered by `/rewind`: commit before running them.
- Plugins (superpowers, ponytail, frontend-design…) are helpers. When their workflow conflicts with
  this file or the phase commands, **this repo wins**: no mandatory brainstorming or TDD for demo UI
  (use TDD for `app/core/` logic), and ponytail's "less code" never cuts a demo-script feature.
