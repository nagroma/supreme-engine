import os

def detect_filetype(path: str) -> str:
    ext = os.path.splitext(path)[1].lower()
    if ext in [".pdf"]:
        return "pdf"
    if ext in [".docx"]:
        return "word"
    if ext in [".xlsx"]:
        return "excel"
    if ext in [".jpg", ".jpeg", ".png"]:
        return "image"
    if ext in [".eml"]:
        return "eml"
    if ext in [".txt"]:
        return "text"
    return "unknown"
