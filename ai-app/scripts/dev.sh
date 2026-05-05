#!/bin/bash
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
