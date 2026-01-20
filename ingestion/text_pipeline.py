"""
Text ingestion pipeline (placeholder).
Goal: parse PDFs, extract text, chunk, and push to text vector store.
"""
from typing import List, Any

class TextPipeline:
    """Pipeline to ingest textual content from PDF/HTML/etc."""

    def __init__(self):
        # TODO: inject parsers, chunkers, and vector store client
        pass

    def process_file(self, path: str) -> List[Any]:
        """Parse a single file and return text nodes with metadata.
        TODO: implement with unstructured or similar, keep page/section metadata.
        """
        raise NotImplementedError

    def process_dir(self, dir_path: str) -> List[Any]:
        """Batch process directory of files."""
        raise NotImplementedError
