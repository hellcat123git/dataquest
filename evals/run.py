"""Ground-truth eval for the "chat with your data" feature.

Each line in evals/cases.jsonl is a question about the dataset plus strings the answer must
contain (`must_include_any` / `must_include_all`, case-insensitive). The score is saved to
evals/results/ so you can see whether a prompt or context change helped.

Run: make eval   (needs ANTHROPIC_API_KEY; ~6 short calls)
Options: --dataset path/to/file.csv  --cases evals/other_cases.jsonl
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "app"))

from core import config, data, llm  # noqa: E402

SYSTEM = (
    "You are a precise data analyst. Answer using only the dataset profile provided. "
    "If the data cannot answer the question, say so explicitly. Be concise."
)


def passes(answer: str, case: dict) -> bool:
    a = answer.lower()
    any_ok = (
        any(s.lower() in a for s in case.get("must_include_any", [""]))
        if "must_include_any" in case
        else True
    )
    all_ok = all(s.lower() in a for s in case.get("must_include_all", []))
    return any_ok and all_ok


def main() -> int:
    ap = argparse.ArgumentParser()
    found = data.available_datasets()
    ap.add_argument("--dataset", default=str(next(iter(found.values()))) if found else None)
    ap.add_argument("--cases", default=str(ROOT / "evals" / "cases.jsonl"))
    args = ap.parse_args()

    if not args.dataset:
        print("Skipping eval: no dataset found (add one to data/demo/ or data/clean/).")
        return 0
    if not llm.available():
        print("Skipping eval: set ANTHROPIC_API_KEY (and unset DEMO_MODE) to run it.")
        return 0

    df = data.prepare(data.read_any(args.dataset))
    context = data.llm_context(df)
    cases = [json.loads(line) for line in Path(args.cases).read_text().splitlines() if line.strip()]
    if not cases:
        print("No eval cases yet: add questions with expected answers to evals/cases.jsonl.")
        return 0

    rows, t0 = [], time.time()
    for case in cases:
        answer = llm.complete(SYSTEM, f"{context}\n\nQuestion: {case['question']}", max_tokens=1500)
        ok = passes(answer, case)
        rows.append({"id": case["id"], "pass": ok, "answer": answer})
        print(
            f"{'✅' if ok else '❌'} {case['id']}: {answer.strip().splitlines()[0][:100] if answer.strip() else ''}"
        )

    score = sum(r["pass"] for r in rows) / len(rows)
    out = ROOT / "evals" / "results" / f"{time.strftime('%Y%m%d-%H%M%S')}.json"
    out.write_text(
        json.dumps(
            {
                "model": config.CLAUDE_MODEL,
                "effort": config.CLAUDE_EFFORT,
                "score": score,
                "cases": rows,
            },
            indent=2,
        )
    )
    print(
        f"\nScore: {score:.0%} ({sum(r['pass'] for r in rows)}/{len(rows)}) in {time.time() - t0:.0f}s → {out.relative_to(ROOT)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
