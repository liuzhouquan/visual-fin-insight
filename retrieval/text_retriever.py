"""
Text retriever (placeholder).
Goal: hybrid retrieval (dense + sparse) and rerank, returning text chunks with metadata.
"""
from typing import List, Dict, Any

class TextRetriever:
    def __init__(self):
        # TODO: inject vector store, reranker
        pass

    def retrieve(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """Return text hits with metadata."""
        raise NotImplementedError
