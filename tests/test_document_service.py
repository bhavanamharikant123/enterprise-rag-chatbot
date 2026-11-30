
from pathlib import Path

import pytest

from app.services.document_service import process_document


SAMPLE_PDF = Path("data/raw/Sample Employee data.pdf")


def test_document_processing_successfully():

    chunks = process_document(
        pdf_path=SAMPLE_PDF,
        document_id="test123"
    )

    assert isinstance(chunks, list)
    assert len(chunks) > 0

    first_chunk = chunks[0]

    assert first_chunk["document_id"] == "test123"
    assert first_chunk["filename"] == SAMPLE_PDF.name
    assert first_chunk["page"] >= 1
    assert first_chunk["text"].strip() != ""


def test_document_processing_invalid_id():

    with pytest.raises(ValueError):
        process_document(
            pdf_path=SAMPLE_PDF,
            document_id=""
        )


def test_document_processing_missing_pdf():

    with pytest.raises(FileNotFoundError):
        process_document(
            pdf_path="data/raw/missing.pdf",
            document_id="test123"
        )
