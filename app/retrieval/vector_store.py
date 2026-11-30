
from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document

from app.core.config import get_settings
from app.embeddings.embedding_service import get_embedding_service
from app.ingestion.validators import validate_chunks


class VectorStoreService:
    """
    Handles persistent vector storage and similarity search.
    """

    def __init__(self, embedding_function=None):

        settings = get_settings()

        # Create the persistent storage directory.
        persist_directory = Path(settings.chroma_dir)
        persist_directory.mkdir(parents=True, exist_ok=True)

        # Use the project's OpenAI embedding model by default.
        if embedding_function is None:
            embedding_function = (
                get_embedding_service().model
            )

        # Initialize the ChromaDB collection.
        self.vector_store = Chroma(
            collection_name=settings.collection_name,
            embedding_function=embedding_function,
            persist_directory=str(persist_directory),
            collection_metadata={
                "hnsw:space": "cosine"
            }
        )

    def add_chunks(self, chunks: list[dict]) -> list[str]:
        """
        Store document chunks, their embeddings, and metadata.
        """

        validate_chunks(chunks)

        documents = []
        ids = []

        for chunk in chunks:

            document = Document(
                page_content=chunk["text"],
                metadata={
                    key: value
                    for key, value in chunk.items()
                    if key != "text"
                }
            )

            documents.append(document)
            ids.append(chunk["chunk_id"])

        self.vector_store.add_documents(
            documents=documents,
            ids=ids
        )

        return ids

    def similarity_search(
        self,
        query: str,
        k: int = 5
    ) -> list[Document]:
        """
        Find the most relevant document chunks for a query.
        """

        if not isinstance(query, str) or not query.strip():
            raise ValueError("Search query cannot be empty.")

        if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
            raise ValueError("k must be a positive integer.")

        return self.vector_store.similarity_search(
            query=query.strip(),
            k=k
        )

    def delete_document(self, document_id: str) -> None:
        """
        Delete all chunks belonging to a document.
        """

        if not isinstance(document_id, str) or not document_id.strip():
            raise ValueError("document_id cannot be empty.")

        self.vector_store.delete(
            where={"document_id": document_id}
        )
