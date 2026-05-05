# Python Project Best Practices Guide

A comprehensive guide for building and maintaining Python projects with modern tooling.

## 🎯 When to Use This Stack

### **Absolutely Worth Installing as Foundation:**
- **uv**: Revolutionary Python package manager - significantly faster than pip/poetry
- **ruff + mypy**: Industry standard for linting and type checking
- **pre-commit**: Essential for code quality automation
- **direnv**: Great for project isolation
- **FastAPI + pydantic**: Modern, fast API development
- **pytest**: Comprehensive testing framework

### **Install Based on Project Type:**

#### **For Web APIs & Microservices:**
```bash
# Core dependencies
uv add fastapi uvicorn pydantic httpx tenacity

# Development
uv add --dev pytest-asyncio httpx
```

#### **For AI/ML Applications:**
```bash
# Core AI stack
uv add langchain langgraph llama-index

# Vector databases
uv add chromadb qdrant-client weaviate-client

# Structured outputs
uv add guardrails-ai outlines dspy-ai
```

#### **For Data Science:**
```bash
# Data manipulation
uv add pandas polars numpy

# Machine learning
uv add scikit-learn

# Visualization
uv add matplotlib plotly

# Jupyter
uv add jupyter ipykernel
```

## 🏗️ Project Setup Best Practices

### 1. **Project Initialization**

```bash
# Use the automated setup script
python scripts/setup_project.py my-awesome-project --type api

# Or manual setup
mkdir my-project && cd my-project
uv init
direnv allow
```

### 2. **Dependency Management Strategy**

```toml
# pyproject.toml - Use optional dependencies for different use cases
[project.optional-dependencies]
dev = ["pytest", "ruff", "mypy", "pre-commit"]
ai = ["langchain", "langgraph", "chromadb"]
data = ["pandas", "numpy", "scikit-learn"]
docs = ["mkdocs", "mkdocs-material"]
```

### 3. **Environment Isolation**

```bash
# .envrc - Project-specific environment
export PYTHONPATH="$PWD/src:$PYTHONPATH"
export PROJECT_ENV="development"

# Load secrets from Doppler/1Password
if command -v doppler &> /dev/null; then
    eval "$(doppler run --)"
fi
```

## 📁 File Organization Best Practices

### **Recommended Structure:**
```
project/
├── src/
│   └── project_name/
│       ├── __init__.py
│       ├── main.py              # Application entry point
│       ├── api/                 # API routes and endpoints
│       │   ├── __init__.py
│       │   ├── v1/              # API versioning
│       │   └── dependencies.py  # Shared dependencies
│       ├── core/                # Business logic
│       │   ├── __init__.py
│       │   ├── config.py        # Configuration management
│       │   └── exceptions.py    # Custom exceptions
│       ├── models/              # Data models
│       │   ├── __init__.py
│       │   ├── domain.py        # Domain models
│       │   └── schemas.py       # Pydantic schemas
│       ├── services/            # External service integrations
│       │   ├── __init__.py
│       │   └── external_api.py
│       └── utils/               # Utility functions
│           ├── __init__.py
│           ├── logging.py
│           └── helpers.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py              # Pytest configuration
│   ├── unit/                    # Unit tests
│   ├── integration/             # Integration tests
│   └── fixtures/                # Test data
├── docs/                        # Documentation
├── scripts/                     # Build/deployment scripts
└── docker/                      # Docker configuration
```

### **Key Principles:**
- **Separation of Concerns**: API, business logic, data models in separate modules
- **Dependency Injection**: Use FastAPI's dependency injection for shared resources
- **Configuration Management**: Centralized configuration with environment-specific overrides
- **Error Handling**: Consistent error handling patterns across the application

## 🔧 Configuration Management

### **Environment-Based Configuration:**

```python
# src/project_name/core/config.py
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Database
    database_url: str = "sqlite:///./test.db"
    
    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    debug: bool = False
    
    # External services
    external_api_key: Optional[str] = None
    external_api_url: str = "https://api.example.com"
    
    # Security
    secret_key: str = "your-secret-key"
    access_token_expire_minutes: int = 30
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
```

### **Secrets Management:**

```bash
# Using Doppler
doppler secrets set DATABASE_URL="postgresql://user:pass@localhost/db"
doppler secrets set EXTERNAL_API_KEY="your-api-key"

# Using 1Password CLI
op item get "Project API Key" --fields label=password
```

## 🧪 Testing Strategy

### **Test Organization:**

```python
# tests/conftest.py
import pytest
from fastapi.testclient import TestClient
from src.project_name.main import app

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture
def sample_user():
    return {
        "id": 1,
        "email": "test@example.com",
        "name": "Test User"
    }

# tests/unit/test_services.py
def test_user_service_create_user(sample_user):
    # Unit test for business logic
    pass

# tests/integration/test_api.py
def test_create_user_api(client, sample_user):
    # Integration test for API endpoints
    response = client.post("/users/", json=sample_user)
    assert response.status_code == 201
```

### **Testing Best Practices:**
- **Unit Tests**: Test business logic in isolation
- **Integration Tests**: Test API endpoints and database interactions
- **Property-Based Testing**: Use hypothesis for edge case discovery
- **Test Coverage**: Aim for 80%+ coverage on business logic
- **Test Data**: Use factories and fixtures for consistent test data

## 🔒 Security Best Practices

### **Input Validation:**
```python
from pydantic import BaseModel, EmailStr, validator
from typing import Optional

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    name: str
    
    @validator('password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters')
        return v
```

### **Authentication & Authorization:**
```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    # Implement JWT token validation
    pass
```

### **Dependency Security:**
```bash
# Regular security audits
uv audit
safety check
```

## 📊 Monitoring & Observability

### **Structured Logging:**
```python
import logging
import json
from datetime import datetime

class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
        }
        return json.dumps(log_entry)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

### **Health Checks:**
```python
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0",
        "dependencies": {
            "database": "healthy",
            "external_api": "healthy"
        }
    }
```

## 🚀 Deployment Best Practices

### **Docker Configuration:**
```dockerfile
# Multi-stage build for production
FROM python:3.11-slim as builder

WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN pip install uv && uv sync --frozen

FROM python:3.11-slim as runtime
WORKDIR /app
COPY --from=builder /app/.venv /app/.venv
COPY src/ ./src/

ENV PATH="/app/.venv/bin:$PATH"
EXPOSE 8000

CMD ["uvicorn", "src.project_name.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### **CI/CD Pipeline:**
```yaml
# .github/workflows/ci.yml
name: CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install uv
        run: pip install uv
      
      - name: Install dependencies
        run: uv sync
      
      - name: Run tests
        run: uv run pytest
      
      - name: Run linting
        run: uv run ruff check .
      
      - name: Run type checking
        run: uv run mypy src/
```

## 🔄 Maintenance Best Practices

### **Regular Updates:**
```bash
# Update dependencies
uv lock --upgrade

# Security audit
uv audit

# Update pre-commit hooks
pre-commit autoupdate
```

### **Code Quality Monitoring:**
```bash
# Run all quality checks
uv run ruff check .
uv run mypy src/
uv run pytest --cov=src

# Generate coverage report
uv run pytest --cov=src --cov-report=html
```

### **Documentation Maintenance:**
- Keep README.md updated with setup instructions
- Document API changes in CHANGELOG.md
- Use type hints as documentation
- Maintain up-to-date docstrings

## 🎯 Tool Selection Guidelines

### **When to Use Each Tool:**

| Tool | Use Case | When to Skip |
|------|----------|--------------|
| **uv** | All Python projects | Never - it's the future of Python packaging |
| **FastAPI** | Web APIs, microservices | Simple scripts, CLI tools |
| **LangChain** | AI applications with RAG | Simple ML models, basic AI |
| **pandas** | Data analysis, ETL | Simple data processing, real-time streaming |
| **pytest** | All projects | Never - testing is essential |
| **ruff** | All projects | Never - code quality is important |
| **mypy** | Projects with multiple developers | Simple scripts, prototypes |

### **Performance Considerations:**
- **uv**: 10-100x faster than pip for dependency resolution
- **FastAPI**: One of the fastest Python web frameworks
- **polars**: 10-100x faster than pandas for large datasets
- **ruff**: 10-100x faster than flake8 + black + isort

### **Scalability Considerations:**
- **Microservices**: Use FastAPI with async/await
- **Data Processing**: Use polars for large datasets
- **AI/ML**: Use LangGraph for complex workflows
- **APIs**: Use FastAPI with proper dependency injection

## 🚨 Common Pitfalls to Avoid

### **1. Over-Engineering**
- Don't add tools you don't need
- Start simple and add complexity as needed
- Focus on solving the actual problem

### **2. Ignoring Type Safety**
- Always use type hints in production code
- Configure mypy strictly
- Use pydantic for data validation

### **3. Poor Error Handling**
- Don't catch all exceptions
- Use specific exception types
- Log errors with context

### **4. Security Neglect**
- Never hardcode secrets
- Always validate input
- Use HTTPS in production
- Regular dependency updates

### **5. Testing Gaps**
- Don't skip integration tests
- Test error conditions
- Use property-based testing for edge cases

## 📈 Scaling Your Setup

### **For Small Projects (< 1000 LOC):**
- Basic FastAPI setup
- Simple testing with pytest
- Basic linting with ruff

### **For Medium Projects (1000-10000 LOC):**
- Add comprehensive type checking
- Implement integration tests
- Add monitoring and logging

### **For Large Projects (> 10000 LOC):**
- Microservices architecture
- Comprehensive CI/CD pipeline
- Advanced monitoring and observability
- Automated security scanning

This setup provides a solid foundation that scales from simple scripts to complex microservices while maintaining code quality and developer productivity.
