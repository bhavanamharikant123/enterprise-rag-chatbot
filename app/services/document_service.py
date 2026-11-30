
from pathlib import Path

from app.ingestion.pdf_loader import load_pdf
from app.ingestion.text_cleaner import clean_pages
from app.ingestion.chunker import split_pages_into_chunks
from app.ingestion.validators import validate_chunks
from app.retrieval.vector_store import VectorStoreService


def process_document(
    pdf_path: str | Path,
    document_id: str
) -> list[dict]:
    """
    Extract, clean, and split a PDF into validated chunks.
    """

    if not document_id or not document_id.strip():
        raise ValueError("document_id cannot be empty.")

    extracted_pages = load_pdf(pdf_path)

    cleaned_pages = clean_pages(extracted_pages)

    if not cleaned_pages:
        raise ValueError("No usable text found in the document.")

    chunks = split_pages_into_chunks(
        pages=cleaned_pages,
        document_id=document_id
    )

    validate_chunks(chunks)

    return chunks


def ingest_document(
    pdf_path: str | Path,
    document_id: str,
    vector_store: VectorStoreService | None = None
) -> dict:
    """
    Process a PDF and store its chunks in ChromaDB.
    """

    if not document_id or not document_id.strip():
        raise ValueError("document_id cannot be empty.")

    # Step 1: Process the PDF and generate chunks.
    chunks = process_document(
        pdf_path=pdf_path,
        document_id=document_id
    )

    if not chunks:
        raise ValueError("No chunks were generated.")

    # Step 2: Initialize the vector store if not supplied.
    if vector_store is None:
        vector_store = VectorStoreService()

    # Step 3: Store chunks and generate embeddings.
    stored_ids = vector_store.add_chunks(chunks)

    # Step 4: Return an ingestion summary.
    return {
        "document_id": document_id,
        "filename": chunks[0]["filename"],
        "chunk_count": len(chunks),
        "stored_chunk_ids": stored_ids,
        "status": "processed"
    }
