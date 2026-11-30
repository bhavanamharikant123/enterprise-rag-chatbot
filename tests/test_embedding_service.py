
import pytest

from app.embeddings import embedding_service


class FakeEmbeddings:
    """
    Fake embedding model for unit testing.
    """

    def __init__(self, **kwargs):
        self.model = kwargs["model"]

    def embed_documents(self, texts):
        return [[0.1, 0.2, 0.3] for _ in texts]

    def embed_query(self, query):
        return [0.1, 0.2, 0.3]


@pytest.fixture
def embedding_service_instance(monkeypatch):

    monkeypatch.setattr(
        embedding_service,
        "OpenAIEmbeddings",
        FakeEmbeddings
    )

    monkeypatch.setattr(
        embedding_service,
        "get_settings",
        lambda: type(
            "FakeSettings",
            (),
            {
                "openai_api_key": type(
                    "FakeSecret",
                    (),
                    {
                        "get_secret_value": lambda self: "test-key"
                    }
                )(),
                "embedding_model": "text-embedding-3-small"
            }
        )()
    )

    return embedding_service.EmbeddingService()


def test_embed_documents(embedding_service_instance):

    texts = [
        "Employee policy",
        "Working hours"
    ]

    vectors = embedding_service_instance.embed_documents(texts)

    assert len(vectors) == 2
    assert len(vectors[0]) == 3


def test_embed_query(embedding_service_instance):

    vector = embedding_service_instance.embed_query(
        "Can I work from home?"
    )

    assert isinstance(vector, list)
    assert len(vector) == 3


def test_empty_document_list(embedding_service_instance):

    with pytest.raises(ValueError):
        embedding_service_instance.embed_documents([])


def test_empty_document_text(embedding_service_instance):

    with pytest.raises(ValueError):
        embedding_service_instance.embed_documents(["Policy", "  "])


def test_empty_query(embedding_service_instance):

    with pytest.raises(ValueError):
        embedding_service_instance.embed_query("   ")


def test_missing_api_key(monkeypatch):

    monkeypatch.setattr(
        embedding_service,
        "get_settings",
        lambda: type(
            "FakeSettings",
            (),
            {
                "openai_api_key": None,
                "embedding_model": "text-embedding-3-small"
            }
        )()
    )

    with pytest.raises(ValueError, match="OPENAI_API_KEY is missing"):
        embedding_service.EmbeddingService()
