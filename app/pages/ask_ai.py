"""Claude-powered insights: one-click structured insight cards + chat with your data."""

from typing import Literal

import streamlit as st
from pydantic import BaseModel, Field

from core import data, llm, ui

ui.header(
    "Ask AI", "Claude reads a statistical profile of the whole dataset, not just the first rows."
)
df = ui.require_df()
label = st.session_state.get("df_label", "dataset")
context = data.llm_context(df)

SYSTEM = (
    "You are a sharp data analyst helping a hackathon team. You are given a statistical profile "
    "and a random sample of a dataset. Ground every claim in the numbers provided; if the profile "
    "cannot answer a question, say exactly what extra computation would be needed. Be concise, "
    "use markdown, and lead with the answer."
)


class Insight(BaseModel):
    title: str = Field(description="Headline of at most 8 words")
    finding: str = Field(
        description="One or two sentences citing specific numbers from the profile"
    )
    action: str = Field(description="A concrete recommendation for the target user")
    basis: Literal["computed from profile", "inferred"] = Field(
        description="'computed from profile' only if the numbers appear in the profile; otherwise 'inferred'"
    )


class Insights(BaseModel):
    insights: list[Insight] = Field(description="Exactly 3 insights, most surprising first")


# ── Insight cards ─────────────────────────────────────────────────────────
domain = st.text_input(
    "What is this data about, and who is the user?",
    placeholder="e.g. online retail orders, for a category manager deciding where to cut returns",
)
if st.button("✨ Generate 3 insights", type="primary"):
    prompt = f"Dataset: {label}\nContext from the team: {domain or 'not given'}\n\n{context}"
    try:
        with st.spinner("Claude is analysing the dataset…"):
            st.session_state["insights"] = llm.structured(SYSTEM, prompt, Insights)
    except llm.LLMUnavailable as exc:
        st.info(str(exc))

if res := st.session_state.get("insights"):
    for col, ins in zip(st.columns(len(res.insights)), res.insights, strict=False):
        with col.container(border=True):
            st.markdown(f"**{ins.title}**")
            st.write(ins.finding)
            st.caption(f"➡️ {ins.action}")
            st.caption(
                "✅ computed from data"
                if ins.basis == "computed from profile"
                else "⚠️ inferred, verify before quoting"
            )

# ── Chat ──────────────────────────────────────────────────────────────────
st.divider()
st.subheader("💬 Chat with your data")
history = st.session_state.setdefault("chat", [])
for msg in history:
    st.chat_message(msg["role"]).markdown(msg["content"])

examples = [
    "What are the three biggest patterns here?",
    "Which segment is underperforming and why?",
    "What should we predict, and with which features?",
]
clicked = None
if not history:
    for col, ex in zip(st.columns(3), examples, strict=False):
        if col.button(ex, width="stretch"):
            clicked = ex

question = st.chat_input("Ask a question about the data") or clicked
if question:
    history.append({"role": "user", "content": question})
    st.chat_message("user").markdown(question)
    # The data profile rides along in the first user turn only, to keep later turns cheap.
    convo = [
        {
            "role": "user",
            "content": f"Dataset: {label}\n\n{context}\n\nQuestion: {history[0]['content']}",
        }
    ] + history[1:]
    with st.chat_message("assistant"):
        answer = st.write_stream(llm.stream_text(SYSTEM, convo))
    history.append(
        {"role": "assistant", "content": answer if isinstance(answer, str) else str(answer)}
    )

if history and st.button("Clear chat"):
    st.session_state["chat"] = []
    st.rerun()
