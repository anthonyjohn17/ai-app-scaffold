# ai-app

FastAPI API for LLM and RAG-style workflows. This directory is the installable Python project inside **[ai-app-scaffold](https://github.com/anthonyjohn17/ai-app-scaffold)** by [John Anthony](https://github.com/anthonyjohn17).

## Quick start

### Prerequisites

- Python 3.9+
- [uv](https://github.com/astral-sh/uv) (dependency management)
- [direnv](https://direnv.net/) (optional environment isolation)

### Setup

```bash
git clone https://github.com/anthonyjohn17/ai-app-scaffold.git
cd ai-app-scaffold/ai-app
direnv allow
make setup
make dev
```

Open [http://localhost:8000/docs](http://localhost:8000/docs) for interactive API documentation.

## Development

```bash
make dev         # API with hot reload
make test        # pytest
make format      # Ruff fix + format
make typecheck   # Mypy
make eval        # scripts/run_evals.py
make security    # audit + bandit
make all         # format, typecheck, test, security
```

## Layout

```text
ai-app/
├── apps/api/           # FastAPI app
├── llm/                # Models, tools, prompts
├── rag/                # Loaders, embeddings
├── scripts/            # dev.sh, index_docs, run_evals
├── tests/
├── docker-compose.yml
└── Dockerfile
```

## Configuration

Environment variables are loaded via `.env` and [`.envrc`](./.envrc). Set API keys for the providers you use.

```bash
OPENAI_API_KEY=...
ANTHROPIC_API_KEY=...
GOOGLE_API_KEY=...
```

## Deployment

Use `Dockerfile` and `docker-compose.yml` in this directory, or deploy the container image to your platform of choice.

## License

Released under the MIT License. See [`LICENSE`](https://github.com/anthonyjohn17/ai-app-scaffold/blob/main/LICENSE) in the repository root.
