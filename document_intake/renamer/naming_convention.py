import os
from ..config import PROCESSED_DIR

def build_output_path(metadata: dict) -> str:
    filename = metadata["final_filename"]
    return os.path.join(PROCESSED_DIR, filename)
