
# Document Ingestion Service

## Objective

Combine PDF extraction, text cleaning, and text chunking into one reusable service.

## Implementation

File: app/services/document_service.py

### process_document()

Inputs:
- pdf_path
- document_id

Processing steps:
1. Extract PDF text using PyMuPDF.
2. Clean text using the text cleaner.
3. Generate chunks using LangChain.
4. Preserve document and page metadata.
5. Return structured chunks.

## Output

A list of dictionaries containing:
- chunk_id
- document_id
- filename
- page
- chunk_index
- text

## Testing

File: tests/test_document_service.py

Tests cover successful processing, invalid document IDs, and missing PDF files.

## Design Principle

The service coordinates individual modules without duplicating their implementation.

This separation makes the ingestion pipeline easier to maintain, test, and extend.
