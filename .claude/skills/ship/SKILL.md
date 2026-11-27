---
name: ship
description: Safe save point. Runs lint and tests, commits, pushes the current branch, refreshes requirements.txt and updates STATUS.md. Use after every working milestone and at hours 8/14/18/22.
argument-hint: [milestone message]
disable-model-invocation: true
---

# Ship (save point)

Milestone: $ARGUMENTS

Branch and changes:
!`git branch --show-current`
!`git status --short | head -30`

1. `make fmt` then `make test`. If tests fail, **stop** and fix (or ask) before committing.
2. If `pyproject.toml` changed since the last commit, run `make reqs` so Streamlit Cloud gets
   the new dependency.
3. Update `STATUS.md`: move finished items to Done, refresh Next up and Blockers, set
   "Last updated" to the current time and whether the demo is ready.
4. Stage only relevant files (never `.env`, large raw data, or `.venv`). Commit with a clear
   message: `<area>: <what works now>`.
5. Push the current branch (`git push -u origin HEAD`). If on a lane branch, remind the user to
   merge into `main` at the next team sync.
6. Print a 3-line summary: what's saved, tests status, what's next.
