# 24-hour playbook

The plan the whole team follows. Times are relative to the start (H0). Adjust once the real
schedule is known, but **keep the checkpoints and the feature freeze**.

## Before the event: rules and a clean repo (read this first)
Hackathon rules on AI and pre-built code vary, and some events disqualify teams over them:
- Most (MLH, Devfolio, many college events) **allow AI tools** but require you to **disclose** them.
  Some ban AI assistants outright (seen at an IIT Bhubaneswar ML hackathon) or limit them to debugging.
- Many allow generic starter kits and libraries but **forbid code from a previous project**, and
  check that the **first commit is after the start**. Rewriting git history doesn't fool them.
- Some judges now run AI agents over your repo to check every claim in your README against the code.

So:
1. **Ask the organisers in writing** before the event: "We use a public, generic, open-source starter
   template (HackathonOS) and Claude Code. Is that allowed?" Keep the reply.
2. **Never compete from this template repo.** At the start, run `make new-event NAME=<project>`:
   a fresh repo with one labelled "import template" commit, without the example problem statement.
3. **Disclose** Claude Code and the template in the README (`docs/README_TEMPLATE.md` has the section).
4. **Everyone must be able to explain the core code** without Claude. Do a 10-minute walkthrough
   drill at H18; judges ask, and "the AI wrote it" loses points.

## Roles (4–6 people)
| Role | Owns | Claude helpers |
|---|---|---|
| **Captain / PM** | scope, `HACKATHON.md`, pitch, QA, the clock | `/kickoff`, `/judge`, `pitch-writer` |
| **Data** (1–2) | finding, cleaning, joining data; `scripts/`, `data/` | `data-scout`, `data-wrangler`, `/find-data` |
| **ML / engine** (1) | scoring logic, models, evals; `app/core/<engine>.py` | `ml-engineer`, `make eval` |
| **App** (1–2) | pages, charts, polish; `app/pages/` | `/add-page`, `/spec`, `demo-tester` |

Every person runs their own Claude Code session in their own lane (`/lanes`), so no two
sessions edit the same files.

## Timeline
| Hours | Goal | Exit criterion |
|---|---|---|
| **H0–1** | `/kickoff`: decode the problem, pick ONE user + ONE wow moment, fill `HACKATHON.md` | Brief agreed by everyone |
| **H1–2** | `make preflight` on every laptop; `/deploy` the template; `/lanes`; data scouting starts | Template live on a public URL |
| **H2–8** | Build the thinnest end-to-end slice on real data: data → engine → page | One user journey works, even if ugly |
| **H8** ⛳ | **Checkpoint 1:** merge lanes, `/ship`, `/judge` | Scope cut decided |
| **H8–14** | Depth: the engine's quality, explainability, the wow-moment visual | Wow moment demoable |
| **H14** ⛳ | **Checkpoint 2:** merge, `/judge`, start `/pitch` | Slides outline exists |
| **H14–18** | Sleep in shifts (≥2 awake). Awake: polish, edge cases, cache AI answers | Nothing new is half-built |
| **H18** 🧊 | **FEATURE FREEZE.** Only fixes that make the demo script better | `/demo-check` passes |
| **H18–21** | Polish copy, empty/error states, README, screenshots | Judges' README complete |
| **H21–22** | Record the 2-minute backup video; final `/deploy`; test on a phone | Video + live URL work |
| **H22–24** | Rehearse the pitch 3× with a timer; Q&A drill; `/submit` | Submitted with 30 min to spare |

## Non-negotiable rules
1. **`main` is always demoable.** Merge only with `make test` green.
2. **Vertical slices before depth.** Nothing is "done" until a user can see it in the app.
3. **20-minute rule.** Stuck for 20 minutes means ask a teammate or Claude with full context, or cut it.
4. **Scope is set by the Captain.** New ideas go into `HACKATHON.md` → Stretch, not into code.
5. **Commit hourly**, push at every checkpoint, and `/handoff` before sleeping.
6. **No new features after H18.** Polish wins more points than a half-working feature.
7. **The demo is a product.** Script it, test it (`/demo-check`), have offline fallbacks.

## Using Claude well under time pressure
- Start a session with a precise goal and acceptance checks (`/spec`), not "build the app".
- Fan out: ask Claude to run independent subagents in parallel (e.g. scout data + draft the page).
- Use plan mode (Shift+Tab) for anything touching more than 3 files.
- Escape early when Claude heads the wrong way; `/rewind` (Esc Esc) to undo its edits.
- `/compact` or `/clear` + `/handoff` when context gets long; `STATUS.md` carries the state.
- Ask for verification explicitly: "run the tests and screenshot the page".

## What winners did (from Anthropic and other hackathon write-ups)
- Wrote a plan or PRD with tickets **before** coding, then split the tickets across parallel sessions.
- Gave each Claude session its own area (files or folders) to keep contexts clean and avoid merge fights.
- Built verification in: tests, a small eval set, verifier agents checking results against real data.
- Picked a real user's pain with a before/after number ("weeks to five hours").
- Reserved far more time for the demo and video than they expected to need.

## Demo-day safety kit
- [ ] `make claims` green: every number the presenter says is reproducible
- [ ] Every AI interaction clicked once with a key, so `data/cache/` is filled and committed
- [ ] `DEMO_MODE=1 make run` tested (cached answers only, no network)
- [ ] Backup screen recording (2 min) on two laptops + phone
- [ ] Deployed URL opened 30 min before judging (wakes the app)
- [ ] Local `make run` open in another tab as fallback
- [ ] Phone hotspot ready; laptop charged; display adapter (HDMI/USB-C) tested
- [ ] App checked with Wi-Fi off (fonts fall back, cached AI answers replay)
- [ ] Browser zoom at 125%, notifications off, bookmarks bar hidden
