"""Claims audit: every number we show judges must be reproducible from the data.

Each entry in evals/claims.json is a claim from the app, deck or README, plus a pandas
expression that recomputes it. `make claims` re-runs them all and fails if any drifted.
Judges (and AI judging tools) check claims against code. This keeps the pitch honest.

Add a claim whenever a number goes into the pitch, README or demo script.
Expression namespace: df (prepared dataframe), pd, np.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "app"))

from core import data  # noqa: E402


def _close(actual, expected, tol: float) -> bool:
    if isinstance(expected, dict):
        return isinstance(actual, dict) and all(
            k in actual and _close(actual[k], v, tol) for k, v in expected.items()
        )
    if isinstance(expected, (int, float)) and not isinstance(expected, bool):
        return abs(float(actual) - float(expected)) <= tol
    return actual == expected


def check(path: Path = ROOT / "evals" / "claims.json") -> list[dict]:
    claims = json.loads(path.read_text())
    frames: dict[str, pd.DataFrame] = {}
    results = []
    for c in claims:
        ds = c["dataset"]
        if ds not in frames:
            frames[ds] = data.prepare(data.read_any(str(ROOT / ds)))
        try:
            actual = eval(c["expr"], {"df": frames[ds], "pd": pd, "np": np})  # noqa: S307 (team-authored)
            if isinstance(actual, (np.generic,)):
                actual = actual.item()
            ok = _close(actual, c["expected"], c.get("tolerance", 0))
        except Exception as exc:  # a broken claim is a failed claim
            actual, ok = f"error: {exc}", False
        results.append(
            {
                "id": c["id"],
                "claim": c["claim"],
                "ok": ok,
                "actual": actual,
                "expected": c["expected"],
            }
        )
    return results


def main() -> int:
    results = check()
    for r in results:
        mark = "✅" if r["ok"] else "❌"
        extra = "" if r["ok"] else f"  (expected {r['expected']}, got {r['actual']})"
        print(f"{mark} {r['id']}: {r['claim']}{extra}")
    bad = [r for r in results if not r["ok"]]
    print(f"\n{len(results) - len(bad)}/{len(results)} claims verified")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
