
from pathlib import Path
import pymupdf

from app.core.config import get_settings


def load_pdf(file_path: str | Path) -> list[dict]:
    """
    Load a PDF and extract text page by page.

    Args:
        file_path: Path of the PDF file.

    Returns:
        A list of dictionaries containing extracted
        page text and metadata.
    """

    settings = get_settings()

    pdf_path = Path(file_path)

    # Check whether the file exists.
    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {pdf_path}"
        )

    # Check the file extension.
    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    # Check the file size.
    max_size_bytes = settings.max_upload_size_mb * 1024 * 1024

    if pdf_path.stat().st_size > max_size_bytes:
        raise ValueError("PDF exceeds the maximum allowed file size.")

    extracted_pages = []

    try:
        # Open the PDF document.
        with pymupdf.open(pdf_path) as pdf_document:

            # Check whether the PDF has pages.
            if pdf_document.page_count == 0:
                raise ValueError("PDF contains no pages.")

            # Extract text from every page.
            for page_index, page in enumerate(pdf_document):

                page_text = page.get_text("text").strip()

                # Skip pages without extractable text.
                if not page_text:
                    continue

                extracted_pages.append({
                    "filename": pdf_path.name,
                    "page": page_index + 1,
                    "text": page_text
                })

    except pymupdf.FileDataError as exc:
        raise ValueError("The PDF file is corrupted or invalid.") from exc

    # Reject PDFs that contain no extractable text.
    if not extracted_pages:
        raise ValueError(
            "No extractable text found in the PDF. "
            "The document may be scanned or image-based."
        )

    return extracted_pages
