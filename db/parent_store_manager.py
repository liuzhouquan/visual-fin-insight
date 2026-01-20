"""
Parent store manager (placeholder).
Goal: store/retrieve parent chunks (longer context) on disk.
"""
from typing import List, Dict, Any

class ParentStoreManager:
    def __init__(self, store_path: str = "parent_store"):
        # TODO: set up storage path
        self.store_path = store_path

    def save_many(self, parents: List[Dict[str, Any]]) -> None:
        """Persist parent chunks (id, content, metadata)."""
        raise NotImplementedError

    def load_many(self, parent_ids: List[str]) -> List[Dict[str, Any]]:
        """Load parent chunks by ids."""
        raise NotImplementedError
