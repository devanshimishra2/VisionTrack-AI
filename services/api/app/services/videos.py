from app.schemas.core import VideoCreate


def build_video_record(payload: VideoCreate) -> dict:
    return {
        "title": payload.title,
        "file_name": payload.file_name,
        "storage_key": payload.storage_key,
        "file_url": payload.file_url,
        "camera_id": payload.camera_id,
        "duration_seconds": payload.duration_seconds,
        "metadata_": payload.metadata,
        "status": "queued",
    }
