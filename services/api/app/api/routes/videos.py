from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import get_db
from app.models.base import Video
from app.schemas.core import VideoCreate, VideoRead
from app.services.videos import build_video_record
from app.services.storage import upload_video_blob

router = APIRouter(prefix="/videos", tags=["Videos"])


@router.get("", response_model=list[VideoRead])
async def list_videos(db: AsyncSession = Depends(get_db)) -> list[VideoRead]:
    result = await db.execute(select(Video).order_by(Video.id.desc()))
    videos = result.scalars().all()
    return [VideoRead.model_validate(video, from_attributes=True) for video in videos]


@router.post("", response_model=VideoRead)
async def create_video(payload: VideoCreate, db: AsyncSession = Depends(get_db)) -> VideoRead:
    video = Video(**build_video_record(payload))
    db.add(video)
    await db.commit()
    await db.refresh(video)
    return VideoRead.model_validate(video, from_attributes=True)


@router.post("/upload", response_model=VideoRead)
async def upload_video(file: UploadFile = File(...), db: AsyncSession = Depends(get_db)) -> VideoRead:
    allowed_types = {"video/mp4", "video/quicktime", "video/x-msvideo", "video/x-matroska"}
    if file.content_type not in allowed_types:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Unsupported video type")

    file_bytes = await file.read()
    if len(file_bytes) == 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Empty file upload")

    storage_key, file_url = upload_video_blob(file.filename, file.content_type, file_bytes)

    video = Video(
        title=file.filename,
        file_name=file.filename,
        storage_key=storage_key,
        file_url=file_url,
        status="queued",
        metadata_={"content_type": file.content_type},
    )
    db.add(video)
    await db.commit()
    await db.refresh(video)
    return VideoRead.model_validate(video, from_attributes=True)
