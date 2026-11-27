# HackathonOS task runner. Every target works on macOS, Linux and Windows (Git Bash / WSL).
.PHONY: new-event setup plugins run test fmt lint eval preflight claims strip-sample sample reqs clean

setup:            ## Install deps + create .env
	uv sync
	@test -f .env || cp .env.example .env
	git config core.hooksPath .githooks
	@echo "✓ Ready. Add your ANTHROPIC_API_KEY to .env, then: make run"

plugins:          ## Install the Claude Code plugins enabled in .claude/settings.json
	@bash scripts/install_plugins.sh

run:              ## Start the app on http://localhost:8501
	uv run streamlit run app/streamlit_app.py

test:             ## Smoke + unit tests (run before every push)
	uv run pytest

fmt:              ## Auto-format and fix lint
	-uv run ruff check --fix .
	uv run ruff format .

lint:             ## Lint without changing files (CI)
	uv run ruff check .
	uv run ruff format --check .

eval:             ## Score the LLM feature against evals/cases.jsonl (uses API credits)
	uv run python evals/run.py

preflight:           ## Check this machine is hackathon-ready
	@bash scripts/preflight.sh

new-event:        ## Fresh event repo with clean history: make new-event NAME=team-project
	@bash scripts/new_event.sh $(NAME)

claims:           ## Re-verify every number we show judges (evals/claims.json)
	uv run python evals/claims.py

strip-sample:     ## Remove the synthetic sample data + its claims/evals once real data is in place
	git rm -q --ignore-unmatch data/sample/retail_orders.csv
	@echo '[]' > evals/claims.json
	@: > evals/cases.jsonl
	@echo "✓ sample removed. Put a small extract of your real data in data/demo/ (committed) so CI and"
	@echo "  the deployed app have data, then add claims/eval cases for it."

sample:           ## Regenerate the synthetic demo dataset
	uv run python scripts/make_sample_data.py

reqs:             ## Export requirements.txt for Streamlit Community Cloud
	uv export --no-hashes --no-dev --no-emit-project --quiet -o requirements.txt
	@echo "✓ requirements.txt updated"

clean:
	rm -rf .pytest_cache .ruff_cache **/__pycache__
