#!/usr/bin/env python3
"""
Project setup script for modern Python development.

This script automates the setup of a new Python project with:
- uv for dependency management
- direnv for environment isolation
- pre-commit hooks for code quality
- Comprehensive project structure optimized for AI/LLM applications
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import List, Optional


class ProjectSetup:
    """Handles the setup of a new Python project with modern tooling."""

    def __init__(self, project_name: str, project_type: str = "ai"):
        self.project_name = project_name
        self.project_type = project_type
        self.project_dir = Path(project_name)
        self.apps_dir = self.project_dir / "apps"
        self.llm_dir = self.project_dir / "llm"
        self.rag_dir = self.project_dir / "rag"
        self.data_dir = self.project_dir / "data"

    def create_project_structure(self) -> None:
        """Create the basic project directory structure."""
        print(f"Creating project structure for {self.project_name}...")

        # Create main directories
        directories = [
            self.project_dir,
            # Apps
            self.apps_dir / "api",
            self.apps_dir / "api" / "routes",
            self.apps_dir / "api" / "middleware",
            self.apps_dir / "workers",
            # LLM
            self.llm_dir,
            self.llm_dir / "prompts" / "system",
            self.llm_dir / "prompts" / "user",
            self.llm_dir / "prompts" / "templates",
            self.llm_dir / "tools",
            self.llm_dir / "graphs",
            self.llm_dir / "models",
            # RAG
            self.rag_dir,
            self.rag_dir / "loaders",
            self.rag_dir / "splitters",
            self.rag_dir / "embeddings",
            self.rag_dir / "retrievers",
            self.rag_dir / "evals",
            # Data
            self.data_dir / "vector",
            self.data_dir / "cache",
            # Tests
            self.project_dir / "tests",
            self.project_dir / "tests" / "unit",
            self.project_dir / "tests" / "integration",
            self.project_dir / "tests" / "evals",
            # Scripts
            self.project_dir / "scripts",
            self.project_dir / "docker",
            self.project_dir / ".github" / "workflows",
        ]

        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)

        # Create __init__.py files
        init_files = [
            self.apps_dir / "__init__.py",
            self.apps_dir / "api" / "__init__.py",
            self.apps_dir / "workers" / "__init__.py",
            self.llm_dir / "__init__.py",
            self.llm_dir / "prompts" / "__init__.py",
            self.llm_dir / "tools" / "__init__.py",
            self.llm_dir / "graphs" / "__init__.py",
            self.llm_dir / "models" / "__init__.py",
            self.rag_dir / "__init__.py",
            self.rag_dir / "loaders" / "__init__.py",
            self.rag_dir / "splitters" / "__init__.py",
            self.rag_dir / "embeddings" / "__init__.py",
            self.rag_dir / "retrievers" / "__init__.py",
            self.rag_dir / "evals" / "__init__.py",
            self.project_dir / "tests" / "__init__.py",
        ]

        for init_file in init_files:
            init_file.touch()

        # Create .gitkeep for data directories
        (self.data_dir / "vector" / ".gitkeep").touch()
        (self.data_dir / "cache" / ".gitkeep").touch()

    def create_pyproject_toml(self) -> None:
        """Create a comprehensive pyproject.toml file."""
        print("Creating pyproject.toml...")

        pyproject_content = f'''[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "{self.project_name}"
version = "0.1.0"
description = "A modern Python AI/LLM application"
authors = [
    {{name = "John Anthony", email = "anthonyjohn17@users.noreply.github.com"}},
]
readme = "README.md"
requires-python = ">=3.9"
classifiers = [
    "Development Status :: 3 - Alpha",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
]
dependencies = [
    "fastapi>=0.104.0",
    "uvicorn[standard]>=0.24.0",
    "pydantic>=2.5.0",
    "pydantic-settings>=2.1.0",
    "httpx>=0.25.0",
    "tenacity>=8.2.0",
    "python-multipart>=0.0.6",
    "python-dotenv>=1.0.0",
    "langchain>=0.1.0",
    "langgraph>=0.0.20",
    "llama-index>=0.9.0",
    "chromadb>=0.4.0",
    "qdrant-client>=1.7.0",
    "sentence-transformers>=2.2.0",
    "openai>=1.0.0",
    "anthropic>=0.7.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-asyncio>=0.21.0",
    "pytest-cov>=4.1.0",
    "pytest-benchmark>=4.0.0",
    "hypothesis>=6.88.0",
    "ruff>=0.1.0",
    "mypy>=1.7.0",
    "pre-commit>=3.5.0",
    "black>=23.0.0",
    "isort>=5.12.0",
    "bandit>=1.7.0",
    "safety>=2.3.0",
]
ai = [
    "langchain>=0.1.0",
    "langgraph>=0.0.20",
    "llama-index>=0.9.0",
    "chromadb>=0.4.0",
    "qdrant-client>=1.7.0",
    "dspy-ai>=2.4.0",
    "guardrails-ai>=0.3.0",
    "outlines>=0.0.20",
    "sentence-transformers>=2.2.0",
    "openai>=1.0.0",
    "anthropic>=0.7.0",
    "google-generativeai>=0.3.0",
]
data = [
    "numpy>=1.24.0",
    "pandas>=2.1.0",
    "polars>=0.19.0",
    "scikit-learn>=1.3.0",
    "matplotlib>=3.7.0",
    "plotly>=5.17.0",
    "jupyter>=1.0.0",
    "ipykernel>=6.25.0",
]
docs = [
    "mkdocs>=1.5.0",
    "mkdocs-material>=9.4.0",
    "mkdocstrings[python]>=0.24.0",
]

[project.urls]
Homepage = "https://github.com/anthonyjohn17/{self.project_name}"
Repository = "https://github.com/anthonyjohn17/{self.project_name}"
Documentation = "https://github.com/anthonyjohn17/{self.project_name}#readme"
"Bug Tracker" = "https://github.com/anthonyjohn17/{self.project_name}/issues"

[project.scripts]
start = "apps.api.main:main"

[tool.ruff]
target-version = "py39"
line-length = 88
select = [
    "E", "W", "F", "I", "N", "UP", "B", "C4", "ARG", "SIM", "TCH", "Q", "RSE", "RET", "PIE", "T20", "PYI",
]
ignore = ["E501", "B008", "C901", "RSE102"]

[tool.ruff.per-file-ignores]
"__init__.py" = ["F401"]
"tests/**/*" = ["S101", "PLR2004"]

[tool.mypy]
python_version = "3.9"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
disallow_incomplete_defs = true
check_untyped_defs = true
disallow_untyped_decorators = true
no_implicit_optional = true

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py", "*_test.py"]
addopts = ["-v", "--tb=short", "--strict-markers", "--strict-config"]
markers = [
    "slow: marks tests as slow",
    "integration: marks tests as integration tests",
    "unit: marks tests as unit tests",
    "eval: marks tests as evaluation tests",
]
'''

        with open(self.project_dir / "pyproject.toml", "w") as f:
            f.write(pyproject_content)

    def create_makefile(self) -> None:
        """Create a Makefile for common development tasks."""
        print("Creating Makefile...")

        makefile_content = '''# Development commands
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
'''

        with open(self.project_dir / "Makefile", "w") as f:
            f.write(makefile_content)

    def create_main_app(self) -> None:
        """Create the main FastAPI application."""
        print("Creating main FastAPI application...")

        main_content = '''"""
Main FastAPI application for AI/LLM gateway and RAG endpoints.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

app = FastAPI(
    title="{project_name}",
    description="A modern Python AI/LLM application with RAG capabilities",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add trusted host middleware for production
# app.add_middleware(TrustedHostMiddleware, allowed_hosts=["example.com"])


@app.get("/")
async def root():
    """Root endpoint."""
    return {{"message": "Hello from {project_name}!", "status": "running"}}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {{
        "status": "healthy",
        "service": "{project_name}",
        "version": "0.1.0",
        "components": {{
            "api": "healthy",
            "llm": "healthy",
            "rag": "healthy"
        }}
    }}


@app.get("/api/v1/chat")
async def chat_endpoint():
    """Chat endpoint for LLM interactions."""
    return {{"message": "Chat endpoint - coming soon!"}}


@app.get("/api/v1/rag")
async def rag_endpoint():
    """RAG endpoint for retrieval-augmented generation."""
    return {{"message": "RAG endpoint - coming soon!"}}


def main():
    """Main function for running the application."""
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


if __name__ == "__main__":
    main()
'''.format(project_name=self.project_name)

        with open(self.apps_dir / "api" / "main.py", "w") as f:
            f.write(main_content)

    def create_llm_components(self) -> None:
        """Create basic LLM components."""
        print("Creating LLM components...")

        # LLM clients
        clients_content = '''"""
LLM client configurations and implementations.
"""

from typing import Dict, Any, Optional
from pydantic import BaseModel
import openai
import anthropic


class LLMConfig(BaseModel):
    """Configuration for LLM clients."""
    provider: str
    model: str
    api_key: Optional[str] = None
    temperature: float = 0.7
    max_tokens: int = 1000


class LLMClient:
    """Unified LLM client interface."""
    
    def __init__(self, config: LLMConfig):
        self.config = config
        self._setup_client()
    
    def _setup_client(self):
        """Setup the appropriate LLM client."""
        if self.config.provider == "openai":
            if self.config.api_key:
                openai.api_key = self.config.api_key
        elif self.config.provider == "anthropic":
            if self.config.api_key:
                self.client = anthropic.Anthropic(api_key=self.config.api_key)
    
    async def generate(self, prompt: str) -> str:
        """Generate text using the configured LLM."""
        # Implementation would go here
        return f"Generated response for: {prompt}"
'''

        with open(self.llm_dir / "models" / "clients.py", "w") as f:
            f.write(clients_content)

        # Tools
        tools_content = '''"""
Tool functions for LLM agents.
"""

from typing import Dict, Any, List
import httpx


async def web_search(query: str) -> List[Dict[str, Any]]:
    """Search the web for information."""
    # Implementation would use a search API
    return [{"title": "Search result", "snippet": "Sample result", "url": "https://example.com"}]


async def code_execution(code: str, language: str = "python") -> Dict[str, Any]:
    """Execute code in a safe environment."""
    # Implementation would use a secure code execution service
    return {"output": "Code execution result", "error": None}


async def file_operations(operation: str, path: str, content: str = None) -> Dict[str, Any]:
    """Perform file operations."""
    # Implementation would handle file operations
    return {"status": "success", "operation": operation, "path": path}
'''

        with open(self.llm_dir / "tools" / "tools.py", "w") as f:
            f.write(tools_content)

    def create_rag_components(self) -> None:
        """Create basic RAG components."""
        print("Creating RAG components...")

        # Embeddings
        embeddings_content = '''"""
Embedding models and providers.
"""

from typing import List, Union
import numpy as np
from sentence_transformers import SentenceTransformer


class EmbeddingProvider:
    """Base class for embedding providers."""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
    
    def encode(self, texts: Union[str, List[str]]) -> np.ndarray:
        """Encode texts to embeddings."""
        return self.model.encode(texts)
    
    def encode_single(self, text: str) -> List[float]:
        """Encode a single text to embedding."""
        return self.model.encode(text).tolist()
'''

        with open(self.rag_dir / "embeddings" / "providers.py", "w") as f:
            f.write(embeddings_content)

        # Loaders
        loaders_content = '''"""
Document loaders for different file types.
"""

from typing import List, Dict, Any
from pathlib import Path


class BaseLoader:
    """Base class for document loaders."""
    
    def load(self, file_path: str) -> List[Dict[str, Any]]:
        """Load documents from file."""
        raise NotImplementedError


class TextLoader(BaseLoader):
    """Loader for plain text files."""
    
    def load(self, file_path: str) -> List[Dict[str, Any]]:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return [{"content": content, "metadata": {"source": file_path}}]


class MarkdownLoader(BaseLoader):
    """Loader for Markdown files."""
    
    def load(self, file_path: str) -> List[Dict[str, Any]]:
        # Implementation would parse markdown
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return [{"content": content, "metadata": {"source": file_path, "type": "markdown"}}]
'''

        with open(self.rag_dir / "loaders" / "loaders.py", "w") as f:
            f.write(loaders_content)

    def create_scripts(self) -> None:
        """Create utility scripts."""
        print("Creating utility scripts...")

        # Development script
        dev_script_content = '''#!/bin/bash
# Development environment setup script

echo "🚀 Starting development environment..."

# Start the API server
echo "📡 Starting API server..."
uv run uvicorn apps.api.main:app --reload --port 8000 &
API_PID=$!

# Start vector database (if using Chroma)
echo "🗄️ Starting vector database..."
# uv run chroma run --host 0.0.0.0 --port 8001 &
# CHROMA_PID=$!

# Wait for services to start
sleep 2

echo "✅ Development environment started!"
echo "📡 API: http://localhost:8000"
echo "📚 Docs: http://localhost:8000/docs"
# echo "🗄️ Chroma: http://localhost:8001"

# Function to cleanup on exit
cleanup() {
    echo "🛑 Shutting down services..."
    kill $API_PID
    # kill $CHROMA_PID
    exit 0
}

# Trap SIGINT and SIGTERM
trap cleanup SIGINT SIGTERM

# Wait for background processes
wait
'''

        with open(self.project_dir / "scripts" / "dev.sh", "w") as f:
            f.write(dev_script_content)
        
        # Make executable
        os.chmod(self.project_dir / "scripts" / "dev.sh", 0o755)

        # Index documents script
        index_script_content = '''#!/usr/bin/env python3
"""
Script to index documents for RAG system.
"""

import asyncio
from pathlib import Path
import sys

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from rag.loaders.loaders import TextLoader, MarkdownLoader
from rag.embeddings.providers import EmbeddingProvider
import chromadb


async def index_documents(docs_dir: str = "docs"):
    """Index documents in the specified directory."""
    print(f"📚 Indexing documents from {docs_dir}...")
    
    # Initialize components
    loader = TextLoader()
    embedding_provider = EmbeddingProvider()
    client = chromadb.Client()
    
    # Create or get collection
    collection = client.create_collection("documents")
    
    # Load and index documents
    docs_path = Path(docs_dir)
    if not docs_path.exists():
        print(f"❌ Directory {docs_dir} not found!")
        return
    
    for file_path in docs_path.rglob("*"):
        if file_path.is_file() and file_path.suffix in [".txt", ".md", ".py"]:
            try:
                documents = loader.load(str(file_path))
                for doc in documents:
                    # Generate embedding
                    embedding = embedding_provider.encode_single(doc["content"])
                    
                    # Add to collection
                    collection.add(
                        embeddings=[embedding],
                        documents=[doc["content"]],
                        metadatas=[doc["metadata"]],
                        ids=[f"{file_path.name}_{hash(doc['content'])}"]
                    )
                
                print(f"✅ Indexed {file_path.name}")
            except Exception as e:
                print(f"❌ Error indexing {file_path.name}: {e}")
    
    print("🎉 Document indexing complete!")


if __name__ == "__main__":
    asyncio.run(index_documents())
'''

        with open(self.project_dir / "scripts" / "index_docs.py", "w") as f:
            f.write(index_script_content)

        # Evaluation script
        eval_script_content = '''#!/usr/bin/env python3
"""
Script to run evaluations on the RAG system.
"""

import asyncio
from pathlib import Path
import sys
from typing import List, Dict, Any

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from llm.models.clients import LLMClient, LLMConfig


async def run_evaluations():
    """Run evaluation tests on the system."""
    print("🧪 Running evaluations...")
    
    # Initialize LLM client
    config = LLMConfig(provider="openai", model="gpt-3.5-turbo")
    client = LLMClient(config)
    
    # Sample evaluation questions
    questions = [
        "What is the main purpose of this application?",
        "How does the RAG system work?",
        "What are the key components?",
    ]
    
    results = []
    for question in questions:
        try:
            response = await client.generate(question)
            results.append({
                "question": question,
                "response": response,
                "status": "success"
            })
            print(f"✅ Evaluated: {question}")
        except Exception as e:
            results.append({
                "question": question,
                "response": None,
                "status": "error",
                "error": str(e)
            })
            print(f"❌ Error evaluating: {question} - {e}")
    
    # Print summary
    successful = len([r for r in results if r["status"] == "success"])
    total = len(results)
    print(f"\n📊 Evaluation Summary: {successful}/{total} successful")
    
    return results


if __name__ == "__main__":
    asyncio.run(run_evaluations())
'''

        with open(self.project_dir / "scripts" / "run_evals.py", "w") as f:
            f.write(eval_script_content)

    def create_envrc(self) -> None:
        """Create .envrc file for direnv."""
        print("Creating .envrc file...")

        envrc_content = f'''# direnv configuration for {self.project_name}
export PYTHONPATH="$PWD:$PYTHONPATH"

# Load environment variables from .env file if it exists
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

# Set project-specific environment variables
export PROJECT_NAME="{self.project_name}"
export PROJECT_TYPE="{self.project_type}"

# Add local bin to PATH for uv
export PATH="$PWD/.venv/bin:$PATH"

# LLM API keys (set these in .env file)
# export OPENAI_API_KEY="your-openai-key"
# export ANTHROPIC_API_KEY="your-anthropic-key"
# export GOOGLE_API_KEY="your-google-key"
'''

        with open(self.project_dir / ".envrc", "w") as f:
            f.write(envrc_content)

    def create_gitignore(self) -> None:
        """Create .gitignore file."""
        print("Creating .gitignore file...")

        gitignore_content = '''# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# C extensions
*.so

# Distribution / packaging
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
share/python-wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# PyInstaller
*.manifest
*.spec

# Installer logs
pip-log.txt
pip-delete-this-directory.txt

# Unit test / coverage reports
htmlcov/
.tox/
.nox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
*.py,cover
.hypothesis/
.pytest_cache/
cover/

# Translations
*.mo
*.pot

# Django stuff:
*.log
local_settings.py
db.sqlite3
db.sqlite3-journal

# Flask stuff:
instance/
.webassets-cache

# Scrapy stuff:
.scrapy

# Sphinx documentation
docs/_build/

# PyBuilder
.pybuilder/
target/

# Jupyter Notebook
.ipynb_checkpoints

# IPython
profile_default/
ipython_config.py

# pyenv
.python-version

# pipenv
Pipfile.lock

# poetry
poetry.lock

# pdm
.pdm.toml

# PEP 582
__pypackages__/

# Celery stuff
celerybeat-schedule
celerybeat.pid

# SageMath parsed files
*.sage.py

# Environments
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# Spyder project settings
.spyderproject
.spyproject

# Rope project settings
.ropeproject

# mkdocs documentation
/site

# mypy
.mypy_cache/
.dmypy.json
dmypy.json

# Pyre type checker
.pyre/

# pytype static type analyzer
.pytype/

# Cython debug symbols
cython_debug/

# PyCharm
.idea/

# VS Code
.vscode/

# macOS
.DS_Store

# Windows
Thumbs.db
ehthumbs.db
Desktop.ini

# Project specific
*.log
.env.local
.env.production
.env.staging
secrets/
config/local.py
node_modules/

# AI/LLM specific
data/vector/*
data/cache/*
!data/vector/.gitkeep
!data/cache/.gitkeep

# Model files
*.bin
*.safetensors
*.gguf
*.ggml

# Vector databases
chroma_db/
qdrant_data/
weaviate_data/

# API keys and secrets
.env
secrets.json
api_keys.txt
'''

        with open(self.project_dir / ".gitignore", "w") as f:
            f.write(gitignore_content)

    def create_readme(self) -> None:
        """Create README.md file."""
        print("Creating README.md file...")

        readme_content = f'''# {self.project_name}

A modern Python AI/LLM application with RAG capabilities, built with FastAPI and comprehensive tooling.

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- uv (for dependency management)
- direnv (for environment isolation)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd {self.project_name}
```

2. Activate the environment:
```bash
direnv allow
```

3. Install dependencies:
```bash
make setup
```

4. Start development server:
```bash
make dev
```

## 🛠️ Development

### Common Commands

```bash
# Start development environment
make dev

# Run tests
make test

# Format code
make format

# Type checking
make typecheck

# Run evaluations
make eval

# Security checks
make security

# Run all checks
make all
```

### Project Structure

```
{self.project_name}/
├── apps/                   # Application services
│   ├── api/               # FastAPI app (LLM gateway, RAG endpoints)
│   └── workers/           # async jobs, cron, batch evals
├── llm/                   # LLM components
│   ├── prompts/           # system/user prompt contracts
│   ├── tools/             # tool functions
│   ├── graphs/            # LangGraph graphs
│   └── models/            # LLM clients and selection
├── rag/                   # RAG components
│   ├── loaders/           # Document loaders
│   ├── splitters/         # Text chunking
│   ├── embeddings/        # Embedding models
│   ├── retrievers/        # Retrieval methods
│   └── evals/             # Evaluation metrics
├── data/                  # Data storage
│   ├── vector/            # Vector database files
│   └── cache/             # HTTP/model caches
└── tests/                 # Test suite
```

## 🧪 Testing

- **Unit Tests**: `make test`
- **Integration Tests**: `pytest tests/integration/`
- **Evaluations**: `make eval`

## 📚 Documentation

- API Documentation: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🔧 Configuration

Environment variables are managed through `.env` files and direnv. See `.envrc` for configuration options.

### Required Environment Variables

```bash
# LLM API Keys (set in .env file)
OPENAI_API_KEY=your-openai-key
ANTHROPIC_API_KEY=your-anthropic-key
GOOGLE_API_KEY=your-google-key
```

## 📦 Deployment

This project is containerized and ready for deployment. See `docker/` directory for configuration.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting: `make all`
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.
'''

        with open(self.project_dir / "README.md", "w") as f:
            f.write(readme_content)

    def create_test_files(self) -> None:
        """Create basic test files."""
        print("Creating test files...")

        # Create conftest.py
        conftest_content = '''"""
Pytest configuration and fixtures.
"""

import pytest
from fastapi.testclient import TestClient

from apps.api.main import app


@pytest.fixture
def client():
    """Test client fixture."""
    return TestClient(app)


@pytest.fixture
def sample_document():
    """Sample document for testing."""
    return {
        "content": "This is a sample document for testing.",
        "metadata": {"source": "test.txt", "type": "text"}
    }


@pytest.fixture
def sample_query():
    """Sample query for testing."""
    return "What is this document about?"
'''

        with open(self.project_dir / "tests" / "conftest.py", "w") as f:
            f.write(conftest_content)

        # Create basic tests
        test_api_content = '''"""
Tests for API endpoints.
"""

import pytest
from fastapi.testclient import TestClient


def test_root_endpoint(client: TestClient):
    """Test the root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "status" in data


def test_health_check(client: TestClient):
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "components" in data


def test_chat_endpoint(client: TestClient):
    """Test the chat endpoint."""
    response = client.get("/api/v1/chat")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data


def test_rag_endpoint(client: TestClient):
    """Test the RAG endpoint."""
    response = client.get("/api/v1/rag")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
'''

        with open(self.project_dir / "tests" / "test_api.py", "w") as f:
            f.write(test_api_content)

        # Create LLM tests
        test_llm_content = '''"""
Tests for LLM components.
"""

import pytest
from llm.models.clients import LLMClient, LLMConfig


def test_llm_config():
    """Test LLM configuration."""
    config = LLMConfig(provider="openai", model="gpt-3.5-turbo")
    assert config.provider == "openai"
    assert config.model == "gpt-3.5-turbo"
    assert config.temperature == 0.7


@pytest.mark.asyncio
async def test_llm_client():
    """Test LLM client."""
    config = LLMConfig(provider="openai", model="gpt-3.5-turbo")
    client = LLMClient(config)
    
    response = await client.generate("Hello, world!")
    assert isinstance(response, str)
    assert len(response) > 0
'''

        with open(self.project_dir / "tests" / "test_llm.py", "w") as f:
            f.write(test_llm_content)

    def initialize_uv(self) -> None:
        """Initialize uv project."""
        print("Initializing uv project...")
        
        try:
            # Change to project directory
            os.chdir(self.project_dir)
            
            # Initialize uv project
            subprocess.run(["uv", "init", "--no-readme"], check=True)
            
            # Install core dependencies
            subprocess.run(["uv", "add", "fastapi", "uvicorn[standard]", "pydantic"], check=True)
            subprocess.run(["uv", "add", "langchain", "langgraph", "llama-index"], check=True)
            subprocess.run(["uv", "add", "chromadb", "qdrant-client", "sentence-transformers"], check=True)
            
            # Install development dependencies
            subprocess.run(["uv", "add", "--dev", "pytest", "pytest-asyncio", "ruff", "mypy", "pre-commit"], check=True)
            
            print("✅ uv project initialized successfully")
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Error initializing uv project: {e}")
            sys.exit(1)

    def setup_pre_commit(self) -> None:
        """Set up pre-commit hooks."""
        print("Setting up pre-commit hooks...")
        
        try:
            subprocess.run(["pre-commit", "install"], check=True)
            print("✅ Pre-commit hooks installed successfully")
        except subprocess.CalledProcessError as e:
            print(f"❌ Error setting up pre-commit: {e}")

    def setup_direnv(self) -> None:
        """Set up direnv."""
        print("Setting up direnv...")
        
        try:
            subprocess.run(["direnv", "allow"], check=True)
            print("✅ direnv configured successfully")
        except subprocess.CalledProcessError as e:
            print(f"❌ Error setting up direnv: {e}")

    def create_docker_files(self) -> None:
        """Create Docker configuration files."""
        print("Creating Docker files...")

        # Dockerfile
        dockerfile_content = '''# Use Python 3.11 slim image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    gcc \\
    && rm -rf /var/lib/apt/lists/*

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Install Python dependencies
RUN pip install uv && uv sync --frozen

# Copy source code
COPY . .

# Expose port
EXPOSE 8000

# Run the application
CMD ["uv", "run", "uvicorn", "apps.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
'''

        with open(self.project_dir / "Dockerfile", "w") as f:
            f.write(dockerfile_content)

        # docker-compose.yml
        compose_content = '''version: '3.8'

services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - PYTHONPATH=/app
    volumes:
      - ./data:/app/data
    restart: unless-stopped

  chroma:
    image: chromadb/chroma:latest
    ports:
      - "8001:8000"
    volumes:
      - chroma_data:/chroma/chroma
    restart: unless-stopped

volumes:
  chroma_data:
'''

        with open(self.project_dir / "docker-compose.yml", "w") as f:
            f.write(compose_content)

    def setup(self) -> None:
        """Run the complete project setup."""
        print(f"🚀 Setting up {self.project_name} project...")
        
        # Create project structure
        self.create_project_structure()
        self.create_pyproject_toml()
        self.create_makefile()
        self.create_main_app()
        self.create_llm_components()
        self.create_rag_components()
        self.create_scripts()
        self.create_envrc()
        self.create_gitignore()
        self.create_readme()
        self.create_test_files()
        self.create_docker_files()
        
        # Initialize tools
        self.initialize_uv()
        self.setup_pre_commit()
        self.setup_direnv()
        
        print(f"\n✅ Project {self.project_name} created successfully!")
        print(f"\n📁 Project location: {self.project_dir.absolute()}")
        print("\n🚀 Next steps:")
        print(f"   cd {self.project_name}")
        print("   make dev")
        print("\n📚 Documentation available at: http://localhost:8000/docs")
        print("\n🔧 Available commands:")
        print("   make setup    - Install dependencies")
        print("   make dev      - Start development server")
        print("   make test     - Run tests")
        print("   make format   - Format code")
        print("   make eval     - Run evaluations")


def main():
    """Main function."""
    parser = argparse.ArgumentParser(description="Create a new Python AI/LLM project with modern tooling")
    parser.add_argument("project_name", help="Name of the project")
    parser.add_argument(
        "--type",
        choices=["ai", "api", "data"],
        default="ai",
        help="Type of project (default: ai)"
    )
    
    args = parser.parse_args()
    
    # Validate project name
    if not args.project_name.replace("-", "").replace("_", "").isalnum():
        print("❌ Project name must be alphanumeric (can contain hyphens and underscores)")
        sys.exit(1)
    
    # Create and setup project
    setup = ProjectSetup(args.project_name, args.type)
    setup.setup()


if __name__ == "__main__":
    main()
