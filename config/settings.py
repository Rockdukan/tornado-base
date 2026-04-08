from functools import lru_cache

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Настройки процесса Tornado и строки БД."""
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    DEBUG: bool = False
    HOST: str = "127.0.0.1"
    PORT: int = 8888
    DATABASE_URL: str = "sqlite+aiosqlite:///./db.sqlite3"


@lru_cache
def get_settings() -> Settings:
    """
    Загружает `.env` из каталога проекта и возвращает настройки.

    Returns:
        Экземпляр `Settings`.
    """
    load_dotenv()
    return Settings()
