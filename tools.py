## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from pypdf import PdfReader

def read_pdf_text(path: str = 'data/sample.pdf') -> str:
    """Read and return plain text from a PDF file.

    Args:
        path: Path to the PDF file.

    Returns:
        Full extracted text content.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"PDF not found at path: {path}")

    reader = PdfReader(path)
    pages_text = []
    for page in reader.pages:
        try:
            text = page.extract_text() or ""
        except Exception:
            text = ""
        pages_text.append(text.strip())

    # Join and normalize whitespace lightly
    full_text = "\n".join([t for t in pages_text if t])
    while "\n\n\n" in full_text:
        full_text = full_text.replace("\n\n\n", "\n\n")
    return full_text.strip()
