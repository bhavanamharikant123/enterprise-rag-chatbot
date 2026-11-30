
# ChromaDB Vector Database

## Objective

Store document chunks, their embeddings, and metadata for semantic retrieval.

## Technology

- ChromaDB
- LangChain Chroma integration
- OpenAI text-embedding-3-small

## Collection

enterprise_documents

## Storage

Persistent local storage:

vectorstore/

## Implementation

File: app/retrieval/vector_store.py

### VectorStoreService

Initializes the persistent ChromaDB collection.

### add_chunks()

Stores document text, generated embeddings, and metadata.

### similarity_search()

Retrieves relevant chunks using semantic similarity.

### delete_document()

Deletes all chunks belonging to a document ID.

## Metadata

- chunk_id
- document_id
- filename
- page
- chunk_index

## Testing

File: tests/test_vector_store.py

Tests use a real local ChromaDB database and fake embeddings.

## Important Design Decision

Vector storage is persistent. The embedding model is injected into the vector store, keeping embedding generation separate from storage management.
