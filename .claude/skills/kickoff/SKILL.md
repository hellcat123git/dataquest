---
name: kickoff
description: Hour-0 setup. Checks the event rules, then turns the problem statement into a filled HACKATHON.md (user, wow moment, scope, rubric, deadline, demo script) and a first plan. Use at the very start of the hackathon.
argument-hint: [problem statement text or path]
disable-model-invocation: true
---

# Kickoff

Problem statement input: $ARGUMENTS
(If empty, ask the user to paste it, or check `docs/problem_statement.md`.)

Work fast (target: 30 minutes of wall-clock), in this order:

0. **Rules first (can disqualify us).** Ask the user for the event rules or rulebook link and
   check three things: (a) are AI coding assistants allowed, and must they be disclosed? (b) is
   pre-existing code or a starter template allowed? (c) must the repo be created after the start?
   Record the answers under `## Rules` in `HACKATHON.md`. If anything is unclear, draft a
   one-line question for the organisers ("We use a public, generic open-source starter template
   and Claude Code; is that allowed?") and tell the user to get a written answer. If this repo
   has pre-event commits and the rules require fresh work, stop and tell them to run
   `make new-event` first.
1. **Save the source.** Write the verbatim problem statement to `docs/problem_statement.md`.
2. **Interview.** Ask the user up to 5 short questions you can't infer: judging rubric and
   weights, demo length, deadline (local time), team skills, any provided data. Don't continue
   until the rubric and deadline are known (estimates are fine, but mark them).
3. **Decode it.** List the explicit deliverables, implicit evaluation criteria, buzzwords the
   organisers care about, and hard constraints.
4. **Generate 3 solution angles,** deliberately different, not the first obvious "LLM chatbot"
   idea every team will have. For each: target user, decision helped, wow moment, data needed,
   24h feasibility, and how it beats existing products (search the web for 2–3 competitors).
   Recommend one by rubric fit. **Ask the user to pick.**
5. **Fill `HACKATHON.md`** for the chosen angle (under 80 lines). Write the deadline exactly as
   `DEADLINE=YYYY-MM-DDTHH:MM+05:30` (ISO 8601 with UTC offset; the status line and session
   hook parse it). Fill MVP scope (≤5 items), stretch, not-building, and a 90-second demo script
   written backwards from the pitch.
6. **Data and tools.** Launch the `data-scout` subagent in parallel with step 5. Then pick 0–3
   MCP servers from `docs/MCP_CATALOG.md` that fit this problem (selection guide). Print the exact
   `claude mcp add` commands and the auth each needs, and note them in `HACKATHON.md` → Data. If the
   problem needs a product-style website, suggest `/web-app`.
7. **Make it ours.** Set `PROJECT_NAME`/`TAGLINE` in `app/core/config.py`, rewrite the hero cards
   in `app/pages/home.py`, change `BRAND`/`PALETTE` in `app/core/charts.py` and `primaryColor`
   in `.streamlit/config.toml` (avoid the generic "AI purple" look). Once real data lands, run
   `make strip-sample`, commit a small extract (< ~20 MB) to `data/demo/` so CI, fresh clones and
   the deployed app have data, and add claims/eval cases for it.
8. **Plan.** Break the MVP into 4–8 tasks of at most 2h each, tagged by lane (data / ml / app / pitch),
   into `STATUS.md` → Next up, then suggest `/lanes`.
9. Commit: `kickoff: <project name> brief and plan`.
