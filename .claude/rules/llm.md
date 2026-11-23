---
paths:
  - "app/core/llm.py"
  - "app/pages/ask_ai.py"
  - "evals/**"
---

# LLM feature rules

- All Claude calls go through `core.llm` (`stream_text`, `complete`, `structured`). They add
  server-side refusal fallbacks, response caching to `data/cache/`, and an offline fallback.
- Default model `claude-opus-5-5` (env `LLM_MODEL`), effort `low` for snappy demos (env
  `LLM_EFFORT`). Raise effort for heavy one-off analysis, not for chat.
- Structured output: define a pydantic model and call `llm.structured(system, prompt, Model)`.
  Don't parse JSON out of free text.
- Ground the model: pass `data.llm_context(df)` or computed numbers; tell it to say when the
  data can't answer. Never let it invent statistics shown to judges.
- Demo safety: before the demo, click through every AI interaction once with a key so answers
  are cached, then commit `data/cache/`. `DEMO_MODE=1` forces cache replay.
- Every prompt change: run `make eval` and compare the score with the last run in `evals/results/`.
