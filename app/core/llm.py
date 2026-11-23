"""Claude integration with a demo-safe offline fallback.

Three entry points:
    stream_text(system, messages)  -> iterator of text chunks (use with st.write_stream)
    complete(system, prompt)       -> full string
    structured(system, prompt, Model) -> validated pydantic instance (JSON output)

Every successful response is cached to data/cache/. If the API key is missing, the network
dies on stage, or DEMO_MODE=1 is set, the cached answer is replayed instead. Run the demo
script once with a key and the whole demo works offline afterwards.
"""

from __future__ import annotations

import hashlib
import json
import os
from collections.abc import Iterator
from typing import TypeVar

from pydantic import BaseModel

from core import config

T = TypeVar("T", bound=BaseModel)

FALLBACK_BETA = "server-side-fallback-2026-07-01"
OFFLINE_NOTE = (
    "_Offline mode: no `ANTHROPIC_API_KEY` set and no cached answer for this exact question. "
    "Add a key to `.env` (or Streamlit secrets) to enable live AI answers._"
)


class LLMUnavailable(RuntimeError):
    pass


# ── Status ────────────────────────────────────────────────────────────────
def demo_mode() -> bool:
    return os.getenv("DEMO_MODE", "0") == "1"


def available() -> bool:
    return bool(config.ANTHROPIC_API_KEY) and not demo_mode()


def status() -> str:
    if demo_mode():
        return "Demo mode: replaying cached answers"
    if available():
        return f"Live · {config.CLAUDE_MODEL}"
    return "Offline: cached answers only"


# ── Cache ─────────────────────────────────────────────────────────────────
def _key(*parts: str) -> str:
    return hashlib.sha256("\x1f".join(parts).encode()).hexdigest()[:24]


def _cache_get(key: str) -> str | None:
    path = config.CACHE_DIR / f"{key}.json"
    if path.exists():
        return json.loads(path.read_text())["text"]
    return None


def _cache_put(key: str, text: str) -> None:
    config.CACHE_DIR.mkdir(parents=True, exist_ok=True)
    (config.CACHE_DIR / f"{key}.json").write_text(json.dumps({"text": text}, ensure_ascii=False))


# ── Client ────────────────────────────────────────────────────────────────
def _client():
    import anthropic

    return anthropic.Anthropic(api_key=config.ANTHROPIC_API_KEY, timeout=60.0, max_retries=2)


def _common() -> dict:
    # Server-side fallbacks re-run a request on another model if a safety classifier
    # declines it, so a false-positive refusal never blanks the demo.
    return dict(
        model=config.CLAUDE_MODEL,
        betas=[FALLBACK_BETA],
        fallbacks="default",
        output_config={"effort": config.CLAUDE_EFFORT},
    )


def _messages_key(system: str, messages: list[dict]) -> str:
    return _key(config.CLAUDE_MODEL, system, json.dumps(messages, sort_keys=True, default=str))


# ── Public API ────────────────────────────────────────────────────────────
def stream_text(system: str, messages: list[dict], max_tokens: int = 4000) -> Iterator[str]:
    """Yield the answer in chunks. Falls back to the cache, then to an offline note."""
    key = _messages_key(system, messages)
    if not available():
        yield _cache_get(key) or OFFLINE_NOTE
        return
    chunks: list[str] = []
    try:
        with _client().beta.messages.stream(
            max_tokens=max_tokens, system=system, messages=messages, **_common()
        ) as stream:
            for text in stream.text_stream:
                chunks.append(text)
                yield text
            final = stream.get_final_message()
        if final.stop_reason == "refusal":
            yield "\n\n_The model declined to answer this one. Try rephrasing._"
            return
        _cache_put(key, "".join(chunks))
    except Exception as exc:  # network / auth / rate limit: never crash the demo
        cached = _cache_get(key)
        if cached and not chunks:
            yield cached
        else:
            yield f"\n\n_AI request failed ({type(exc).__name__}). Showing cached or partial output._"


def complete(system: str, prompt: str, max_tokens: int = 4000) -> str:
    return "".join(stream_text(system, [{"role": "user", "content": prompt}], max_tokens))


def structured(system: str, prompt: str, model: type[T], max_tokens: int = 8000) -> T:
    """Return a validated pydantic object. Raises LLMUnavailable if offline with no cache."""
    key = _key(
        config.CLAUDE_MODEL, system, prompt, json.dumps(model.model_json_schema(), sort_keys=True)
    )
    if available():
        try:
            response = _client().beta.messages.parse(
                max_tokens=max_tokens,
                system=system,
                messages=[{"role": "user", "content": prompt}],
                output_format=model,
                **_common(),
            )
            if response.stop_reason != "refusal" and response.parsed_output is not None:
                parsed = response.parsed_output
                _cache_put(key, parsed.model_dump_json())
                return parsed
        except Exception:
            pass
    cached = _cache_get(key)
    if cached:
        return model.model_validate_json(cached)
    raise LLMUnavailable(OFFLINE_NOTE)
