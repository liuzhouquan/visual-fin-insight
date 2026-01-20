"""
Vector DB manager (placeholder).
Goal: manage Qdrant collections for text and image embeddings.
"""
from typing import Any

class VectorDbManager:
    def __init__(self):
        # TODO: init Qdrant client and embedding models
        pass

    def create_collections(self):
        """Create text and image collections if missing."""
        raise NotImplementedError

    def get_text_collection(self) -> Any:
        """Return text collection handle."""
        raise NotImplementedError

    def get_image_collection(self) -> Any:
        """Return image collection handle."""
        raise NotImplementedError
