"""
Tests for API endpoints.
"""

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
