---
name: pitch
description: Produces the pitch package (slide outline, timed voice-over, judge Q&A bank, judges' README) from what is actually built. Use from hour 12 onward.
argument-hint: [pitch length in minutes, default 3]
disable-model-invocation: true
---

# Pitch package

Length: $ARGUMENTS minutes (use 3 if empty).

1. Delegate to the `pitch-writer` subagent with the length, `HACKATHON.md`, `STATUS.md`, and the
   list of pages in `app/streamlit_app.py`.
2. It writes `docs/PITCH.md` (outline, voice-over, Q&A) and updates `README.md` for judges using
   `docs/README_TEMPLATE.md`.
3. If the team wants a deck file, build it with the pptx skill from the outline (if available),
   otherwise output slide text ready to paste into Google Slides or Canva.
4. Remind the team to: record a 2-minute backup demo video, rehearse 3× with a timer, and
   take screenshots of every screen for the README.
