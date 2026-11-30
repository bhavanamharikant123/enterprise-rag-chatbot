
from functools import lru_cache

from langchain_openai import OpenAIEmbeddings

from app.core.config import get_settings


class EmbeddingService:
    """
    Handles document and query embedding generation.
    """

    def __init__(self):

        settings = get_settings()

        if not settings.openai_api_key:
            raise ValueError(
                "OPENAI_API_KEY is missing. "
                "Please configure it in your .env file."
            )

        api_key = settings.openai_api_key.get_secret_value()

        self.model = OpenAIEmbeddings(
            model=settings.embedding_model,
            api_key=api_key
        )

    def embed_documents(
        self,
        texts: list[str]
    ) -> list[list[float]]:
        """
        Convert multiple document texts into embeddings.
        """

        if not texts:
            raise ValueError("Document texts cannot be empty.")

        if not all(
            isinstance(text, str) and text.strip()
            for text in texts
        ):
            raise ValueError(
                "Every document text must be a non-empty string."
            )

        return self.model.embed_documents(texts)

    def embed_query(self, query: str) -> list[float]:
        """
        Convert a user query into an embedding.
        """

        if not isinstance(query, str) or not query.strip():
            raise ValueError("Query cannot be empty.")

        return self.model.embed_query(query.strip())


@lru_cache
def get_embedding_service() -> EmbeddingService:
    """
    Return a cached embedding service instance.
    """

    return EmbeddingService()
