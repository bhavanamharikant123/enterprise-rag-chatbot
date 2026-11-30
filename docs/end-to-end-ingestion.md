
# End-to-End Document Ingestion

## Objective

Connect the PDF ingestion pipeline with persistent ChromaDB storage.

## Implementation

File: app/services/document_service.py

### process_document()

1. Extract PDF text.
2. Clean extracted pages.
3. Split text into chunks.
4. Validate generated chunks.

### ingest_document()

1. Process the PDF.
2. Initialize or reuse the vector store.
3. Generate embeddings through the configured embedding function.
4. Store document chunks in ChromaDB.
5. Return an ingestion summary.

## Execution Flow

PDF
-> Text Extraction
-> Text Cleaning
-> Chunking
-> Validation
-> Embedding Generation
-> ChromaDB Storage

## Testing

File: tests/test_document_ingestion_integration.py

Uses a real temporary ChromaDB database and fake embeddings.

## Pending Improvements

- Duplicate document detection
- SQLite document registry
- Ingestion failure recovery
- API integration
