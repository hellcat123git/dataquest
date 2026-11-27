---
name: demo-check
description: Rehearses the live demo end to end in a browser (online and offline LLM modes) and lists everything that could break on stage. Use before each checkpoint and 3+ times in the final 6 hours.
disable-model-invocation: true
---

# Demo check

1. Run `make test` and `make claims`; stop on failure. Every number the presenter says must be a verified claim.
2. Start the app in the background (`make run`) if not running; wait for health ok.
3. Delegate to the `demo-tester` subagent with the demo script from `HACKATHON.md`.
4. Present its step table. For each failure propose a fix sized in minutes. Fix the critical
   ones now if the user agrees.
5. Confirm demo-day safety: `data/cache/` has answers for every AI step (committed), a backup
   screen recording exists (ask), and the deployed URL loads (if deployed).
