"""Unit tests for the reusable core: data typing, cleaning, ML, LLM offline behaviour."""

import numpy as np
import pandas as pd
import pytest

from core import data, llm, ml


@pytest.fixture
def df():
    rng = np.random.default_rng(0)
    n = 200
    out = pd.DataFrame(
        {
            "id": range(n),
            "date": pd.date_range("2024-01-01", periods=n, freq="D").astype(str),
            "region": rng.choice(["North", "South", "East"], n),
            "x": rng.normal(size=n),
            "noise": rng.normal(size=n),
        }
    )
    out["y"] = 3 * out["x"] + rng.normal(scale=0.3, size=n)
    out["label"] = np.where(out["x"] > 0, "high", "low")
    return out


def test_prepare_parses_dates(df):
    prepared = data.prepare(df)
    assert pd.api.types.is_datetime64_any_dtype(prepared["date"])


def test_schema_classifies_columns(df):
    sc = data.schema(data.prepare(df))
    assert "id" in sc.ids
    assert "region" in sc.categorical
    assert {"x", "y"} <= set(sc.numeric)
    assert "date" in sc.datetime


def test_quick_clean_fills_and_dedupes(df):
    dirty = pd.concat([df, df.head(5)])
    dirty.loc[dirty.index[:3], "x"] = np.nan
    cleaned, log = data.quick_clean(dirty)
    assert cleaned.duplicated().sum() == 0
    assert cleaned["x"].isna().sum() == 0
    assert log


def test_llm_context_is_compact(df):
    ctx = data.llm_context(data.prepare(df))
    assert "Rows: 200" in ctx and len(ctx) < 20_000


def test_regression_beats_baseline(df):
    res = ml.train(data.prepare(df), "y", ["x", "region", "noise"])
    assert res.task == "regression"
    assert res.metrics["r2"] > 0.8 > res.baseline["r2"]
    assert res.importance.iloc[0]["feature"] == "x"


def test_classification_and_what_if(df):
    res = ml.train(data.prepare(df), "label", ["x", "region"])
    assert res.task == "classification"
    pred, proba = ml.predict_one(res, {"x": 2.5, "region": "North"})
    assert pred == "high" and proba is not None


def test_llm_offline_never_raises_in_stream(monkeypatch, tmp_path):
    monkeypatch.setattr(llm.config, "ANTHROPIC_API_KEY", None)
    monkeypatch.setattr(llm.config, "CACHE_DIR", tmp_path)
    text = "".join(llm.stream_text("sys", [{"role": "user", "content": "hi"}]))
    assert "Offline mode" in text


def test_llm_replays_cache(monkeypatch, tmp_path):
    monkeypatch.setattr(llm.config, "ANTHROPIC_API_KEY", None)
    monkeypatch.setattr(llm.config, "CACHE_DIR", tmp_path)
    msgs = [{"role": "user", "content": "q"}]
    llm._cache_put(llm._messages_key("sys", msgs), "cached answer")
    assert "".join(llm.stream_text("sys", msgs)) == "cached answer"


class _FakeStream:
    def __init__(self, chunks):
        self.text_stream = iter(chunks)

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def get_final_message(self):
        return type("M", (), {"stop_reason": "end_turn"})()


class _FakeClient:
    """Mimics the parts of anthropic.Anthropic that core.llm uses."""

    def __init__(self):
        self.calls = []
        outer = self

        class Messages:
            def stream(self, **kw):
                outer.calls.append(kw)
                return _FakeStream(["Hel", "lo"])

            def parse(self, **kw):
                outer.calls.append(kw)
                model = kw["output_format"]
                return type(
                    "R", (), {"stop_reason": "end_turn", "parsed_output": model(answer="42")}
                )()

        self.beta = type("B", (), {"messages": Messages()})()


def test_llm_live_path_streams_and_caches(monkeypatch, tmp_path):
    fake = _FakeClient()
    monkeypatch.setattr(llm.config, "ANTHROPIC_API_KEY", "test-key")
    monkeypatch.setattr(llm.config, "CACHE_DIR", tmp_path)
    monkeypatch.setattr(llm, "_client", lambda: fake)
    msgs = [{"role": "user", "content": "hi"}]
    assert "".join(llm.stream_text("sys", msgs)) == "Hello"
    call = fake.calls[0]
    assert call["fallbacks"] == "default" and llm.FALLBACK_BETA in call["betas"]
    # Now go offline: the same question replays from cache.
    monkeypatch.setattr(llm.config, "ANTHROPIC_API_KEY", None)
    assert "".join(llm.stream_text("sys", msgs)) == "Hello"


def test_llm_structured_live_and_cached(monkeypatch, tmp_path):
    from pydantic import BaseModel

    class Out(BaseModel):
        answer: str

    fake = _FakeClient()
    monkeypatch.setattr(llm.config, "ANTHROPIC_API_KEY", "test-key")
    monkeypatch.setattr(llm.config, "CACHE_DIR", tmp_path)
    monkeypatch.setattr(llm, "_client", lambda: fake)
    assert llm.structured("sys", "q", Out).answer == "42"
    monkeypatch.setattr(llm.config, "ANTHROPIC_API_KEY", None)
    assert llm.structured("sys", "q", Out).answer == "42"
    with pytest.raises(llm.LLMUnavailable):
        llm.structured("sys", "different question", Out)


def test_claims_audit_passes():
    """Every number in evals/claims.json must still be reproducible from the data."""
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
    import claims

    failed = [r for r in claims.check() if not r["ok"]]
    assert not failed, failed
