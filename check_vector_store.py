from app.retrieval.vector_store import VectorStoreService


vector_store = VectorStoreService()

chunks = [
    {
        "chunk_id": "manual_test_chunk_1",
        "document_id": "manual_test_doc",
        "filename": "sample.pdf",
        "page": 1,
        "chunk_index": 0,
        "text": "Employees can work remotely with manager approval."
    }
]

# Store the document.
stored_ids = vector_store.add_chunks(chunks)

print("Stored IDs:", stored_ids)

# Search the collection.
results = vector_store.similarity_search(
    "Can employees work from home?",
    k=3
)

for result in results:
    print("Text:", result.page_content)
    print("Metadata:", result.metadata)

# Delete the test document.
vector_store.delete_document("manual_test_doc")