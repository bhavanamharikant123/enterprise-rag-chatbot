
import pytest

from app.retrieval.vector_store import VectorStoreService


class FakeEmbeddings:
    """
    Deterministic fake embeddings for testing.
    """

    def embed_documents(self, texts):
        return [
            [float(len(text)), 1.0, 0.5]
            for text in texts
        ]

    def embed_query(self, text):
        return [float(len(text)), 1.0, 0.5]


@pytest.fixture
def vector_store(tmp_path, monkeypatch):

    from app.retrieval import vector_store as module

    class FakeSettings:
        chroma_dir = tmp_path / "chroma_test"
        collection_name = "test_documents"

    monkeypatch.setattr(
        module,
        "get_settings",
        lambda: FakeSettings()
    )

    return VectorStoreService(
        embedding_function=FakeEmbeddings()
    )


def sample_chunks():

    return [
        {
            "chunk_id": "doc_123_chunk_0",
            "document_id": "123",
            "filename": "employee_policy.pdf",
            "page": 1,
            "chunk_index": 0,
            "text": "Employees can work remotely."
        },
        {
            "chunk_id": "doc_123_chunk_1",
            "document_id": "123",
            "filename": "employee_policy.pdf",
            "page": 2,
            "chunk_index": 1,
            "text": "Employees receive annual leave."
        }
    ]


def test_add_chunks(vector_store):

    ids = vector_store.add_chunks(sample_chunks())

    assert len(ids) == 2
    assert "doc_123_chunk_0" in ids


def test_similarity_search(vector_store):

    vector_store.add_chunks(sample_chunks())

    results = vector_store.similarity_search(
        query="remote working",
        k=2
    )

    assert len(results) == 2
    assert all(result.page_content for result in results)


def test_metadata_is_preserved(vector_store):

    vector_store.add_chunks(sample_chunks())

    results = vector_store.similarity_search(
        query="remote working",
        k=2
    )

    metadata = results[0].metadata

    assert "document_id" in metadata
    assert "filename" in metadata
    assert "page" in metadata


def test_empty_query(vector_store):

    with pytest.raises(ValueError):
        vector_store.similarity_search("   ")


def test_invalid_k(vector_store):

    with pytest.raises(ValueError):
        vector_store.similarity_search("policy", k=0)


def test_delete_document(vector_store):

    vector_store.add_chunks(sample_chunks())

    vector_store.delete_document("123")

    results = vector_store.similarity_search(
        query="remote working",
        k=5
    )

    assert results == []


def test_empty_document_id(vector_store):

    with pytest.raises(ValueError):
        vector_store.delete_document(" ")
