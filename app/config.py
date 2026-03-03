from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    SECRET_KEY: str = "change-me-in-production"
    DATABASE_URL: str = "sqlite:///./saksham.db"
    GROQ_API_KEY: str = ""
    GROQ_API_URL: str = "https://api.groq.com/openai/v1/chat/completions"
    GROQ_MODEL: str = "llama-3.1-70b-versatile"

    # Devotee levels
    DEVOTEE_LEVELS: list[str] = [
        "DYS",
        "Bhakti Vriksha Level 1",
        "Bhakti Vriksha Level 2",
        "Bhakti Vriksha Level 3",
        "Bhakti Vriksha Level 4",
    ]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
