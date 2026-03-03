from functools import lru_cache
from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List


class Settings(BaseSettings):
    # ========================
    # App
    # ========================
    PROJECT_NAME: str = "Multimodal Financial Assistant"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    API_V1_STR: str = "/api/v1"

    # ========================
    # Security
    # ========================
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    ALGORITHM: str = "HS256"

    # ========================
    # Database
    # ========================
    DATABASE_URL: str

    # ========================
    # LLM Config
    # ========================
    OPENAI_API_KEY: str | None = None
    GEMINI_API_KEY: str | None = None
    DEFAULT_LLM_MODEL: str = "gemini-2.0-flash-lite"
    LLM_TEMPERATURE: float = 0.2
    MAX_TOKENS: int = 1024

    # ========================
    # OCR Config
    # ========================
    OCR_MODEL: str = "gemini-2.0-flash-lite"

    # ========================
    # CORS
    # ========================
    BACKEND_CORS_ORIGINS: List[str] = Field(
        default=["http://localhost:3000"]
    )

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings():
    return Settings()


settings = get_settings()