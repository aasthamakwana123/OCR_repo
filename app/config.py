import os
from pathlib import Path

from dotenv import load_dotenv
import pytesseract

BASE_DIR = Path(__file__).resolve().parent.parent

ENV_FILE = BASE_DIR / ".env"
load_dotenv(ENV_FILE)

TESSERACT_CMD = os.getenv(
    "TESSERACT_CMD", r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

def configure_tesseract():
    if not Path(TESSERACT_CMD).is_file():
        raise FileNotFoundError(
            f"Tesseract executable not found: {TESSERACT_CMD}"
        )

    pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD
    return True

UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".webp"}

MAX_FILE_SIZE = 10 * 1024 * 1024
OCR_LANGUAGE = "eng"