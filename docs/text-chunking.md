
# Text Chunking

## Objective

Divide cleaned PDF text into smaller, overlapping pieces for efficient retrieval.

## Technology

LangChain RecursiveCharacterTextSplitter.

## Configuration

- Chunk size: 1000 characters
- Chunk overlap: 200 characters
- Length function: Python len()
- Separators: Paragraph, line, space, character

## Implementation

File: app/ingestion/chunker.py

### create_text_splitter()

Creates the configured LangChain text splitter.

### split_pages_into_chunks()

- Accepts cleaned PDF pages.
- Splits each page separately.
- Assigns unique chunk IDs.
- Preserves document ID, filename and page number.
- Returns structured chunk dictionaries.

## Why metadata matters

Metadata allows the retrieval pipeline to identify the source document and original PDF page when answering questions.

## Testing

File: tests/test_chunker.py

Tests cover chunk generation, metadata preservation, unique IDs, chunk size, and invalid inputs.
