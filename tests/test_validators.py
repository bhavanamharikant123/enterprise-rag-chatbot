
import pytest

from app.ingestion.validators import validate_chunks


def create_valid_chunk():
    return {
        "chunk_id": "doc_123_chunk_0",
        "document_id": "123",
        "filename": "policy.pdf",
        "page": 1,
        "chunk_index": 0,
        "text": "Employee policy information."
    }


def test_valid_chunk():

    chunks = [create_valid_chunk()]

    validate_chunks(chunks)


def test_empty_chunk_list():

    with pytest.raises(ValueError):
        validate_chunks([])


def test_missing_required_field():

    chunk = create_valid_chunk()
    del chunk["page"]

    with pytest.raises(ValueError, match="missing fields"):
        validate_chunks([chunk])


def test_empty_chunk_text():

    chunk = create_valid_chunk()
    chunk["text"] = "   "

    with pytest.raises(ValueError, match="cannot be empty"):
        validate_chunks([chunk])


def test_duplicate_chunk_ids():

    chunk1 = create_valid_chunk()
    chunk2 = create_valid_chunk()

    with pytest.raises(ValueError, match="Duplicate chunk ID"):
        validate_chunks([chunk1, chunk2])


def test_invalid_page_number():

    chunk = create_valid_chunk()
    chunk["page"] = 0

    with pytest.raises(ValueError, match="Page number"):
        validate_chunks([chunk])


def test_invalid_chunk_index():

    chunk = create_valid_chunk()
    chunk["chunk_index"] = -1

    with pytest.raises(ValueError, match="Chunk index"):
        validate_chunks([chunk])


def test_chunk_must_be_dictionary():

    with pytest.raises(TypeError):
        validate_chunks(["invalid chunk"])
