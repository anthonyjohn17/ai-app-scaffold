#!/usr/bin/env python3
"""
Script to run evaluations on the RAG system.
"""

import asyncio
import sys
from pathlib import Path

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
    print(f"📊 Evaluation Summary: {successful}/{total} successful")

    return results


if __name__ == "__main__":
    asyncio.run(run_evaluations())
