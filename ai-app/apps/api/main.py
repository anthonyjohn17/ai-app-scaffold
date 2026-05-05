"""
Main FastAPI application for AI/LLM gateway and RAG endpoints.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="test-ai-app",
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
    return {"message": "Hello from test-ai-app!", "status": "running"}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "test-ai-app",
        "version": "0.1.0",
        "components": {
            "api": "healthy",
            "llm": "healthy",
            "rag": "healthy"
        }
    }


@app.get("/api/v1/chat")
async def chat_endpoint():
    """Chat endpoint for LLM interactions."""
    return {"message": "Chat endpoint - coming soon!"}


@app.get("/api/v1/rag")
async def rag_endpoint():
    """RAG endpoint for retrieval-augmented generation."""
    return {"message": "RAG endpoint - coming soon!"}


def main():
    """Main function for running the application."""
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


if __name__ == "__main__":
    main()
