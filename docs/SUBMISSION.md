# Submission checklist

Run `/submit` to have Claude verify each item. Aim to submit **30 minutes early**.

## Product
- [ ] `make test` passes on a clean checkout
- [ ] Demo script runs end to end without errors (`/demo-check`)
- [ ] Template placeholders removed (home page hero, `HACKATHON.md` TBDs, sample-data mentions)
- [ ] Works offline with `DEMO_MODE=1` (cached AI answers committed in `data/cache/`)
- [ ] Deployed URL loads, and is linked in the README

## Repository
- [ ] `README.md` follows `docs/README_TEMPLATE.md`: problem, solution, screenshots, video, live link, run steps, architecture, data sources, team
- [ ] No secrets in git history (`/submit` scans for them)
- [ ] Large raw data not committed; download steps documented
- [ ] Clear commit history (judges look at it); final commit tagged: `git tag submission && git push --tags`

## Pitch
- [ ] Slides exported to PDF and linked or uploaded
- [ ] 2-minute backup demo video uploaded (YouTube unlisted / Drive) and linked
- [ ] Pitch rehearsed 3× within the time limit
- [ ] Q&A bank reviewed by every presenter

## Form
- [ ] Team name, members, emails exactly as registered
- [ ] Repo is public (or judges added as collaborators)
- [ ] All required fields and uploads done; confirmation screenshot saved
