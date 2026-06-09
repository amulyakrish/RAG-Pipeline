from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    gemini_api_key: str
    gemini_model: str = "gemini-2.5-flash-lite"
    embedding_model: str = "gemini-embedding-001"  # 3072 dimensions
    app_name: str = "RAG Pipeline"
    max_tokens: int = 4096
    temperature: float = 0.2
    chunk_size: int = 500
    chunk_overlap: int = 50
    top_k_results: int = 3

    class Config:
        env_file = ".env"

settings = Settings()