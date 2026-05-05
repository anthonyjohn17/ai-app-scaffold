# Modern Python Project Template

A comprehensive template for building production-ready Python projects with modern tooling, optimized for AI/LLM applications.

## 🛠️ Tooling Stack

### System & Shell
- **Homebrew + mise**: Runtime version management
- **uv**: Fast Python package management
- **ruff + mypy**: Linting and type checking
- **pre-commit**: Automated code quality
- **direnv**: Project environment isolation
- **Doppler/1Password CLI**: Secrets management

### Development Environment
- **VSCode/Cursor**: Primary IDE
- **Python, Pylance, Ruff**: Core Python development
- **GitLens, Docker**: Version control and containerization
- **Jupyter, REST Client**: Data analysis and API testing

### Core Libraries
- **FastAPI + pydantic**: Modern web APIs
- **httpx + tenacity**: HTTP clients with retries
- **LangGraph/LangChain**: AI/ML applications
- **numpy/pandas/polars**: Data manipulation
- **pytest + hypothesis**: Comprehensive testing

## 📁 Project Structure

```
your-app/
├── .envrc                    # direnv configuration
├── .pre-commit-config.yaml   # Pre-commit hooks
├── pyproject.toml           # Project configuration
├── Makefile                 # Development commands
├── README.md               # Project documentation
├── .gitignore              # Git ignore patterns
├── apps/                   # Application services
│   ├── api/                # FastAPI app (LLM gateway, RAG endpoints)
│   │   ├── __init__.py
│   │   ├── main.py         # FastAPI application
│   │   ├── routes/         # API routes
│   │   ├── middleware/     # Custom middleware
│   │   └── dependencies.py # Shared dependencies
│   └── workers/            # async jobs, cron, batch evals
│       ├── __init__.py
│       ├── tasks.py        # Background tasks
│       └── scheduler.py    # Cron jobs
├── llm/                    # LLM components
│   ├── __init__.py
│   ├── prompts/            # system/user prompt contracts (YAML/Markdown)
│   │   ├── system/         # System prompts
│   │   ├── user/           # User prompts
│   │   └── templates/      # Prompt templates
│   ├── tools/              # tool functions (search, code exec, web fetchers)
│   │   ├── __init__.py
│   │   ├── search.py       # Search tools
│   │   ├── code.py         # Code execution tools
│   │   └── web.py          # Web scraping tools
│   ├── graphs/             # LangGraph graphs (agent state machines)
│   │   ├── __init__.py
│   │   ├── agents.py       # Agent definitions
│   │   └── workflows.py    # Workflow graphs
│   └── models/             # local client, Gemini client, selection policy
│       ├── __init__.py
│       ├── clients.py      # LLM clients
│       ├── selection.py    # Model selection logic
│       └── config.py       # Model configuration
├── rag/                    # RAG components
│   ├── __init__.py
│   ├── loaders/            # PDF/HTML/MD loaders
│   │   ├── __init__.py
│   │   ├── pdf.py          # PDF loader
│   │   ├── html.py         # HTML loader
│   │   └── markdown.py     # Markdown loader
│   ├── splitters/          # chunking logic + unit tests
│   │   ├── __init__.py
│   │   ├── text.py         # Text splitting
│   │   └── code.py         # Code splitting
│   ├── embeddings/         # local embeddings (bge/e5), wrappers
│   │   ├── __init__.py
│   │   ├── local.py        # Local embedding models
│   │   └── providers.py    # Cloud embedding providers
│   ├── retrievers/         # hybrid/dense/sparse reranking
│   │   ├── __init__.py
│   │   ├── hybrid.py       # Hybrid retrieval
│   │   ├── dense.py        # Dense retrieval
│   │   └── sparse.py       # Sparse retrieval
│   └── evals/              # retrieval QA goldens + metrics
│       ├── __init__.py
│       ├── metrics.py      # Evaluation metrics
│       └── datasets.py     # Golden datasets
├── data/                   # Data storage
│   ├── vector/             # Chroma/Qdrant files (dev)
│   ├── cache/              # HTTP/model caches
│   └── .gitkeep
├── tests/                  # Test suite
│   ├── __init__.py
│   ├── conftest.py         # Pytest configuration
│   ├── unit/               # pure unit tests
│   ├── integration/        # end-to-end tests (LLM mocked or tiny models)
│   └── evals/              # golden prompts/responses
├── scripts/                # Build/deployment scripts
│   ├── dev.sh              # spin services
│   ├── index_docs.py       # (re)build vector store
│   ├── run_evals.py        # eval harness
│   └── setup_project.py    # Project setup script
├── docker/                 # Docker configuration
└── .github/                # GitHub workflows
    └── workflows/
```

## 🚀 Quick Start

### 1. Initialize Project
```bash
# Create project directory
mkdir your-app && cd your-app

# Initialize with uv
uv init

# Activate direnv
direnv allow
```

### 2. Install Dependencies
```bash
# Add core dependencies
uv add fastapi uvicorn pydantic httpx tenacity

# Add AI/LLM dependencies
uv add langchain langgraph llama-index chromadb qdrant-client

# Add development dependencies
uv add --dev pytest pytest-asyncio ruff mypy pre-commit
```

### 3. Configure Pre-commit
```bash
pre-commit install
```

### 4. Run Development Server
```bash
# Start all services
make dev

# Or run API only
uv run uvicorn apps.api.main:app --reload
```

## 📋 Best Practices

### 1. **Project Initialization**
- Always use `uv` for dependency management
- Set up `direnv` for environment isolation
- Configure `pre-commit` hooks immediately
- Use semantic versioning from day one

### 2. **Code Organization**
- Follow the modular structure: apps, llm, rag, data
- Separate concerns: API, workers, LLM, RAG
- Use type hints everywhere
- Implement proper error handling

### 3. **Testing Strategy**
- Write tests alongside code (TDD)
- Use fixtures for test data
- Implement integration tests for APIs
- Use property-based testing with hypothesis

### 4. **Configuration Management**
- Use environment variables for configuration
- Implement configuration validation with pydantic
- Use Doppler/1Password for secrets
- Never commit secrets to version control

### 5. **Documentation**
- Write docstrings for all functions
- Maintain up-to-date README
- Use type hints as documentation
- Document API endpoints with FastAPI

### 6. **CI/CD Pipeline**
- Automate testing on every commit
- Run linting and type checking
- Implement security scanning
- Use semantic versioning

## 🔧 Tool Configuration Examples

### pyproject.toml
```toml
[project]
name = "your-app"
version = "0.1.0"
description = "A modern Python AI/LLM application"
requires-python = ">=3.9"

dependencies = [
    "fastapi>=0.104.0",
    "uvicorn[standard]>=0.24.0",
    "pydantic>=2.5.0",
    "httpx>=0.25.0",
    "tenacity>=8.2.0",
    "langchain>=0.1.0",
    "langgraph>=0.0.20",
    "llama-index>=0.9.0",
    "chromadb>=0.4.0",
    "qdrant-client>=1.7.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-asyncio>=0.21.0",
    "ruff>=0.1.0",
    "mypy>=1.7.0",
    "pre-commit>=3.5.0",
]
ai = [
    "langchain>=0.1.0",
    "langgraph>=0.0.20",
    "llama-index>=0.9.0",
    "chromadb>=0.4.0",
    "qdrant-client>=1.7.0",
    "dspy-ai>=2.4.0",
    "guardrails-ai>=0.3.0",
]
```

### Makefile
```makefile
.PHONY: setup dev format typecheck test eval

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

eval:         # python scripts/run_evals.py
	uv run python scripts/run_evals.py
```

## 🎯 When to Use Each Tool

### **For Web APIs**
- FastAPI + pydantic + uvicorn
- httpx for external API calls
- pytest-asyncio for async testing

### **For AI/ML Applications**
- LangGraph for stateful agents
- LangChain for RAG applications
- chromadb/qdrant for vector storage
- guardrails-ai for structured outputs

### **For Data Science**
- pandas/polars for data manipulation
- scikit-learn for ML
- matplotlib/plotly for visualization
- Jupyter for exploration

### **For Microservices**
- FastAPI for APIs
- Docker for containerization
- tenacity for resilience
- pytest for testing

## 🔒 Security Best Practices

1. **Secrets Management**
   - Use Doppler/1Password CLI
   - Never hardcode secrets
   - Rotate credentials regularly

2. **Dependency Security**
   - Regular dependency updates
   - Security scanning with `uv audit`
   - Pin dependency versions

3. **Code Security**
   - Input validation with pydantic
   - Use HTTPS in production
   - Implement proper authentication

## 📊 Monitoring & Observability

- Use structured logging
- Implement health checks
- Add metrics collection
- Set up error tracking

This template provides a solid foundation for any Python project, from simple scripts to complex microservices. The key is to start with the right tools and maintain consistency across projects.
