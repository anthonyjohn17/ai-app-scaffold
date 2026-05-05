"""
Document loaders for different file types.
"""

from typing import Any, Dict, List


class BaseLoader:
    """Base class for document loaders."""

    def load(self, file_path: str) -> List[Dict[str, Any]]:
        """Load documents from file."""
        raise NotImplementedError


class TextLoader(BaseLoader):
    """Loader for plain text files."""

    def load(self, file_path: str) -> List[Dict[str, Any]]:
        with open(file_path, encoding="utf-8") as f:
            content = f.read()
        return [{"content": content, "metadata": {"source": file_path}}]


class MarkdownLoader(BaseLoader):
    """Loader for Markdown files."""

    def load(self, file_path: str) -> List[Dict[str, Any]]:
        # Implementation would parse markdown
        with open(file_path, encoding="utf-8") as f:
            content = f.read()
        return [{"content": content, "metadata": {"source": file_path, "type": "markdown"}}]
