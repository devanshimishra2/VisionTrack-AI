from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(
            str(Path(__file__).resolve().parents[4] / ".env"),
            str(Path(__file__).resolve().parents[4] / ".env.local"),
        ),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = Field(default="VisionTrack AI")
    environment: str = Field(default="development")
    api_host: str = Field(default="0.0.0.0")
    api_port: int = Field(default=8000)
    database_url: str = Field(default="sqlite+aiosqlite:///./visiontrack.db")
    redis_url: str = Field(default="redis://localhost:6379/0")
    rabbitmq_url: str = Field(default="amqp://guest:guest@localhost:5672//")
    jwt_secret_key: str = Field(default="change-me")
    jwt_algorithm: str = Field(default="HS256")
    jwt_access_token_expire_minutes: int = Field(default=60)
    cors_origins: str = Field(default="http://localhost:3000")
    minio_endpoint: str = Field(default="minio:9000")
    minio_access_key: str = Field(default="minio")
    minio_secret_key: str = Field(default="minio123456")
    minio_bucket: str = Field(default="visiontrack")
    trusted_hosts: str = Field(default="localhost,127.0.0.1,api,nginx")
    storage_backend: str = Field(default="local")
    local_storage_dir: str = Field(default="storage")

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

    @property
    def trusted_host_list(self) -> list[str]:
        return [host.strip() for host in self.trusted_hosts.split(",") if host.strip()]


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
