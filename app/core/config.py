
from functools import lru_cache
from pathlib import Path
from pydantic import SecretStr, Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Application Configuration
    app_name: str = "Enterprise RAG Chatbot"
    app_version: str = "0.1.0"
    debug: bool = False

    # OpenAI Configuration
    openai_api_key: SecretStr | None = None

    # Model Configuration
    llm_model: str = "gpt-4o-mini"
    embedding_model: str = "text-embedding-3-small"

    # Vector Database Configuration
    chroma_dir: Path = Path("vectorstore")
    collection_name: str = "enterprise_documents"

    # Document Processing Configuration
    chunk_size: int = Field(default=1000, gt=0)
    chunk_overlap: int = Field(default=200, ge=0)
    max_upload_size_mb: int = Field(default=20, gt=0)

    # LangSmith Configuration
    langchain_tracing_v2: bool = False
    langchain_api_key: SecretStr | None = None
    langchain_project: str = "enterprise-rag-chatbot"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )

    @model_validator(mode="after")
    def validate_chunk_settings(self):
        if self.chunk_overlap >= self.chunk_size:
            raise ValueError(
                "CHUNK_OVERLAP must be smaller than CHUNK_SIZE"
            )
        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()
