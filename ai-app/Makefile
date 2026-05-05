# Development commands
.PHONY: setup dev format typecheck test eval clean

setup:        # uv sync; pre-commit install
	uv sync
	pre-commit install

dev:          # run api + chroma + tailscale proxies etc.
	uv run uvicorn apps.api.main:app --reload --port 8000

format:       # ruff --fix
	uv run ruff check . --fix
	uv run ruff format .

typecheck:    # mypy
	uv run mypy .

test:         # pytest -q
	uv run pytest -q

test-cov:     # pytest with coverage
	uv run pytest --cov=. --cov-report=html --cov-report=term

eval:         # python scripts/run_evals.py
	uv run python scripts/run_evals.py

clean:        # clean up generated files
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.pyd" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	rm -rf htmlcov/
	rm -rf .coverage

install-dev:  # install development dependencies
	uv add --dev pytest pytest-asyncio ruff mypy pre-commit

install-ai:   # install AI/LLM dependencies
	uv add langchain langgraph llama-index chromadb qdrant-client

update:       # update dependencies
	uv lock --upgrade
	pre-commit autoupdate

security:     # run security checks
	uv audit
	uv run safety check
	uv run bandit -r apps/ llm/ rag/

lint:         # run all linting
	uv run ruff check .
	uv run mypy .
	uv run bandit -r apps/ llm/ rag/

all:          # run all checks
	make format
	make typecheck
	make test
	make security
