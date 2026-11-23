# HackathonOS task runner. Every target works on macOS, Linux and Windows (Git Bash / WSL).
.PHONY: setup run test fmt lint eval doctor sample reqs clean

setup:            ## Install deps + create .env
	uv sync
	@test -f .env || cp .env.example .env
	@echo "✓ Ready. Add your ANTHROPIC_API_KEY to .env, then: make run"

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

doctor:           ## Check this machine is hackathon-ready
	@bash scripts/doctor.sh

sample:           ## Regenerate the synthetic demo dataset
	uv run python scripts/make_sample_data.py

reqs:             ## Export requirements.txt for Streamlit Community Cloud
	uv export --no-hashes --no-dev --no-emit-project --quiet -o requirements.txt
	@echo "✓ requirements.txt updated"

clean:
	rm -rf .pytest_cache .ruff_cache **/__pycache__
