#!/usr/bin/env bash
# Create a fresh, clean event repo from this template (fresh git history, no example/sample content).
# Many hackathons disqualify repos with pre-event commits or "pre-designed" project files.
# Usage: make new-event NAME=my-team-project   (run AFTER the event starts)
set -euo pipefail
NAME="${1:?usage: scripts/new_event.sh <project-name>}"
SRC="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$(dirname "$SRC")/$NAME"
[ -e "$DEST" ] && { echo "✗ $DEST already exists" >&2; exit 1; }
mkdir -p "$DEST"
# Copy tracked files only (no .env, .venv, caches), minus example/sample content.
git -C "$SRC" ls-files -z | tar -C "$SRC" --null -T - -cf - | tar -C "$DEST" -xf -
rm -rf "$DEST/docs/examples" "$DEST/docs/RESEARCH_REPORT.md" "$DEST/docs/INSIGHTS_REPORT.md" "$DEST/docs/screenshots"/*.png
rm -f "$DEST/data/cache/"*.json "$DEST/evals/results/"*.json
cd "$DEST"
git init -q -b main
git config core.hooksPath .githooks
git add -A
git commit -q -m "Import HackathonOS starter template (generic tooling, no problem-specific code)

Source: https://github.com/hellcat123git/dataquest"
echo "✓ Created $DEST with a single labelled commit."
echo "  Next: cd $DEST && make setup, create an empty GitHub repo, then:"
echo "        git remote add origin <url> && git push -u origin main"
echo "  The sample dataset is kept so the app runs; remove it with 'make strip-sample' once real data lands."
