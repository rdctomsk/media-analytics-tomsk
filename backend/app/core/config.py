from functools import lru_cache
from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=True,
    )

    APP_NAME: str = "Media Analytics Tomsk API"
    APP_ENV: Literal["local", "test", "development", "staging", "production"] = (
        "development"
    )
    DEBUG: bool = False
    SECRET_KEY: SecretStr = SecretStr("change-me")
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/media"
    REDIS_URL: str = "redis://localhost:6379/0"
    CELERY_BROKER_URL: str = "redis://localhost:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/2"
    LOG_LEVEL: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"

    @property
    def app_version(self) -> str:
        return "0.2.0"


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
