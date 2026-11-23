---
name: judge
description: Runs a harsh mock-judging session against the rubric and returns scores plus the highest-leverage fixes. Use at hours 8, 14 and 20, and before submission.
disable-model-invocation: true
---

# Mock judging

1. If the app isn't running, start it in the background with `make run` and wait for
   `curl -s http://localhost:8501/_stcore/health` to return ok.
2. Delegate to the `judge` subagent. Pass it the current phase and hours remaining.
3. Present its scorecard, then convert the top fixes into a prioritised checklist in
   `STATUS.md` → Next up (only fixes that fit in the remaining time before feature freeze).
4. Ask the user which fixes to start, and offer to run them in parallel subagents.
