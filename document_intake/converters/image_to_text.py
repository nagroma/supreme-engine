import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageOps
import piexif
from PyPDF2 import PdfReader


def normalize_image(path: str, temp_dir: str) -> str:
    """
    Fully normalize iPhone JPEGs by:
      - Removing ALL EXIF (including Apple MakerNote preview)
      - Removing orientation metadata
      - Removing embedded thumbnails
      - Converting to PNG (no EXIF, no previews)
    """

    img = Image.open(path)

    # Apply EXIF orientation correction
    img = ImageOps.exif_transpose(img)

    # Convert to RGB
    img = img.convert("RGB")

    # Remove ALL EXIF metadata (this strips Apple MakerNote preview)
    try:
        piexif.remove(path)
    except Exception:
        pass  # If removal fails, we still proceed with PNG conversion

    # Save as PNG in a temporary directory
    clean_path = Path(temp_dir) / (Path(path).stem + "_clean.png")
    img.save(clean_path, "PNG")

    return str(clean_path)


def ocr_with_ocrmypdf(clean_image_path: str, temp_dir: str) -> str:
    """
    Run OCRmyPDF on the cleaned PNG image and extract text.
    """
    temp_pdf = Path(temp_dir) / "ocr_image_temp.pdf"

    cmd = [
        "ocrmypdf",
        "--force-ocr",
        "--rotate-pages",
        "--deskew",
        "--image-dpi", "300",
        "--optimize", "0",
        clean_image_path,
        str(temp_pdf)
    ]

    subprocess.run(cmd, check=True)

    reader = PdfReader(str(temp_pdf))
    parts = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(parts)


def image_to_text(path: str) -> str:
    """
    Full pipeline:
      1. Normalize image (strip ALL EXIF, including MakerNote preview)
      2. OCR using OCRmyPDF
      3. Return clean text
    """
    with tempfile.TemporaryDirectory() as temp_dir:
        clean_image = normalize_image(path, temp_dir)
        text = ocr_with_ocrmypdf(clean_image, temp_dir)
    return text
