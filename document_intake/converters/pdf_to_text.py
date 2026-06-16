import subprocess
import tempfile
from pathlib import Path

from PyPDF2 import PdfReader


def ocr_pdf_with_ocrmypdf(pdf_path: str, temp_dir: str) -> str:
    temp_pdf = Path(temp_dir) / "ocr_pdf_temp.pdf"
    cmd = [
        "ocrmypdf",
        "--force-ocr",
        "--rotate-pages",
        "--deskew",
        "--image-dpi",
        "300",
        "--optimize",
        "0",
        pdf_path,
        str(temp_pdf),
    ]
    subprocess.run(cmd, check=True)

    reader = PdfReader(str(temp_pdf))
    parts = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(parts)


def pdf_to_text(path: str) -> str:
    reader = PdfReader(path)
    parts = []
    for page in reader.pages:
        parts.append(page.extract_text() or "")
    text = "\n".join(parts)

    if text.strip():
        return text

    with tempfile.TemporaryDirectory() as temp_dir:
        return ocr_pdf_with_ocrmypdf(path, temp_dir)
