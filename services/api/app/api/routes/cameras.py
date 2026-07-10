from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import get_db
from app.models.base import Camera
from app.schemas.core import CameraCreate, CameraRead

router = APIRouter(prefix="/cameras", tags=["Cameras"])


@router.get("", response_model=list[CameraRead])
async def list_cameras(db: AsyncSession = Depends(get_db)) -> list[CameraRead]:
    result = await db.execute(select(Camera).order_by(Camera.id.desc()))
    cameras = result.scalars().all()
    return [CameraRead.model_validate(camera, from_attributes=True) for camera in cameras]


@router.post("", response_model=CameraRead)
async def create_camera(payload: CameraCreate, db: AsyncSession = Depends(get_db)) -> CameraRead:
    camera = Camera(**payload.model_dump(exclude={"metadata"}), metadata_=payload.metadata, status="active")
    db.add(camera)
    await db.commit()
    await db.refresh(camera)
    return CameraRead.model_validate(camera, from_attributes=True)
