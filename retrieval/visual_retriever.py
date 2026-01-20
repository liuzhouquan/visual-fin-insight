"""
Visual retriever (placeholder).
Goal: retrieve relevant images/charts given a text query using vision embeddings.
"""
from typing import List, Dict, Any

class VisualRetriever:
    def __init__(self):
        # TODO: inject image vector store
        pass

    def retrieve(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """Return image hits with metadata (page, title, source, score)."""
        raise NotImplementedError
