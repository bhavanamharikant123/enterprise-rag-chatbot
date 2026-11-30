
from collections.abc import Sequence


REQUIRED_CHUNK_FIELDS = {
    "chunk_id",
    "document_id",
    "filename",
    "page",
    "chunk_index",
    "text"
}


def validate_chunks(chunks: Sequence[dict]) -> None:
    """
    Validate the structure and content of generated chunks.
    """

    if not chunks:
        raise ValueError("Chunk list cannot be empty.")

    seen_chunk_ids = set()

    for chunk in chunks:

        if not isinstance(chunk, dict):
            raise TypeError("Every chunk must be a dictionary.")

        missing_fields = REQUIRED_CHUNK_FIELDS - chunk.keys()

        if missing_fields:
            raise ValueError(
                f"Chunk is missing fields: {missing_fields}"
            )

        for field in REQUIRED_CHUNK_FIELDS:
            value = chunk[field]

            if value is None:
                raise ValueError(
                    f"Chunk field '{field}' cannot be None."
                )

        if not isinstance(chunk["text"], str):
            raise TypeError("Chunk text must be a string.")

        if not chunk["text"].strip():
            raise ValueError("Chunk text cannot be empty.")

        if not isinstance(chunk["page"], int) or chunk["page"] < 1:
            raise ValueError("Page number must be a positive integer.")

        if (
            not isinstance(chunk["chunk_index"], int)
            or chunk["chunk_index"] < 0
        ):
            raise ValueError("Chunk index must be a non-negative integer.")

        chunk_id = chunk["chunk_id"]

        if not isinstance(chunk_id, str) or not chunk_id.strip():
            raise ValueError("Chunk ID must be a non-empty string.")

        if chunk_id in seen_chunk_ids:
            raise ValueError(f"Duplicate chunk ID found: {chunk_id}")

        seen_chunk_ids.add(chunk_id)
