from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import List
from pathlib import Path

ENV_FILE = Path(__file__).parent / ".env"

class Settings(BaseSettings):
    GROQ_API_KEY    : str  = ""
    MODEL_ID        : str  = "llama-3.3-70b-versatile"
    MAX_TOKENS      : int  = 1024
    APP_NAME        : str  = "AIVONEX Email Reply Assistant"
    APP_VERSION     : str  = "2.0.0"
    DEBUG           : bool = False
    ALLOWED_ORIGINS : List[str] = ["*"]
    RATE_LIMIT_RPM  : int = 20

    class Config:
        env_file          = str(ENV_FILE)
        env_file_encoding = "utf-8"
        case_sensitive    = False
        extra             = "ignore"

@lru_cache()
def get_settings():
    return Settings()

settings = get_settings()