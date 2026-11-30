
from types import SimpleNamespace

import pytest

from app.services import document_service
from app.retrieval import vector_store as vector_store_module
from app.retrieval.vector_store import VectorStoreService


class FakeEmbeddings:

    def embed_documents(self, texts):
        return [
            [float(len(text)), 1.0, 0.5]
            for text in texts
        ]

    def embed_query(self, text):
        return [float(len(text)), 1.0, 0.5]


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


@pytest.fixture
def real_vector_store(tmp_path, monkeypatch):

    fake_settings = SimpleNamespace(
        chroma_dir=tmp_path / "chroma_integration",
        collection_name="integration_test"
    )

    monkeypatch.setattr(
        vector_store_module,
        "get_settings",
        lambda: fake_settings
    )

    return VectorStoreService(
        embedding_function=FakeEmbeddings()
    )


def test_document_ingestion_end_to_end(
    real_vector_store,
    monkeypatch
):

    chunks = sample_chunks()

    # Replace PDF processing with predictable test chunks.
    monkeypatch.setattr(
        document_service,
        "process_document",
        lambda pdf_path, document_id: chunks
    )

    result = document_service.ingest_document(
        pdf_path="sample.pdf",
        document_id="123",
        vector_store=real_vector_store
    )

    assert result["document_id"] == "123"
    assert result["filename"] == "employee_policy.pdf"
    assert result["chunk_count"] == 2
    assert result["status"] == "processed"

    # Verify that chunks actually reached ChromaDB.
    stored_results = real_vector_store.similarity_search(
        "remote working",
        k=2
    )

    assert len(stored_results) == 2


def test_ingestion_rejects_empty_document_id():

    with pytest.raises(ValueError, match="document_id"):
        document_service.ingest_document(
            pdf_path="sample.pdf",
            document_id=" "
        )


def test_ingestion_rejects_empty_chunks(
    real_vector_store,
    monkeypatch
):

    monkeypatch.setattr(
        document_service,
        "process_document",
        lambda pdf_path, document_id: []
    )

    with pytest.raises(ValueError, match="No chunks"):
        document_service.ingest_document(
            pdf_path="sample.pdf",
            document_id="123",
            vector_store=real_vector_store
        )
