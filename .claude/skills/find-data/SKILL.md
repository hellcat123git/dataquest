---
name: find-data
description: Finds, downloads and profiles datasets for the current problem. Use when the team needs data or the current dataset is weak.
argument-hint: [what data you need]
---

# Find data

Need: $ARGUMENTS (default: whatever `HACKATHON.md` says the problem requires)

1. Delegate the search to the `data-scout` subagent with the need and the problem context.
2. Present its top picks as a table and ask the user which to fetch.
3. Download the chosen files into `data/raw/` with the exact commands (kaggle CLI, curl,
   `wbgapi`, data.gov.in API, see `docs/DATA_SOURCES.md`). If a login is needed, tell the user.
4. Profile each file (shape, dtypes, nulls, 5 sample rows) and update the Data table in
   `HACKATHON.md`.
5. If cleaning is needed, delegate to the `data-wrangler` subagent.
