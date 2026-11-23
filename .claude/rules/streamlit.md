---
paths:
  - "app/**/*.py"
---

# Streamlit rules

- New page: create `app/pages/<name>.py`, register it in `app/streamlit_app.py` with
  `st.Page("pages/<name>.py", title=..., icon=...)`. Do not call `st.set_page_config` in pages.
- Start every data page with `ui.header(title, subtitle)` and `df = ui.require_df()`.
- Use `core.data.schema(df)` for column types; never hardcode dataset column names in generic
  pages. Domain-specific pages (built after kickoff) may use real column names, but guard with
  `if col in df.columns`.
- Charts: use `core.charts` factories so colours and fonts stay consistent. `st.plotly_chart(fig, width="stretch")`.
- Expensive work: wrap pure functions in `@st.cache_data`; models/clients in `@st.cache_resource`.
  Store user results in `st.session_state`.
- Layout: `st.columns` for KPIs, `st.container(border=True)` for cards, `st.tabs` to hide depth.
  Keep the first screen of every page impressive without scrolling.
- Interactivity that reruns often: `@st.fragment` to avoid rerunning the whole page.
- Every widget inside a loop needs a unique `key=`.
- Error handling: wrap risky calls (`llm`, file reads, model training) and show `st.error` or
  `st.info`; never let an exception reach the UI during a demo.
- After changes: `make test`. For visual work, screenshot via Playwright MCP at http://localhost:8501.
