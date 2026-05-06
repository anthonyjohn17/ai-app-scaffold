# AI App Scaffold

A portfolio-ready workspace for shipping **modern Python backends** tuned for **LLM and RAG** workflows. One repository holds a reusable project template (`pyproject.toml`, tooling, scaffolding script) plus a concrete **FastAPI** application under [`ai-app/`](./ai-app/)—so visitors can browse both architecture and runnable code.

**Author:** [John Anthony (@anthonyjohn17)](https://github.com/anthonyjohn17)

## Highlights

- **FastAPI gateway** — Health, stub chat/RAG routes, interactive OpenAPI docs ([`ai-app/apps/api/main.py`](./ai-app/apps/api/main.py)).
- **LLM stack** — Client abstractions and tool wiring (`ai-app/llm/`), with LangChain-style dependencies declared in [`ai-app/pyproject.toml`](./ai-app/pyproject.toml).
- **RAG building blocks** — Loaders and embedding provider hooks (`ai-app/rag/`), plus scripts to index documents and run evals.
- **Automation** — [`Makefile`](./ai-app/Makefile) targets for dev, test, format, typecheck, and security checks; [`docker-compose.yml`](./ai-app/docker-compose.yml) and [`Dockerfile`](./ai-app/Dockerfile) for containerized runs.
- **Quality bar** — Root [`.pre-commit-config.yaml`](./.pre-commit-config.yaml) and dual [`BEST_PRACTICES.md`](./BEST_PRACTICES.md) / [`QUICK_REFERENCE.md`](./QUICK_REFERENCE.md) capture how this stack is meant to be operated in production.

## Repository layout

| Path | Purpose |
|------|--------|
| [`ai-app/`](./ai-app/) | Installable Python app: `apps/`, `llm/`, `rag/`, `tests/`, `scripts/`, Docker |
| [`scripts/setup_project.py`](./scripts/setup_project.py) | Cookiecutter-style generator for new AI-oriented Python projects |
| Root [`pyproject.toml`](./pyproject.toml) | Template-style metadata and optional extras (documentation of the scaffold itself) |
| [`BEST_PRACTICES.md`](./BEST_PRACTICES.md), [`QUICK_REFERENCE.md`](./QUICK_REFERENCE.md) | Engineering notes and command cheat sheet |

```text
ai-app-scaffold/
├── ai-app/                 # FastAPI + LLM + RAG application
│   ├── apps/api/           # HTTP API
│   ├── llm/                # Models, tools, prompts
│   ├── rag/                # Loaders, embeddings, retrieval
│   ├── scripts/            # index_docs, run_evals, dev.sh
│   ├── tests/
│   ├── pyproject.toml
│   └── Dockerfile
├── ai_app_scaffold/        # Minimal package so the root project builds with Hatch
├── scripts/setup_project.py
├── pyproject.toml
├── LICENSE
└── README.md               # (this file)
```

## Quick start (application)

From the [`ai-app/`](./ai-app/) directory:

```bash
cd ai-app
direnv allow    # optional; uses .envrc when direnv is installed
make setup      # uv sync + pre-commit install
make dev        # http://localhost:8000 — see /docs for OpenAPI
```

Run tests:

```bash
cd ai-app
make test
```

Docker:

```bash
cd ai-app
docker compose up --build
```

Configure provider keys via environment (see [`ai-app/README.md`](./ai-app/README.md) and [`ai-app/.envrc`](./ai-app/.envrc)).

## Scaffolding a new project

From the repo root:

```bash
python scripts/setup_project.py my-new-ai-service --type ai
```

Defaults in the generator point at **[github.com/anthonyjohn17](https://github.com/anthonyjohn17)** for `project.urls`; adjust names as needed after generation.

## Tooling

- **Package & env:** [uv](https://github.com/astral-sh/uv), [direnv](https://direnv.net/)
- **HTTP API:** FastAPI, Uvicorn, Pydantic v2
- **LLM / RAG:** LangChain, LangGraph, LlamaIndex, Chroma, Qdrant client, OpenAI & Anthropic SDKs (see lockfiles)
- **Checks:** Ruff, Mypy, pytest, pre-commit (see [`.pre-commit-config.yaml`](./.pre-commit-config.yaml))

## License

This project is released under the [MIT License](./LICENSE).
