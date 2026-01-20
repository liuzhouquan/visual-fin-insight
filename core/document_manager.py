"""
Document manager (placeholder).
"""
from typing import List, Any

class DocumentManager:
    def __init__(self):
        # TODO: wire ingestion pipelines
        pass

    def add_documents(self, paths: List[str]) -> List[Any]:
        """Ingest documents and return node objects."""
        raise NotImplementedError

    def clear(self):
        """Optional cleanup of stored data."""
        raise NotImplementedError
