---
paths:
  - "app/**/*.py"
  - ".streamlit/**"
  - "web/**"
---

# Design rules (distinctive, not "AI-generic")

Judges have seen hundreds of purple-gradient, rounded-card AI apps. Look deliberate.
For websites, the `frontend-design` plugin skill holds the full guidance; these are the house rules.

## Process
- Before UI code: write a mini design plan (4–6 named hex colours from the subject's world, type
  roles, an ASCII wireframe of the first screen). Check it for generic defaults, then build.
- After every UI change: Playwright screenshots at 390px and 1440px, critique against this file,
  fix, repeat (2–3 rounds). Never say "done" without a screenshot.
- Ask yourself: "Which 3 generic defaults did I use?" Replace them.

## Colour
- Tokens only: `.streamlit/config.toml` + `core/charts.py` (`BRAND`, `PALETTE`), or CSS `@theme` on the web.
  No ad-hoc hex values in pages or components.
- Banned: indigo or purple gradients (`#6366F1` family), cream + terracotta, near-black + one neon
  accent, decorative gradient washes.
- Text contrast ≥ 4.5:1 (3:1 for large text/UI). Never use colour as the only signal; charts stay colour-blind safe.

## Type & layout
- At most 2 font families. Body 16px, line-height 1.5; headings 1.1–1.2; line length ≤ 75ch.
- Spacing on a 4px grid (4/8/12/16/24/32/48/64). Two radii max (small 6px, large 12–16px).
- The first screen shows the product's most characteristic thing (real data, the key chart, the
  user's result), not a slogan. Vary hierarchy; no grid of identical cards.

## Anti-slop (from Anthropic's frontend-design skill)
- No ALL-CAPS tracked eyebrow labels, no "A · B · C" meta strings, no "→" on every button, no
  single coloured word in a headline, no emoji as UI icons in the final demo, no fade-up on every section.
- Chart titles state the takeaway ("Returns double above 20% discount"), not the axis names.
- Raw column names never reach the UI. Map them to human labels.

## Template placeholders
The template's emoji nav icons and raw column names (e.g. `discount_pct`) are placeholders. At
kickoff, replace emoji with plain labels (or Material icons, e.g. `icon=":material/insights:"`) and
map columns to human labels before the demo.

## Motion & accessibility
- One orchestrated motion moment at most; respect reduced motion. UI transitions 150–250ms.
- Visible focus, labelled inputs, works from 360px wide with no horizontal scroll.
- Never present fake data or features as real; label prototypes.
- Google Fonts load from the internet. If venue Wi-Fi is down, the app falls back to system fonts.
  Check the look offline before demo day.
