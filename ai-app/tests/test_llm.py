"""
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
