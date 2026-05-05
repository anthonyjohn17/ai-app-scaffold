#!/usr/bin/env python3
"""
Script to index documents for RAG system.
"""

import asyncio
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

import chromadb

from rag.embeddings.providers import EmbeddingProvider
from rag.loaders.loaders import TextLoader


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
