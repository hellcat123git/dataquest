"""Branded Plotly chart factories. One palette, one template, consistent everywhere.

Change BRAND / PALETTE once and every chart in the app follows.
"""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio

BRAND = "#0E7C7B"
# Categorical palette, ordered for contrast between neighbours. Keep in sync with
# chartCategoricalColors in .streamlit/config.toml. Rebrand both at /kickoff (see .claude/rules/design.md).
PALETTE = ["#0E7C7B", "#F2A541", "#3D5A80", "#E4572E", "#6A994E", "#8E6C8A", "#2BA3C9", "#B5651D"]
SEQUENTIAL = "Viridis"
DIVERGING = "RdBu_r"

pio.templates["hackathon"] = go.layout.Template(
    layout=dict(
        font=dict(family="Inter, system-ui, sans-serif", size=13),
        colorway=PALETTE,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=50, b=10),
        title=dict(x=0, xanchor="left", font=dict(size=16)),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0, title=None),
        xaxis=dict(showgrid=False, zeroline=False),
        yaxis=dict(gridcolor="rgba(128,128,128,0.15)", zeroline=False),
        hoverlabel=dict(font_size=12),
    )
)
pio.templates.default = "plotly+hackathon"


def _label(col: str | None) -> str:
    return (col or "").replace("_", " ").strip().title()


def line(df: pd.DataFrame, x: str, y: str, color: str | None = None, title: str = "") -> go.Figure:
    fig = px.line(df, x=x, y=y, color=color, title=title, labels={x: _label(x), y: _label(y)})
    return fig.update_traces(line_width=2.5)


def bar(
    df: pd.DataFrame,
    x: str,
    y: str,
    color: str | None = None,
    title: str = "",
    horizontal: bool = False,
) -> go.Figure:
    if horizontal:
        return px.bar(
            df,
            x=y,
            y=x,
            color=color,
            title=title,
            orientation="h",
            labels={x: _label(x), y: _label(y)},
        )
    return px.bar(df, x=x, y=y, color=color, title=title, labels={x: _label(x), y: _label(y)})


def scatter(
    df: pd.DataFrame,
    x: str,
    y: str,
    color: str | None = None,
    title: str = "",
    trendline: bool = False,
) -> go.Figure:
    fig = px.scatter(
        df, x=x, y=y, color=color, title=title, opacity=0.7, labels={x: _label(x), y: _label(y)}
    )
    if trendline and pd.api.types.is_numeric_dtype(df[x]) and len(df) > 2:
        import numpy as np

        clean = df[[x, y]].dropna()
        m, b = np.polyfit(clean[x], clean[y], 1)
        xs = np.linspace(clean[x].min(), clean[x].max(), 50)
        fig.add_scatter(
            x=xs, y=m * xs + b, mode="lines", name="trend", line=dict(dash="dash", color="gray")
        )
    return fig


def histogram(df: pd.DataFrame, x: str, color: str | None = None, title: str = "") -> go.Figure:
    return px.histogram(
        df, x=x, color=color, title=title, nbins=40, marginal="box", labels={x: _label(x)}
    )


def box(df: pd.DataFrame, x: str, y: str, title: str = "") -> go.Figure:
    return px.box(df, x=x, y=y, title=title, labels={x: _label(x), y: _label(y)})


def donut(df: pd.DataFrame, names: str, values: str, title: str = "") -> go.Figure:
    return px.pie(df, names=names, values=values, title=title, hole=0.55)


def heatmap(df: pd.DataFrame, title: str = "Correlation matrix") -> go.Figure:
    corr = df.select_dtypes("number").corr().round(2)
    fig = px.imshow(
        corr,
        text_auto=True,
        color_continuous_scale=DIVERGING,
        zmin=-1,
        zmax=1,
        title=title,
        aspect="auto",
    )
    return fig.update_layout(coloraxis_showscale=False)


def importance(
    names: list[str], scores: list[float], title: str = "What drives the prediction"
) -> go.Figure:
    d = pd.DataFrame({"feature": names, "importance": scores}).sort_values("importance")
    fig = px.bar(d, x="importance", y="feature", orientation="h", title=title)
    return fig.update_traces(marker_color=BRAND)


def gauge(value: float, title: str, max_value: float = 100) -> go.Figure:
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,
            title={"text": title},
            gauge={"axis": {"range": [0, max_value]}, "bar": {"color": BRAND}},
        )
    )
    return fig.update_layout(height=250)
