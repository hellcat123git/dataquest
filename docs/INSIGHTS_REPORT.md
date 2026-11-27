# HackathonOS insights report: how others do it

_November 2026. Four research agents ran in parallel: winners' write-ups, experienced Claude Code setups, Indian college hackathons, and competing "hackathon OS" kits. Several sites (LinkedIn, Devpost, Devfolio, some Substacks) blocked direct fetching. Claims marked **[excerpt]** come from search-result snippets, not full pages. **[unverified]** means a claim we could not confirm._

---

## 1. Executive summary

1. **Winners plan first, split work into isolated parallel sessions, and build verification in.** In every Anthropic hackathon winner write-up we read, the team wrote a spec or PRD before building. Most ran 2–6 Claude sessions with separate file ownership. They used tests, evals or adversarial "verifier" agents. Several said they'd reserve more time for the demo.
2. **Rules are the biggest hidden risk.** Most events allow AI with disclosure. Some ban AI assistants, some disqualify "pre-designed files", and many check that the repo's first commit is after the start. Devfolio, the main platform in India, now runs AI agents that check README claims against the code **[excerpt]**.
3. **Judges are tired of AI-generic projects.** They complain about the same ideas, the same purple look, polish without depth, and teams who can't explain their own code. They reward clear demos, honest claims and real data.
4. **Experienced Claude Code users keep instructions short and enforce rules with hooks.** Anthropic's current guidance: CLAUDE.md suggests, hooks enforce. Describe only what Claude can't infer. Give Claude a pass/fail check. Use subagents for isolation, not for "smarter answers".
5. **Competing hackathon kits are numerous but tiny.** Every one we found has ≤5★. They cover process only (no working app) and none is built for data or ML. HackathonOS's working, demo-safe data app with data-aware agents is a real gap in the market.

---

## 2. What winners actually did

| Event | Winner | What they did |
|---|---|---|
| Built with Opus 4.6 (1 week, 500 participants) | CrossBeam (solo lawyer) | Parallel subagents parse blueprints; Claude wrote the tests too. "I didn't write a single line of code." |
| Built with Opus 4.7 (5 days, teams ≤2) | Medkit (solo) | **4 separate Claude sessions** (voice, content, 3D, core) "to keep each context clean"; an agentic grader scores against clinical guidelines |
| | Wrench Board | Prototype first, then a spec per domain; **5–6 parallel agents** while debugging; pushed back when Claude said a feature wouldn't fit |
| | Maieutic | **2 days of design/spec before code** ("let the rest of the week move fast") |
| | MaestrIA | **"Eval first, features later"**: a 9-dimension eval over 12 real cases |
| Opus 4.8 Build Day (12 h, every winning team was a pair) | Tekton | **A PRD plus ~50 tickets before coding**, then parallel workflows and independent verifier subagents until all 20 tests passed |
| | Sim Francisco | Adversarial agents validated outputs against real Census and election data |

Sources: claude.com winner posts for Opus 4.6, 4.7 and 4.8. Other write-ups **[excerpt]**:
- A cyber-hackathon runner-up: "each Claude session owns a file/folder".
- A post-mortem blamed over-scaffolding for having no working demo.

**Pattern:**
- Spec before code.
- Isolated parallel sessions.
- Verification (tests, evals, verifiers).
- A domain pain point with a before/after number.
- Time reserved for the demo.

## 3. What judges say about AI-built projects **[excerpt]**

- "A strong project with a confusing demo loses to a simpler project the judges understand." (JetBrains × Codex judges)
- AI pushes projects "toward a mold" with the same ideas and the same look: default font, purple gradients, rounded cards (HackEurope 2026; dev.to).
- Polish without substance gets flagged. Candour about what the AI did scores well.
- Teams that couldn't explain AI-written code lost points.
- In India, a SIH winner: "A working ugly prototype beats a beautiful non-working presentation at every stage."

## 4. Rules on AI and pre-built code (critical)

| Rule source | AI tools | Pre-built code / templates | Enforcement |
|---|---|---|---|
| MLH standard rules | Allowed; be "honest and transparent" | No code from previous projects; libraries OK; open-sourcing pre-event work just to reuse it "is not allowed" | Undisclosed AI → disqualification **[excerpt]** |
| Devfolio (India) | Usually allowed | Starter kits/boilerplates explicitly allowed; repo checked for pre-event work | AI claim-checking agent + human review **[excerpt]** |
| Devpost | Varies by sponsor | "New or significantly updated" vs "new only" | Per event |
| VIT Chennai (Hack the Horizon) | Welcome | Work must be "original and created … during the event" **[excerpt]** | n/a |
| IIT Bhubaneswar ML Hackathon (Unstop) | **"No use of bots, AI assistants"** **[excerpt]** | No pre-existing code except libraries | n/a |
| SIH | No official GenAI rule found **[unverified]** | Some problem statements disqualify "pre-designed files" **[excerpt]** | Plagiarism → disqualification |
| Many events | n/a | First commit must be after the start; history rewrites detected **[excerpt]** | Git history checks |

**What this means for you:** generic tooling (config, agents, Makefile, chart and LLM wrappers) is a "starter kit" at most events. Anything that looks like a pre-built project is the risk: domain pages, data that matches the problem, a past problem statement, or a long pre-event history. Only the organisers can confirm what their event allows.

## 5. What experienced Claude Code users configure

From Anthropic's current [best practices](https://code.claude.com/docs/en/best-practices) and community setups:
- **Hooks enforce, CLAUDE.md suggests.** If a rule keeps getting missed, turn it into a hook. If a hook only encodes a preference, delete it.
- **Only write what Claude can't find by reading the repo.** Keep CLAUDE.md under 200 lines. Drop file-layout descriptions, ALL-CAPS emphasis and "think harder" lines.
- **Give Claude a pass/fail check** (a test, `/goal`, or a Stop hook) and ask for evidence.
- **Interview first, then build in a fresh session.**
- **Subagents** are for parallelism, noisy output, fresh-eyes review and restricted tools. They are not for smarter answers, and they cost tokens.
- **Skills:** descriptions load every turn, so lead with the use case. Set `disable-model-invocation: true` on anything with side effects.
- **Parallel work:** `claude -w <name>` creates worktrees and copies gitignored files via `.worktreeinclude`. Practical parallelism is about 3–4 sessions **[unverified]**.
- **Community patterns:**
  - A git-tracked CLAUDE.md that grows as a log of corrections (Boris Cherny's team, about 2.5k tokens **[unverified]**).
  - A very short root file with details loaded on demand (HumanLayer, under 60 lines).
  - Doubts about "specialist" implementer subagents (Shrivu Shankar).
  - Few MCP servers enabled, since each costs context.
- **Name collisions:** project skills named `/doctor` or `/plan` override Claude Code built-ins.

## 6. Indian college data hackathons

- **Judging (SIH official headings):** approach, novelty, simplicity, uniqueness and scalability, business case/USP, technical feasibility. Faculty judges probe methodology and data provenance; industry judges probe USP and scale (partly inference).
- **Comparable events:**
  - VIT Chennai Dataset 2.0 (36 h, run by ECDS): a track winner built an applied agentic AI tool **[unverified]**.
  - Amazon ML Challenge (72 h leaderboard).
  - Flipkart GRiD (multi-round).
  - Google Gen AI Exchange (agentic and RAG winners).
- **Why good teams lose:**
  - Too little time on the problem.
  - A crashing demo with no backup.
  - Over-scoping.
  - No answers on data validity.
  - A generic LLM wrapper.
  - Breaking the pre-built-code rules.
- **Career-guidance theme** (DataQuest's past problem). Data exists:
  - openpsychometrics RIASEC and Big Five (mostly non-Indian respondents)
  - O*NET interests
  - NIRF
  - JoSAA PDFs
  - PLFS published tables
  - India Skills Report (graduate employability 54.81%)

  The incumbents (Mindler, iDreamCareer, Univariety, CareerGuide) don't publicly combine family finances × ROI × parent–child disagreement (inference). An LLM plus a RIASEC quiz is not novel.

## 7. Other "hackathon OS" kits

| Kit | Best idea | Weakness |
|---|---|---|
| BULLSEYE (5★) | "The engine computes the numbers, the model only narrates them"; a claims re-measure command; labelled demo modes | No app scaffold; heavy dependencies |
| hack-kit (Jograh, 2★) | `/demo-judge`: showcase / solid / cut, "never fake"; lane ownership enforced by hooks | Heavy, iOS-leaning |
| hack-kit (syed-imadulla, 1★) | "Hack Court": isolated jurors with the tally done in code; evidence labels | Simulated, costly |
| melizalde-ds/hackathon-starter (0★) | A pre-commit guard (no commits to main, gitleaks); retros feed back into the template | Tied to AWS and Vercel |
| colorfactory-studio/hackathon (0★) | Docs split into Confirmed / Assumptions / Gaps / Next 3; stubs for many tools | Docs only |
| HackBuddy / Devfolio AI judge **[unverified]** | Practice-judging your repo against the rubric, citing files | Organiser-side |

**Portability:** AGENTS.md is now the shared convention across Codex, Cursor and others. The recommended pattern is a CLAUDE.md that imports `@AGENTS.md` and adds Claude-only material.

**Gaps nobody fills:**
- A working, demo-safe data app.
- Data-aware agents (leakage, baselines).
- Number provenance tied to the data pipeline.
- Judging that knows the data.
- Deadline awareness.
- Evals of the kit itself.

_Star counts were read from GitHub pages. The ~300k figures some agents saw for large general-purpose kits look implausible, so they are omitted here._

---

## 8. What we changed in HackathonOS because of this

| Finding | Change |
|---|---|
| Rules can disqualify you (pre-event commits, pre-designed files, AI bans) | `make new-event NAME=…` creates a fresh repo with one labelled import commit (no example problem statement); `/kickoff` step 0 = rules check; `## Rules` section in `HACKATHON.md`; AI & tools disclosure in the README template and `/submit`; playbook section |
| Sample data mirrored last year's career problem | Replaced with neutral synthetic **retail orders**; `make strip-sample` |
| Judges and AI tools check claims; "code computes, model narrates" | **Claims audit**: `evals/claims.json` + `make claims` + a test; judge, pitch-writer, demo-check and submit all use it; AI insight cards labelled *computed* vs *inferred* |
| Hooks enforce, CLAUDE.md suggests | **Stop hook** runs lint + tests before Claude finishes (cached, gives up after 3 tries); deny rules for raw data and `pip install`; git **pre-commit** blocks secrets and red tests on main |
| Keep instructions short; only what Claude can't infer | `CLAUDE.md` cut to about 20 lines on top of a shared `AGENTS.md`; layout and agent lists removed; always-loaded context ≈130 lines |
| Cross-tool teams | `AGENTS.md` holds the shared rules for Codex, Cursor and Copilot teammates |
| Name collisions with built-ins | `/doctor` → `/preflight`, `/plan` → `/spec`, `/checkpoint` → `/ship`; side-effect skills set `disable-model-invocation` |
| Subagents for isolation, not "smarter answers" | Removed `app-builder`; kept data-scout, data-wrangler, ml-engineer, judge, demo-tester, pitch-writer |
| Deadline awareness is missing everywhere | `DEADLINE=` in `HACKATHON.md` drives a **status-line countdown** and a **SessionStart briefing** (re-injected after compaction) |
| Parallel sessions need isolation, keys and data | `/lanes` uses `claude -w <lane>`; `.worktreeinclude` copies `.env` and raw data; `STATUS.md merge=union` |
| Showcase / solid / cut, never fake | Added to `/spec` and the judge's output |
| Generic AI look | `/kickoff` rebrands the palette; the judge flags "generic-AI smell" |
| Winners: plan, verify, reserve demo time | Interview step in `/kickoff`; "what winners did" in the playbook |

## 9. Decisions only you can make
- **Ask the organisers** whether a public starter template and Claude Code are allowed, before the event.
- Whether to **make this repo public** (required by some rules to count as an open-source starter kit).
- Whether the event is **data-dashboard** (Streamlit is ideal) or **product/website** heavy. If it's the latter, prepare a Next.js variant ahead of time.

## 10. Not verified
- A live Claude API call: there was no key in the build environment (the SDK request shape was checked against a local stub).
- Claims marked **[excerpt]** or **[unverified]** above.
- Your specific event's rules.
