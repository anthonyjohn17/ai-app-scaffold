"""
Embedding models and providers.
"""

from typing import List, Union

import numpy as np
from sentence_transformers import SentenceTransformer


class EmbeddingProvider:
    """Base class for embedding providers."""

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def encode(self, texts: Union[str, List[str]]) -> np.ndarray:
        """Encode texts to embeddings."""
        return self.model.encode(texts)

    def encode_single(self, text: str) -> List[float]:
        """Encode a single text to embedding."""
        return self.model.encode(text).tolist()
