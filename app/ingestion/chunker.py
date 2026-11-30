
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.core.config import get_settings


def create_text_splitter() -> RecursiveCharacterTextSplitter:
    """
    Create a text splitter using application configuration.
    """

    settings = get_settings()

    return RecursiveCharacterTextSplitter(
        chunk_size=settings.chunk_size,
        chunk_overlap=settings.chunk_overlap,
        separators=["\n\n", "\n", " ", ""],
        length_function=len,
        is_separator_regex=False
    )


def split_pages_into_chunks(
    pages: list[dict],
    document_id: str
) -> list[dict]:
    """
    Split cleaned PDF pages into smaller chunks.

    Each chunk retains its document and page metadata.
    """

    if not document_id or not document_id.strip():
        raise ValueError("document_id cannot be empty.")

    if not pages:
        raise ValueError("No pages provided for chunking.")

    splitter = create_text_splitter()

    chunks = []

    chunk_index = 0

    for page in pages:

        if not isinstance(page, dict):
            raise TypeError("Each page must be a dictionary.")

        required_fields = {"filename", "page", "text"}

        if not required_fields.issubset(page):
            raise ValueError(
                "Each page must contain filename, page, and text."
            )

        page_text = page["text"]

        if not isinstance(page_text, str):
            raise TypeError("Page text must be a string.")

        if not page_text.strip():
            continue

        page_chunks = splitter.split_text(page_text)

        for chunk_text in page_chunks:

            chunk = {
                "chunk_id": f"doc_{document_id}_chunk_{chunk_index}",
                "document_id": document_id,
                "filename": page["filename"],
                "page": page["page"],
                "chunk_index": chunk_index,
                "text": chunk_text
            }

            chunks.append(chunk)

            chunk_index += 1

    if not chunks:
        raise ValueError("No chunks could be generated.")

    return chunks
