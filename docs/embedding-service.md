
# OpenAI Embedding Service

## Objective

Convert document chunks and user questions into numerical vectors.

## Technology

- OpenAI
- text-embedding-3-small
- LangChain OpenAI integration

## Implementation

File: app/embeddings/embedding_service.py

### EmbeddingService

Initializes the OpenAI embedding client using application configuration.

### embed_documents()

Converts multiple document texts into embedding vectors.

### embed_query()

Converts one user question into an embedding vector.

### get_embedding_service()

Provides a cached service instance.

## Validation

Input validation rejects:
- Empty document lists
- Empty document text
- Empty user queries
- Missing API key configuration

## Testing

File: tests/test_embedding_service.py

Unit tests use a fake embedding model to avoid real API calls.

A separate manual test verifies the actual OpenAI API connection.

## Model

text-embedding-3-small

Default vector dimensions: 1536

## Security

The OpenAI API key is read from environment configuration and must never be committed to GitHub.
