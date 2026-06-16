import os
import json
import shutil
from time import sleep

from .config import INCOMING_DIR, IN_PROCESS_DIR, PROCESSED_DIR
from .utils.filetype_detection import detect_filetype
from .utils.logging_utils import log_info, log_error
from .utils.text_cleanup import cleanup_text

from .converters.pdf_to_text import pdf_to_text
from .converters.word_to_text import word_to_text
from .converters.excel_to_text import excel_to_text
from .converters.image_to_text import image_to_text
from .converters.eml_to_text import eml_to_text

from .renamer.naming_convention import build_output_path

METADATA_PATH = os.path.join(os.path.dirname(__file__), "metadata", "metadata_template.json")

def make_extracted_text_path(path: str) -> str:
    os.makedirs(IN_PROCESS_DIR, exist_ok=True)
    base_name = os.path.splitext(os.path.basename(path))[0]
    return os.path.join(IN_PROCESS_DIR, f"{base_name}.txt")

def convert_to_text(path: str, filetype: str) -> str:
    if filetype == "pdf":
        return pdf_to_text(path)
    if filetype == "word":
        return word_to_text(path)
    if filetype == "excel":
        return excel_to_text(path)
    if filetype == "image":
        return image_to_text(path)
    if filetype == "eml":
        return eml_to_text(path)
    if filetype == "text":
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    raise ValueError(f"Unsupported filetype: {filetype}")

def normalize_metadata(metadata: dict) -> dict:
    """Ensure required fields have defaults for unknown values."""
    if not metadata.get("date") or metadata.get("date").strip() == "":
        metadata["date"] = "UnknownDate"
    return metadata

def wait_for_metadata():
    print("\nWaiting for metadata…")
    print("Open metadata_template.json in VS Code, ask Claude Code to fill it in, then save the file.")
    print("The system will detect when the file is updated.\n")

    last_size = os.path.getsize(METADATA_PATH)

    while True:
        sleep(1)
        new_size = os.path.getsize(METADATA_PATH)
        if new_size != last_size:
            with open(METADATA_PATH, "r", encoding="utf-8") as f:
                try:
                    data = json.load(f)
                    if all(data.values()):
                        return normalize_metadata(data)
                except:
                    pass

def cleanup_in_process_dir():
    if os.path.isdir(IN_PROCESS_DIR):
        shutil.rmtree(IN_PROCESS_DIR)
    os.makedirs(IN_PROCESS_DIR, exist_ok=True)


def process_file(path: str):
    try:
        log_info(f"Processing file: {path}")
        filetype = detect_filetype(path)
        if filetype == "unknown":
            log_error(f"Unknown filetype: {path}")
            return

        raw_text = convert_to_text(path, filetype)
        cleaned_text = cleanup_text(raw_text)

        extracted_text_path = make_extracted_text_path(path)
        with open(extracted_text_path, "w", encoding="utf-8") as f:
            f.write(cleaned_text)

        print(f"\nExtracted text saved to: {extracted_text_path}")
        print("Open this file in VS Code and ask Claude Code to extract metadata.\n")

        metadata = wait_for_metadata()
        output_path = build_output_path(metadata)

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(cleaned_text)

        # Remove extracted text after successful processing
        if os.path.exists(extracted_text_path):
            os.remove(extracted_text_path)

        log_info(f"Saved processed file: {output_path}")
        print(f"Processed file saved as: {output_path}\n")

    except Exception as e:
        log_error(f"Error processing {path}: {e}")

def main():
    cleanup_in_process_dir()

    for entry in os.scandir(INCOMING_DIR):
        if entry.is_file():
            process_file(entry.path)

if __name__ == "__main__":
    main()
