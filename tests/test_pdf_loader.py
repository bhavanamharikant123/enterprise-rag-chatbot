
from pathlib import Path
import pytest

from app.ingestion.pdf_loader import load_pdf


SAMPLE_PDF = Path("data/raw/Sample Employee data.pdf")


def test_pdf_load_successfully():

    pages = load_pdf(SAMPLE_PDF)

    assert isinstance(pages, list)
    assert len(pages) > 0

    first_page = pages[0]

    assert first_page["filename"] == SAMPLE_PDF.name
    assert first_page["page"] == 1
    assert isinstance(first_page["text"], str)
    assert len(first_page["text"]) > 0


def test_pdf_file_not_found():

    with pytest.raises(FileNotFoundError):
        load_pdf("data/raw/non_existing.pdf")


def test_invalid_file_extension(tmp_path):

    invalid_file = tmp_path / "sample.txt"
    invalid_file.write_text("This is not a PDF.")

    with pytest.raises(ValueError, match="Only PDF"):
        load_pdf(invalid_file)
