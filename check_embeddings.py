
from app.embeddings.embedding_service import get_embedding_service


embedding_service = get_embedding_service()

# Generate embeddings for document text.
document_texts = [
    "Employees can work remotely with manager approval.",
    "Employees are entitled to annual leave."
]

document_vectors = embedding_service.embed_documents(
    document_texts
)

print("Number of document embeddings:", len(document_vectors))
print("Document vector dimensions:", len(document_vectors[0]))

# Generate an embedding for a user question.
query = "Can I work from home?"

query_vector = embedding_service.embed_query(query)

print("Query vector dimensions:", len(query_vector))
