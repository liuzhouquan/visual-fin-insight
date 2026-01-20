"""
Project configuration placeholders.
Fill values when wiring actual services and models.
"""
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

# Vector stores / collections
TEXT_COLLECTION = "text_collection"
IMAGE_COLLECTION = "image_collection"

# Models (replace with real names/versions)
TEXT_EMBED_MODEL = "nomic-embed-text-v1.5"  # TODO: adjust
VISION_EMBED_MODEL = "nomic-embed-vision-v1.5"  # TODO: adjust
LLM_MODEL = "qwen-max"  # TODO: adjust
VLM_MODEL = "qwen-vl-max"  # TODO: adjust

# API keys and endpoints
LLM_API_KEY = ""  # TODO: set via env or secrets manager
VLM_API_KEY = ""  # TODO: set via env or secrets manager
LLM_BASE_URL = ""  # TODO: optional override
VLM_BASE_URL = ""  # TODO: optional override

# Chunking / ingestion
CHILD_CHUNK_SIZE = 256
CHILD_CHUNK_OVERLAP = 50

# PDF / image processing
PDF_DPI = 300
MAX_IMAGE_MB = 5

# Misc flags
DEBUG = False
