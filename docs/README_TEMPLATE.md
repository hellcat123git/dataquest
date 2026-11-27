# <Project name>

> <One-line pitch: helps WHO do WHAT by HOW.>

**🔗 Live demo:** <url> · **🎥 Video:** <url> · **📊 Slides:** <url>

![screenshot](docs/screenshots/hero.png)

## The problem
<2–3 sentences with one sourced statistic.>

## Our solution
<What the user does, what they get. 3 bullets of key features.>

## How it works
```
<data sources> → scripts/ (clean, features) → app/core/<engine> (scoring / model)
            → Streamlit app (app/pages) → Claude (explanations, Q&A)
```
- **Engine:** <formula / model, metric vs baseline>
- **AI:** Claude <model> with structured output, grounded in computed statistics; cached for offline demo

## Results
<Key numbers: model performance, example insights, impact estimate.>

## Data sources
| Dataset | Source | Licence |
|---|---|---|

## Run it locally
```bash
git clone <repo> && cd <repo>
make setup        # installs uv deps, creates .env (add ANTHROPIC_API_KEY)
make run          # http://localhost:8501
```

## AI & tools disclosure
Built during the event by the team with Claude Code (<model>) as a coding assistant. We started
from the public, generic [HackathonOS](https://github.com/hellcat123git/dataquest) starter
template (tooling, no problem-specific code); the first commit after the start imports it.
The team designed <the idea, the scoring method, the UX>; Claude wrote most of the code under review.
Every number in this README is reproducible with `make claims`.

## Team
| Name | Role |
|---|---|

Built in 24 hours at <hackathon name> with [HackathonOS](https://github.com/hellcat123git/dataquest).
