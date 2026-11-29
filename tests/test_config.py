
from app.core.config import get_settings


def test_settings_load_successfully():
    settings = get_settings()

    assert settings.app_name == "Enterprise RAG Chatbot"
    assert settings.llm_model == "gpt-4o-mini"
    assert settings.embedding_model == "text-embedding-3-small"
    assert settings.collection_name == "enterprise_documents"


def test_chunk_configuration():
    settings = get_settings()

    assert settings.chunk_size > 0
    assert settings.chunk_overlap >= 0
    assert settings.chunk_overlap < settings.chunk_size


def test_chroma_directory():
    settings = get_settings()

    assert str(settings.chroma_dir) == "vectorstore"
 