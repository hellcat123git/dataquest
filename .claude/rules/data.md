---
paths:
  - "scripts/**"
  - "data/**"
  - "app/core/data.py"
  - "app/core/ml.py"
---

# Data & ML rules

- `data/raw/` is immutable (a hook enforces this). All transformations live in `scripts/*.py`,
  read from `data/raw/`, write to `data/clean/`, and are re-runnable top to bottom.
- Name scripts by order: `scripts/01_clean_<source>.py`, `02_features.py`, `03_train.py`.
- Print a short report at the end of every script: rows in/out, nulls, columns created.
- Prefer parquet for intermediate outputs (types survive); CSV for anything judges may open.
- Big raw files (>50 MB) stay out of git (`.gitignore` covers `data/raw/*` except `.gitkeep`).
  Document how to download them in `HACKATHON.md` → Data.
- Joins: assert row counts before/after (`assert len(out) == len(left)`), since silent fan-out is the #1 data bug.
- Models: always report a naive baseline next to the metric (`core.ml.train` does). Hold out a
  test split; never report training accuracy.
- Leakage check: if a feature is only known *after* the outcome, drop it (e.g. `delivery_days`
  is only known after shipping, so it can't be used to predict returns at checkout).
- Fairness: if the data has gender/caste/region, check metric parity across groups and mention
  it in the pitch. Judges ask about this.
