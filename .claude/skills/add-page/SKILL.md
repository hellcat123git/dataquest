---
name: add-page
description: Scaffolds and builds a new Streamlit page wired into navigation, following project conventions, and verifies it renders. Use when the user wants a new screen or view.
argument-hint: <what the page should show and for whom>
---

# Add a page

Page request: $ARGUMENTS

1. Choose a short snake_case filename and an emoji icon. Create `app/pages/<name>.py` that
   starts with `ui.header(...)` and `df = ui.require_df()`, uses `core.data.schema`,
   `core.charts`, and `core.ui.kpis`. Follow `.claude/rules/streamlit.md`.
2. Register it in `app/streamlit_app.py` under the right section.
3. Put any non-trivial computation in `app/core/` with a unit test.
4. Run `make test` (the smoke test automatically covers the new page).
5. If the app is running, screenshot the page with Playwright MCP and fix visual issues.
6. Report what the page shows and how you verified it.
