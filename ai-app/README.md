# test-ai-app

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
cd test-ai-app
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
test-ai-app/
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
