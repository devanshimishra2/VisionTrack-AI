from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    rabbitmq_url: str = Field(default="amqp://guest:guest@localhost:5672//")
    redis_url: str = Field(default="redis://localhost:6379/0")
    database_url: str = Field(default="postgresql+asyncpg://visiontrack:visiontrack@localhost:5432/visiontrack")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
