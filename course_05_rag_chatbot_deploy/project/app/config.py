from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "Churn Support RAG Chatbot"
    llm_api_key: str = ""
    llm_model: str = ""
    llm_base_url: str = "https://api.groq.com/openai/v1"
    groq_api_key: str = ""
    groq_model: str = "openai/gpt-oss-20b"
    xai_api_key: str = ""
    grok_model: str = ""
    qdrant_url: str = ""
    qdrant_api_key: str = ""
    qdrant_collection: str = "churn_support_docs"
    embedding_model: str = "BAAI/bge-small-en-v1.5"
    top_k: int = 4
    use_mock_llm: bool = False

    @property
    def active_llm_api_key(self) -> str:
        return self.llm_api_key or self.groq_api_key or self.xai_api_key

    @property
    def active_llm_model(self) -> str:
        return self.llm_model or self.groq_model or self.grok_model


@lru_cache
def get_settings() -> Settings:
    return Settings()
