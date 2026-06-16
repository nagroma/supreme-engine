from .call_copilot import extract_metadata_with_copilot

def get_metadata(document_text: str) -> dict:
    return extract_metadata_with_copilot(document_text)
