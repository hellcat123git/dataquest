"""Shared UI pieces: header, KPI row, dataset picker, empty states, footer."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from core import config, data, llm

CSS = """
<style>
.block-container {padding-top: 2rem; max-width: 1300px;}
[data-testid="stMetric"] {
  border: 1px solid rgba(128,128,128,.2); border-radius: 14px; padding: 14px 18px;
}
[data-testid="stMetricValue"] {font-weight: 700;}
.hero h1 {margin-bottom: 0;}
.hero p {opacity: .75; font-size: 1.1rem; margin-top: .25rem;}
.footer {opacity: .55; font-size: .8rem; text-align: center; margin-top: 3rem;}
</style>
"""


def inject_css() -> None:
    st.markdown(CSS, unsafe_allow_html=True)


def header(title: str, subtitle: str = "") -> None:
    st.markdown(
        f'<div class="hero"><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True
    )


def kpis(items: list[tuple[str, str] | tuple[str, str, str]]) -> None:
    """items: (label, value) or (label, value, delta)."""
    for col, item in zip(st.columns(len(items)), items, strict=False):
        col.metric(*item)


def fmt(x: float) -> str:
    if pd.isna(x):
        return "n/a"
    ax = abs(x)
    for div, suf in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if ax >= div:
            return f"{x / div:,.1f}{suf}"
    return f"{x:,.2f}" if ax < 100 else f"{x:,.0f}"


def require_df() -> pd.DataFrame:
    """Return the active dataframe or render an empty state and stop the page."""
    df = data.get_df()
    if df is None:
        st.info("👈 Pick or upload a dataset in the sidebar to get started.")
        st.stop()
    return df


def sidebar() -> None:
    with st.sidebar:
        st.markdown(f"### {config.PAGE_ICON} {config.PROJECT_NAME}")
        st.caption(config.TAGLINE)

        # Track the *source* the user picked separately from the active df, so in-app
        # transformations (e.g. Quick clean) are not overwritten on the next rerun.
        options = data.available_datasets()
        if options:
            choice = st.selectbox("Dataset", list(options), key="picked_dataset")
            if st.session_state.get("loaded_source") != f"disk:{choice}":
                data.set_df(data.load_path(str(options[choice])), choice)
                st.session_state["loaded_source"] = f"disk:{choice}"

        up = st.file_uploader("…or upload", type=[e.strip(".") for e in data.SUPPORTED])
        if (
            up is not None
            and st.session_state.get("loaded_source") != f"upload:{up.name}:{up.size}"
        ):
            try:
                data.set_df(data.prepare(data.read_any(up, up.name)), f"upload/{up.name}")
                st.session_state["loaded_source"] = f"upload:{up.name}:{up.size}"
            except Exception as exc:
                st.error(f"Could not read file: {exc}")

        df = data.get_df()
        if df is not None:
            st.caption(f"**{len(df):,}** rows × **{len(df.columns)}** columns")
        st.divider()
        st.caption(f"AI: {llm.status()}")
        st.caption(f"Built by **{config.TEAM_NAME}**")


def footer() -> None:
    st.markdown(
        f'<div class="footer">{config.PROJECT_NAME} · {config.TEAM_NAME}</div>',
        unsafe_allow_html=True,
    )
