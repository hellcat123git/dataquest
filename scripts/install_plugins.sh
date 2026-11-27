#!/usr/bin/env bash
# Install the Claude Code plugins this repo enables (.claude/settings.json → enabledPlugins).
# Committing enabledPlugins turns them on for the team, but Claude Code still needs each
# person to install them once per clone. This script does that, at project scope.
set -uo pipefail
command -v claude >/dev/null || { echo "✗ claude CLI not found; install Claude Code first"; exit 1; }
claude plugin marketplace add anthropics/claude-plugins-official >/dev/null 2>&1 || true
claude plugin marketplace add DietrichGebert/ponytail >/dev/null 2>&1 || true
ok=0; fail=0
for p in $(python3 -c "import json;print(' '.join(k for k,v in json.load(open('.claude/settings.json')).get('enabledPlugins',{}).items() if v))"); do
  if claude plugin install "$p" --scope project >/dev/null 2>&1; then echo "  ✓ $p"; ok=$((ok+1)); else echo "  ✗ $p (install manually: /plugin install $p)"; fail=$((fail+1)); fi
done
echo "$ok installed, $fail failed. Restart Claude Code (or /reload-plugins) to load them."
