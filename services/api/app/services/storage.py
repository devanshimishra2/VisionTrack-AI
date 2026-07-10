from io import BytesIO
from pathlib import Path

from app.core.config import get_settings


def build_minio_client():
    from minio import Minio

    settings = get_settings()
    return Minio(
        settings.minio_endpoint,
        access_key=settings.minio_access_key,
        secret_key=settings.minio_secret_key,
        secure=False,
    )


def ensure_bucket(client, bucket_name: str) -> None:
    if not client.bucket_exists(bucket_name):
        client.make_bucket(bucket_name)


def upload_video_blob(file_name: str, content_type: str, file_bytes: bytes) -> tuple[str, str]:
    settings = get_settings()
    if settings.storage_backend.lower() == "local":
        storage_root = Path(settings.local_storage_dir).resolve() / "videos"
        storage_root.mkdir(parents=True, exist_ok=True)
        safe_file_name = file_name.replace(" ", "_")
        storage_key = f"videos/{safe_file_name}"
        (storage_root / safe_file_name).write_bytes(file_bytes)
        file_url = f"http://localhost:{settings.api_port}/media/{storage_key}"
        return storage_key, file_url

    client = build_minio_client()
    ensure_bucket(client, settings.minio_bucket)
    storage_key = f"videos/{file_name}"
    client.put_object(
        settings.minio_bucket,
        storage_key,
        BytesIO(file_bytes),
        length=len(file_bytes),
        content_type=content_type,
    )
    file_url = f"http://{settings.minio_endpoint}/{settings.minio_bucket}/{storage_key}"
    return storage_key, file_url
