---
name: deploy
description: Prepares and verifies a Streamlit Community Cloud deployment (requirements.txt, secrets, health check). Use in hour 1-2 with the template, then after each checkpoint merge to main.
disable-model-invocation: true
---

# Deploy

0. Streamlit Cloud only sees committed files: make sure a dataset is in `data/demo/` (data/raw and
   data/clean are gitignored), or the deployed app shows the empty state.
1. `make reqs` (exports `requirements.txt` from `uv.lock`; Streamlit Cloud does not read uv.lock).
2. `make test`. Commit and push `main`.
3. Walk the user through Streamlit Community Cloud (share.streamlit.io):
   New app → repo + branch `main` → main file `app/streamlit_app.py` → Advanced settings:
   Python 3.12, secrets (paste `ANTHROPIC_API_KEY = "..."` the way `.streamlit/secrets.toml.example` shows).
4. Once they give you the URL, fetch it and screenshot it with Playwright to verify it loads.
5. Record the URL in `HACKATHON.md` and `README.md`.
6. Remind: apps sleep after inactivity, so open the URL 30 minutes before judging, and always
   have `make run` running locally as backup.
