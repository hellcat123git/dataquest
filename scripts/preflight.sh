#!/usr/bin/env bash
# Environment check. Prints ✓ / ✗ per item and exits non-zero if anything critical fails.
cd "$(dirname "$0")/.." || exit 1
fail=0
ok()   { printf "  \033[32m✓\033[0m %s\n" "$1"; }
bad()  { printf "  \033[31m✗\033[0m %s\n" "$1"; fail=1; }
warn() { printf "  \033[33m!\033[0m %s\n" "$1"; }

echo "HackathonOS preflight"
command -v uv >/dev/null && ok "uv $(uv --version | cut -d' ' -f2)" || bad "uv not installed (https://docs.astral.sh/uv/)"
command -v git >/dev/null && ok "git $(git --version | cut -d' ' -f3)" || bad "git not installed"
command -v node >/dev/null && ok "node $(node --version) (for Playwright MCP)" || warn "node not installed: Playwright MCP (browser testing) won't work"
command -v claude >/dev/null && ok "claude code $(claude --version 2>/dev/null | head -1)" || warn "claude CLI not found on PATH"

uv sync --quiet 2>/dev/null && ok "python deps synced ($(uv run python --version 2>/dev/null))" || bad "uv sync failed"

if [ -f .env ] && grep -qE '^ANTHROPIC_API_KEY=.+' .env; then ok "ANTHROPIC_API_KEY set in .env"
elif [ -n "$ANTHROPIC_API_KEY" ]; then ok "ANTHROPIC_API_KEY set in environment"
else warn "ANTHROPIC_API_KEY not set: AI page runs in offline/cached mode"; fi

git remote get-url origin >/dev/null 2>&1 && ok "git remote: $(git remote get-url origin | sed -E 's#https://[^@]*@#https://#')" || warn "no git remote 'origin'"
ok "branch: $(git branch --show-current)"

if uv run pytest >/tmp/hackos_preflight_tests.log 2>&1; then ok "tests pass ($(grep -oE "[0-9]+ passed" /tmp/hackos_preflight_tests.log))"
else bad "tests failing: see /tmp/hackos_preflight_tests.log"; fi

if command -v claude >/dev/null && claude plugin list 2>/dev/null | grep -q "frontend-design"; then ok "claude plugins installed"; else warn "plugins not installed: run make plugins"; fi
[ -f requirements.txt ] && ok "requirements.txt present (Streamlit Cloud)" || warn "run 'make reqs' before deploying"
echo
[ $fail -eq 0 ] && echo "READY ✅" || echo "NOT READY ❌"
exit $fail
