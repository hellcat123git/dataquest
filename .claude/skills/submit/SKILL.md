---
name: submit
description: Final pre-submission sweep using docs/SUBMISSION.md (README, screenshots, video, deployed link, clean repo, secrets scan). Use in the last 2 hours.
disable-model-invocation: true
---

# Submit

Go through `docs/SUBMISSION.md` item by item. For each, verify it yourself where possible
(run commands, open files, fetch URLs) and mark ✅ / ❌ with evidence. Specifically:

- `make claims` passes: every number in the README, deck and demo script has a verified entry.
- README has an **AI & tools disclosure** section (Claude Code, starter template link) if the
  rules require it (check `HACKATHON.md` → Rules).
- `make test` passes on a clean checkout: `git stash -u && make test && git stash pop`.
- No secrets in git history: `git log -p | grep -iE "sk-ant-|api[_-]?key\s*=\s*['\"][A-Za-z0-9]" | head`.
- README has: problem, solution, screenshots, demo video link, deployed link, how to run,
  architecture, data sources with links, team.
- Deployed URL loads (Playwright screenshot).
- `HACKATHON.md` placeholders are gone; template-only text is removed from the app.

List remaining ❌ items with time estimates, fix what the user approves, then `/ship final submission`.
