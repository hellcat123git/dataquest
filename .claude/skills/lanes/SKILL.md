---
name: lanes
description: Splits the current plan into parallel lanes with no shared files, one per teammate or Claude session, each in its own git worktree and branch. Use after kickoff and after each checkpoint.
argument-hint: [number of lanes, default 3]
disable-model-invocation: true
---

# Parallel lanes

Lanes requested: $ARGUMENTS (use 3 if empty)

Current state:
!`git status --short | head -20`
!`git worktree list`

1. Read `STATUS.md` → Next up and `HACKATHON.md` → Scope.
2. Group tasks into lanes so that **no two lanes edit the same file**. Typical split:
   - **data**: `scripts/`, `data/clean/`, `app/core/data.py`
   - **ml**: `app/core/ml.py` or a new `app/core/<engine>.py`, `evals/`
   - **app**: `app/pages/*.py`, `app/core/ui.py`, `app/core/charts.py`
   - **pitch**: `docs/`, `README.md`
   Shared files (`app/streamlit_app.py`, `app/core/config.py`) belong to the app lane; others
   request changes through it.
3. For each lane print the command to start it:
   `claude -w <lane>`. This creates a git worktree under `.claude/worktrees/<lane>` on a new branch
   and copies the gitignored files listed in `.worktreeinclude` (`.env`, raw data), so the lane has
   keys and data. Then `uv sync` inside it. Print a ready-to-paste first prompt for that session:
   its tasks, the files it owns, and "run `make test`, then `/ship`, when each task is done".
   (Teammates on their own laptops: `git switch -c lane/<lane>` in their clone.)
4. Update `STATUS.md` → In progress with lane, owner (ask), task and branch.
5. Remind: merge lanes into `main` at every checkpoint (hours 8, 14, 18) with `make test` green.
