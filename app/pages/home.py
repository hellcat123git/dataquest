"""Landing page: the problem, the user, the one-line value proposition, and a data health check.

Rewrite the HERO text at kickoff. Judges read this page first.
"""

import streamlit as st

from core import config, data, ui

ui.header(config.PROJECT_NAME, config.TAGLINE)

c1, c2, c3 = st.columns(3)
c1.markdown("#### 🎯 Problem\nReplace with the one-sentence problem from `HACKATHON.md`.")
c2.markdown("#### 👤 User\nWho uses this, and what decision does it help them make?")
c3.markdown("#### 💡 Insight\nThe single most surprising finding in the data.")

df = ui.require_df()
sc = data.schema(df)

st.divider()
st.subheader("Dataset health")
missing = df.isna().mean().mean() * 100
ui.kpis(
    [
        ("Rows", f"{len(df):,}"),
        ("Columns", str(len(df.columns))),
        ("Missing cells", f"{missing:.1f}%"),
        ("Duplicates", f"{int(df.duplicated().sum()):,}"),
    ]
)

left, right = st.columns([3, 2])
with left:
    st.dataframe(df.head(50), width="stretch", height=320)
with right:
    st.dataframe(data.profile(df), width="stretch", height=320, hide_index=True)

with st.expander("Detected column types"):
    st.json({k: v for k, v in vars(sc).items() if v})

if st.button("🧹 Quick clean (drop duplicates, fill gaps)"):
    cleaned, log = data.quick_clean(df)
    data.set_df(cleaned, f"{st.session_state.get('df_label', 'data')} (cleaned)")
    for line in log:
        st.write("•", line)
    st.success("Cleaned dataset is now active on every page.")
