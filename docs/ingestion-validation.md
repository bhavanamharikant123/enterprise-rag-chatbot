
# Ingestion Pipeline Validation

## Objective

Validate generated document chunks before sending them to the embedding pipeline.

## Implementation

File: app/ingestion/validators.py

The validator checks:

- Required metadata fields
- Non-empty chunk text
- Valid page numbers
- Valid chunk indexes
- Non-empty chunk IDs
- Unique chunk IDs

## Integration

The document service calls validate_chunks() after chunk generation.

## Why validation matters

Invalid chunks can cause problems during embedding generation, vector database storage, retrieval, and citation generation.

Validating the data early makes downstream components more reliable.

## Current limitation

Duplicate document detection is not yet implemented. It will be handled using SHA-256 content hashes and a SQLite document registry in the storage stage.
