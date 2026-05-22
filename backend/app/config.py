"""
Zentrale Konfiguration über Umgebungsvariablen.
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://devvault:devvault@localhost:5433/devvault"
    ELASTICSEARCH_URL: str = "http://localhost:9200"
    SECRET_KEY: str = "change-me-in-production"
    API_V1_PREFIX: str = "/api/v1"

    class Config:
        env_file = ".env"


settings = Settings()
