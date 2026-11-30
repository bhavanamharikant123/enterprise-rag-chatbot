
import pytest

from app.ingestion.chunker import split_pages_into_chunks


def test_chunking_generates_chunks():

    pages = [
        {
            "filename": "policy.pdf",
            "page": 1,
            "text": "Employee policy information. " * 100
        }
    ]

    chunks = split_pages_into_chunks(
        pages,
        document_id="test123"
    )

    assert len(chunks) > 1


def test_chunk_metadata_is_preserved():

    pages = [
        {
            "filename": "policy.pdf",
            "page": 3,
            "text": "Employee working hours information."
        }
    ]

    chunks = split_pages_into_chunks(
        pages,
        document_id="test123"
    )

    assert chunks[0]["document_id"] == "test123"
    assert chunks[0]["filename"] == "policy.pdf"
    assert chunks[0]["page"] == 3
    assert chunks[0]["chunk_index"] == 0


def test_chunk_ids_are_unique():

    pages = [
        {
            "filename": "policy.pdf",
            "page": 1,
            "text": "Employee policy information. " * 100
        }
    ]

    chunks = split_pages_into_chunks(
        pages,
        document_id="test123"
    )

    chunk_ids = [chunk["chunk_id"] for chunk in chunks]

    assert len(chunk_ids) == len(set(chunk_ids))


def test_chunk_size_is_respected():

    pages = [
        {
            "filename": "policy.pdf",
            "page": 1,
            "text": "Employee policy information. " * 100
        }
    ]

    chunks = split_pages_into_chunks(
        pages,
        document_id="test123"
    )

    assert all(len(chunk["text"]) <= 1000 for chunk in chunks)


def test_empty_document_id():

    pages = [
        {
            "filename": "policy.pdf",
            "page": 1,
            "text": "Employee policy information."
        }
    ]

    with pytest.raises(ValueError):
        split_pages_into_chunks(pages, document_id="")


def test_empty_pages():

    with pytest.raises(ValueError):
        split_pages_into_chunks([], document_id="test123")


def test_empty_page_text():

    pages = [
        {
            "filename": "policy.pdf",
            "page": 1,
            "text": "   "
        }
    ]

    with pytest.raises(ValueError):
        split_pages_into_chunks(
            pages,
            document_id="test123"
        )
