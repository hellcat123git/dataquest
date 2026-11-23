"""App entry point. Run: `uv run streamlit run app/streamlit_app.py`

Pages are registered here with st.navigation. To add a page: create app/pages/<name>.py and
add one st.Page(...) line below (or ask Claude: `/add-page <description>`).
"""

import streamlit as st

from core import config, ui

st.set_page_config(page_title=config.PROJECT_NAME, page_icon=config.PAGE_ICON, layout="wide")
ui.inject_css()

pages = {
    "Overview": [
        st.Page("pages/home.py", title="Home", icon="🏠", default=True),
        st.Page("pages/explore.py", title="Explore", icon="📊"),
    ],
    "Intelligence": [],
}
if config.ENABLE_MODEL_PAGE:
    pages["Intelligence"].append(st.Page("pages/model.py", title="Predict", icon="🔮"))
if config.ENABLE_AI_PAGE:
    pages["Intelligence"].append(st.Page("pages/ask_ai.py", title="Ask AI", icon="✨"))

nav = st.navigation({k: v for k, v in pages.items() if v})
ui.sidebar()
nav.run()
ui.footer()
