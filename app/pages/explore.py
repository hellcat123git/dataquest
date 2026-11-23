"""Interactive exploration: filters, KPIs, trend, breakdown, relationships, distributions."""

import pandas as pd
import streamlit as st

from core import charts, data, ui

ui.header("Explore", "Slice the data and find the story.")
df = ui.require_df()
sc = data.schema(df)

# ── Filters ───────────────────────────────────────────────────────────────
with st.expander("🎛️ Filters", expanded=False):
    fcols = st.columns(3)
    view = df
    for i, col in enumerate(sc.categorical[:3]):
        opts = sorted(view[col].dropna().astype(str).unique())
        picked = fcols[i].multiselect(col, opts, key=f"f_{col}")
        if picked:
            view = view[view[col].astype(str).isin(picked)]
    if sc.datetime:
        dcol = sc.datetime[0]
        lo, hi = view[dcol].min(), view[dcol].max()
        if pd.notna(lo) and pd.notna(hi) and lo < hi:
            start, end = st.slider(
                dcol,
                lo.to_pydatetime(),
                hi.to_pydatetime(),
                (lo.to_pydatetime(), hi.to_pydatetime()),
            )
            view = view[(view[dcol] >= start) & (view[dcol] <= end)]

if view.empty:
    st.warning("No rows match these filters.")
    st.stop()

if not sc.numeric:
    st.info("No numeric columns found. Showing category counts only.")
    for col in sc.categorical[:4]:
        counts = view[col].value_counts().head(15).reset_index()
        counts.columns = [col, "count"]
        st.plotly_chart(charts.bar(counts, col, "count", title=f"Rows by {col}"), width="stretch")
    st.stop()

mc, ac = st.columns([3, 2])
metric = mc.selectbox("Primary metric", sc.numeric)
agg = ac.radio("Aggregate charts by", ["mean", "sum", "median", "count"], horizontal=True)

# ── KPIs ──────────────────────────────────────────────────────────────────
ui.kpis(
    [
        ("Rows in view", f"{len(view):,}", f"{len(view) / len(df):.0%} of total"),
        (f"Total {metric}", ui.fmt(view[metric].sum())),
        (f"Average {metric}", ui.fmt(view[metric].mean())),
        (f"Median {metric}", ui.fmt(view[metric].median())),
    ]
)

# ── Trend + breakdown ─────────────────────────────────────────────────────
left, right = st.columns([3, 2])
with left:
    if sc.datetime:
        dcol = sc.datetime[0]
        span_days = (view[dcol].max() - view[dcol].min()).days
        freq = "D" if span_days <= 90 else "W" if span_days <= 730 else "MS"
        split = st.selectbox("Split trend by", ["(none)"] + sc.categorical, key="trend_split")
        keys = [pd.Grouper(key=dcol, freq=freq)] + ([split] if split != "(none)" else [])
        trend = view.groupby(keys)[metric].agg(agg).reset_index()
        st.plotly_chart(
            charts.line(
                trend,
                dcol,
                metric,
                color=None if split == "(none)" else split,
                title=f"{agg.title()} {metric} over time",
            ),
            width="stretch",
        )
    elif sc.categorical:
        st.plotly_chart(
            charts.box(view, sc.categorical[0], metric, title=f"{metric} by {sc.categorical[0]}"),
            width="stretch",
        )
with right:
    if sc.categorical:
        by = st.selectbox("Break down by", sc.categorical, key="breakdown")
        g = view.groupby(by)[metric].agg(agg).sort_values(ascending=False).head(12).reset_index()
        st.plotly_chart(
            charts.bar(g, by, metric, title=f"{agg.title()} of {metric} by {by}", horizontal=True),
            width="stretch",
        )

# ── Relationships ─────────────────────────────────────────────────────────
st.subheader("Relationships")
if len(sc.numeric) >= 2:
    a, b = st.columns(2)
    with a:
        st.plotly_chart(charts.heatmap(view[sc.numeric]), width="stretch")
    with b:
        x = st.selectbox("X", sc.numeric, index=0, key="sx")
        y = st.selectbox("Y", sc.numeric, index=1, key="sy")
        color = st.selectbox("Colour", ["(none)"] + sc.categorical, key="sc")
        plot_df = view.sample(min(len(view), 3000), random_state=0)
        st.plotly_chart(
            charts.scatter(
                plot_df,
                x,
                y,
                color=None if color == "(none)" else color,
                title=f"{y} vs {x}",
                trendline=True,
            ),
            width="stretch",
        )

st.subheader("Distribution")
dist = st.selectbox("Column", sc.numeric, key="dist")
st.plotly_chart(charts.histogram(view, dist, title=f"Distribution of {dist}"), width="stretch")

st.download_button(
    "⬇️ Download filtered data (CSV)", view.to_csv(index=False), "filtered.csv", "text/csv"
)
