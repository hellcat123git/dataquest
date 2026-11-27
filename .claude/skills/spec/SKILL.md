---
name: spec
description: Writes a lightweight one-page spec (goal, acceptance checks, files, steps) for a feature before building it, then builds it until checks pass. Use for any feature bigger than ~30 minutes.
argument-hint: <feature description>
---

# Spec, then build

Feature: $ARGUMENTS

1. Check it against the Scope in `HACKATHON.md`. If it is outside the MVP, say so and ask.
2. Write `docs/changes/<short-slug>.md` (under 30 lines):
   - **Goal:** the user-visible outcome, one sentence
   - **Acceptance checks:** 2–5 concrete, verifiable checks (a test, a screenshot, a number)
   - **Files:** the files to create or touch (prefer `app/core/` for logic, `app/pages/` for UI)
   - **Steps:** ordered, each ≤30 min
   - **Risks / fallback:** what we demo if this fails
3. Show the plan and wait for a "go" unless the user said to proceed directly.
4. Build step by step. After each step run `make test`. Use subagents for independent steps
   (e.g. `data-wrangler` builds the table while you build the page).
   Triage every feature as **showcase** (in the demo), **solid** (works, not demoed) or **cut**.
   Never fake a feature: cut it or label it "prototype".
5. Verify every acceptance check and report pass/fail for each. Don't claim done on a fail.
6. Commit with a message referencing the slug.
