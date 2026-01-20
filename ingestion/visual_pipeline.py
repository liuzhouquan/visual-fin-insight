"""
Visual ingestion pipeline (placeholder).
Goal: extract charts/images from PDFs, generate captions (optional), and push to image vector store.
"""
from typing import List, Any

class VisualPipeline:
    """Pipeline to ingest visual content (charts/images) from documents."""

    def __init__(self):
        # TODO: inject figure extractor, captioner (VLM), and vector store client
        pass

    def process_file(self, path: str) -> List[Any]:
        """Extract figures/images from a file and return image nodes with metadata (page, title, bbox)."""
        raise NotImplementedError

    def process_dir(self, dir_path: str) -> List[Any]:
        """Batch process directory of files."""
        raise NotImplementedError
