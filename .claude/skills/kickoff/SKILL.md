---
name: kickoff
description: Hour-0 setup. Turns the problem statement into a filled HACKATHON.md (user, wow moment, scope, rubric, demo script) and a first plan. Use at the very start of the hackathon.
argument-hint: [problem statement text or path]
disable-model-invocation: true
---

# Kickoff

Problem statement input: $ARGUMENTS
(If empty, ask the user to paste it, or check `docs/problem_statement.md`.)

Do this in order, quickly (target: 20 minutes of wall-clock):

1. **Save the source.** Write the verbatim problem statement to `docs/problem_statement.md`.
2. **Decode it.** List: the explicit deliverables, the implicit evaluation criteria, any provided
   data, the buzzwords the organisers clearly care about (e.g. "conflict index", "financial
   constraint solver"), and hard constraints.
3. **Generate 3 solution angles.** For each: target user, the decision it helps them make, the
   wow moment, data needed, and a feasibility score for 24h with our stack. Recommend one and
   say why it scores best on the rubric. **Ask the user to pick** before continuing.
4. **Fill `HACKATHON.md`** completely for the chosen angle: problem, rubric (ask the user for
   the official one if not in the statement), user, one-line pitch, wow moment, data table,
   MVP scope (≤5 items, priority order), stretch, not-building, and a 90-second demo script
   written backwards from the pitch. Keep it under 80 lines.
5. **Data.** Launch the `data-scout` subagent in parallel with step 4 to find datasets.
6. **Rename the app.** Set `PROJECT_NAME`/`TAGLINE` defaults in `app/core/config.py` and rewrite
   the three hero cards in `app/pages/home.py`.
7. **Plan.** Break the MVP into 4–8 tasks, each ≤2h, tagged by lane (data / ml / app / pitch).
   Put them in `STATUS.md` → Next up, then suggest running `/lanes` to assign teammates.
8. Commit: `kickoff: <project name> brief and plan`.
