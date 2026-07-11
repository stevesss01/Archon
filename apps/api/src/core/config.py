from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


ROOT_DIR = Path(__file__).resolve().parents[4]


class Settings(BaseSettings):
    app_name: str = "Archon API"
    app_version: str = "0.1.0"
    environment: str = "development"

    database_url: str
    redis_url: str
    qdrant_url: str
    qdrant_api_key: str | None = None

    google_api_key: str | None = None
    github_client_id: str | None = None
    github_client_secret: str | None = None

    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()