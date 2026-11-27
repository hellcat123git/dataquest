"""Predictive model: pick a target, train in one click, explain drivers, run what-if scenarios."""

import pandas as pd
import streamlit as st

from core import charts, data, ml, ui

ui.header("Predict", "Train a model on any column and explain what drives it.")
df = ui.require_df()
sc = data.schema(df)

targets = sc.numeric + sc.categorical
if not targets:
    st.info("No numeric or categorical columns to predict.")
    st.stop()

c1, c2 = st.columns([1, 2])
target = c1.selectbox("What do you want to predict?", targets, index=len(targets) - 1)
features = c2.multiselect(
    "Using these columns",
    ml.candidate_features(df, target),
    default=ml.candidate_features(df, target),
)

if st.button("🚀 Train model", type="primary", disabled=not features):
    with st.spinner("Training…"):
        try:
            st.session_state["model"] = ml.train(df, target, features)
        except ValueError as exc:
            st.error(str(exc))

result: ml.ModelResult | None = st.session_state.get("model")
if result is None or result.target != target:
    st.caption("Pick a target and click **Train model**.")
    st.stop()

st.success(f"**{result.task.title()}** · {result.headline}")
m = result.metrics
if result.task == "classification":
    ui.kpis(
        [
            (
                "Balanced accuracy",
                f"{m['balanced_accuracy']:.1%}",
                f"{m['balanced_accuracy'] - result.baseline['balanced_accuracy']:+.1%} vs baseline",
            ),
            ("Plain accuracy", f"{m['accuracy']:.1%}"),
            ("Train rows", f"{result.n_train:,}"),
            ("Test rows", f"{result.n_test:,}"),
        ]
    )
else:
    ui.kpis(
        [
            ("R²", f"{m['r2']:.2f}"),
            (
                "MAE",
                ui.fmt(m["mae"]),
                f"{(result.baseline['mae'] - m['mae']) / max(result.baseline['mae'], 1e-9):.0%} better than baseline",
            ),
            ("Train rows", f"{result.n_train:,}"),
            ("Test rows", f"{result.n_test:,}"),
        ]
    )

top = result.importance.head(10)
st.plotly_chart(
    charts.importance(top["feature"].tolist(), top["importance"].tolist()), width="stretch"
)

# ── What-if ───────────────────────────────────────────────────────────────
st.subheader("What-if scenario")
st.caption("Change the inputs and see the prediction update.")
row = {}
cols = st.columns(3)
for i, f in enumerate(result.features):
    s = df[f]
    with cols[i % 3]:
        if pd.api.types.is_datetime64_any_dtype(s):
            row[f] = pd.Timestamp(st.date_input(f, s.max()))
        elif pd.api.types.is_numeric_dtype(s) and not pd.api.types.is_bool_dtype(s):
            lo, hi, med = float(s.min()), float(s.max()), float(s.median())
            row[f] = st.slider(f, lo, hi, med) if lo < hi else lo
        else:
            opts = s.dropna().astype(str).value_counts().index.tolist()[:50]
            row[f] = st.selectbox(f, opts, key=f"wi_{f}")

pred, proba = ml.predict_one(result, row)
if proba:
    best = max(proba, key=proba.get)
    st.metric(f"Predicted {target}", str(pred), f"{proba[best]:.0%} confidence")
    st.bar_chart(pd.Series(proba, name="probability"))
else:
    st.metric(f"Predicted {target}", ui.fmt(float(pred)))
