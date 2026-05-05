"""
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
