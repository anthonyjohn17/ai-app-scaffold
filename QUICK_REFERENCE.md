# Quick Reference Guide

Essential commands and configurations for modern Python development.

## 🚀 Project Setup

### **Create New Project**
```bash
# Automated setup
python scripts/setup_project.py my-project --type api

# Manual setup
mkdir my-project && cd my-project
uv init
direnv allow
uv add fastapi uvicorn pydantic
uv add --dev pytest ruff mypy pre-commit
pre-commit install
```

### **Common Commands**
```bash
# Run development server
uv run uvicorn src.project_name.main:app --reload

# Run tests
uv run pytest

# Run linting
uv run ruff check .
uv run ruff format .

# Run type checking
uv run mypy src/

# Install dependencies
uv add package-name
uv add --dev package-name

# Update dependencies
uv lock --upgrade
```

## 🛠️ Tool Configuration

### **pyproject.toml Essentials**
```toml
[project]
name = "project-name"
version = "0.1.0"
requires-python = ">=3.9"
dependencies = [
    "fastapi>=0.104.0",
    "pydantic>=2.5.0",
    "uvicorn[standard]>=0.24.0",
]

[project.optional-dependencies]
dev = ["pytest", "ruff", "mypy", "pre-commit"]
ai = ["langchain", "langgraph", "chromadb"]
data = ["pandas", "numpy", "scikit-learn"]

[tool.ruff]
target-version = "py39"
line-length = 88
select = ["E", "W", "F", "I", "N", "UP", "B", "C4", "ARG", "SIM", "TCH"]

[tool.mypy]
python_version = "3.9"
disallow_untyped_defs = true
warn_return_any = true

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = ["-v", "--tb=short"]
```

### **.envrc Configuration**
```bash
export PYTHONPATH="$PWD/src:$PYTHONPATH"
export PROJECT_ENV="development"

# Load secrets (if using Doppler)
if command -v doppler &> /dev/null; then
    eval "$(doppler run --)"
fi
```

## 📁 Project Structure

```
project/
├── src/
│   └── project_name/
│       ├── main.py          # App entry point
│       ├── api/             # API routes
│       ├── core/            # Business logic
│       ├── models/          # Data models
│       └── utils/           # Utilities
├── tests/
│   ├── conftest.py          # Pytest config
│   ├── unit/                # Unit tests
│   └── integration/         # Integration tests
├── pyproject.toml           # Project config
├── .pre-commit-config.yaml  # Pre-commit hooks
├── .envrc                   # Environment config
└── README.md               # Documentation
```

## 🔧 Development Workflow

### **Daily Commands**
```bash
# Start development
cd project-name
direnv allow  # If not already done

# Run development server
uv run uvicorn src.project_name.main:app --reload

# In another terminal - run tests
uv run pytest

# Check code quality
uv run ruff check .
uv run mypy src/

# Format code
uv run ruff format .
```

### **Git Workflow**
```bash
# Pre-commit hooks run automatically
git add .
git commit -m "feat: add new feature"

# Manual pre-commit run
pre-commit run --all-files
```

## 🧪 Testing

### **Test Commands**
```bash
# Run all tests
uv run pytest

# Run specific test file
uv run pytest tests/test_main.py

# Run with coverage
uv run pytest --cov=src

# Run specific test
uv run pytest tests/test_main.py::test_function

# Run integration tests only
uv run pytest -m integration

# Run slow tests
uv run pytest -m "not slow"
```

### **Test Structure**
```python
# tests/conftest.py
import pytest
from fastapi.testclient import TestClient

@pytest.fixture
def client():
    return TestClient(app)

# tests/test_main.py
def test_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
```

## 🔒 Security

### **Security Commands**
```bash
# Check for vulnerabilities
uv audit

# Security scan with safety
safety check

# Bandit security scan
bandit -r src/
```

### **Secrets Management**
```bash
# Doppler
doppler secrets set API_KEY="your-key"
doppler run -- your-command

# 1Password CLI
op item get "Project Secret" --fields label=password
```

## 📊 Monitoring

### **Health Check Endpoint**
```python
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0"
    }
```

### **Logging Configuration**
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

## 🚀 Deployment

### **Docker Commands**
```bash
# Build image
docker build -t project-name .

# Run container
docker run -p 8000:8000 project-name

# With docker-compose
docker-compose up --build
```

### **Production Commands**
```bash
# Install production dependencies only
uv sync --production

# Run with gunicorn
uv run gunicorn src.project_name.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

## 🔄 Maintenance

### **Regular Updates**
```bash
# Update dependencies
uv lock --upgrade

# Update pre-commit hooks
pre-commit autoupdate

# Security audit
uv audit
safety check
```

### **Code Quality**
```bash
# Full quality check
uv run ruff check .
uv run mypy src/
uv run pytest --cov=src

# Generate coverage report
uv run pytest --cov=src --cov-report=html
```

## 🎯 VSCode/Cursor Extensions

### **Essential Extensions**
- Python
- Pylance
- Ruff
- Jupyter
- GitLens
- Makefile Tools
- YAML
- REST Client
- Docker
- Even Better TOML
- Error Lens

### **Settings.json**
```json
{
    "python.defaultInterpreterPath": "./.venv/bin/python",
    "python.linting.enabled": true,
    "python.linting.ruffEnabled": true,
    "python.formatting.provider": "ruff",
    "python.analysis.typeCheckingMode": "basic",
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
        "source.organizeImports": true
    }
}
```

## 🚨 Troubleshooting

### **Common Issues**

**uv not found:**
```bash
pip install uv
```

**direnv not working:**
```bash
# Add to ~/.zshrc or ~/.bashrc
eval "$(direnv hook zsh)"  # or bash
```

**Pre-commit hooks failing:**
```bash
pre-commit run --all-files
# Fix issues, then commit again
```

**Import errors:**
```bash
# Check PYTHONPATH
echo $PYTHONPATH

# Ensure .envrc is loaded
direnv allow
```

**Type checking errors:**
```bash
# Run mypy with more details
uv run mypy src/ --show-error-codes
```

## 📚 Useful Resources

- [uv Documentation](https://docs.astral.sh/uv/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Ruff Documentation](https://docs.astral.sh/ruff/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Pre-commit Documentation](https://pre-commit.com/)

## 🎯 Performance Tips

- Use `uv` instead of `pip` for 10-100x faster dependency resolution
- Use `ruff` instead of `flake8 + black + isort` for faster linting
- Use `polars` instead of `pandas` for large datasets
- Use async/await with FastAPI for better performance
- Use `pytest-xdist` for parallel test execution

This quick reference covers the most common commands and configurations you'll need for daily development with this modern Python stack.
