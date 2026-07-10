from datetime import datetime
from enum import StrEnum

from geoalchemy2 import Geometry
from sqlalchemy import Float, JSON, Boolean, DateTime, Enum, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class SourceType(StrEnum):
    rtsp = "rtsp"
    cctv = "cctv"
    webcam = "webcam"
    mobile = "mobile"
    upload = "upload"
    cloud = "cloud"


class UserRole(StrEnum):
    admin = "admin"
    investigator = "investigator"
    viewer = "viewer"


class DetectionType(StrEnum):
    person = "person"
    vehicle = "vehicle"
    object = "object"
    face = "face"
    plate = "plate"


class AlertSeverity(StrEnum):
    low = "low"
    medium = "medium"
    high = "high"
    critical = "critical"


class BaseTimestamp:
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), onupdate=func.now())


class Role(Base, BaseTimestamp):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    permissions: Mapped[dict] = mapped_column(JSON, default=dict)

    users: Mapped[list["User"]] = relationship(back_populates="role")


class User(Base, BaseTimestamp):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    full_name: Mapped[str] = mapped_column(String(255))
    hashed_password: Mapped[str] = mapped_column(String(255))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    role_id: Mapped[int | None] = mapped_column(ForeignKey("roles.id"))

    role: Mapped[Role | None] = relationship(back_populates="users")
    cameras: Mapped[list["Camera"]] = relationship(back_populates="owner")


class Camera(Base, BaseTimestamp):
    __tablename__ = "cameras"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    source_type: Mapped[SourceType] = mapped_column(Enum(SourceType), default=SourceType.rtsp)
    stream_url: Mapped[str] = mapped_column(Text)
    location_name: Mapped[str | None] = mapped_column(String(255))
    latitude: Mapped[float | None] = mapped_column(Float)
    longitude: Mapped[float | None] = mapped_column(Float)
    metadata_: Mapped[dict] = mapped_column("metadata", JSON, default=dict)
    status: Mapped[str] = mapped_column(String(50), default="active")
    owner_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    location_point: Mapped[object | None] = mapped_column(Geometry(geometry_type="POINT", srid=4326))

    owner: Mapped[User | None] = relationship(back_populates="cameras")
    videos: Mapped[list["Video"]] = relationship(back_populates="camera")


class Video(Base, BaseTimestamp):
    __tablename__ = "videos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    camera_id: Mapped[int | None] = mapped_column(ForeignKey("cameras.id"))
    uploaded_by_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    title: Mapped[str] = mapped_column(String(255))
    file_name: Mapped[str] = mapped_column(String(255))
    storage_key: Mapped[str] = mapped_column(String(500), unique=True)
    file_url: Mapped[str] = mapped_column(Text)
    duration_seconds: Mapped[int | None] = mapped_column(Integer)
    status: Mapped[str] = mapped_column(String(50), default="queued")
    metadata_: Mapped[dict] = mapped_column("metadata", JSON, default=dict)

    camera: Mapped[Camera | None] = relationship(back_populates="videos")
    frames: Mapped[list["Frame"]] = relationship(back_populates="video")


class Frame(Base, BaseTimestamp):
    __tablename__ = "frames"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    video_id: Mapped[int] = mapped_column(ForeignKey("videos.id"))
    camera_id: Mapped[int | None] = mapped_column(ForeignKey("cameras.id"))
    frame_index: Mapped[int] = mapped_column(Integer)
    timestamp_ms: Mapped[int] = mapped_column(Integer)
    storage_key: Mapped[str] = mapped_column(String(500), unique=True)

    video: Mapped[Video] = relationship(back_populates="frames")
    detections: Mapped[list["Detection"]] = relationship(back_populates="frame")


class Entity(Base, BaseTimestamp):
    __tablename__ = "entities"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    entity_type: Mapped[DetectionType] = mapped_column(Enum(DetectionType))
    label: Mapped[str] = mapped_column(String(255))
    color: Mapped[str | None] = mapped_column(String(50))
    signature: Mapped[dict] = mapped_column(JSON, default=dict)
    last_seen_camera_id: Mapped[int | None] = mapped_column(ForeignKey("cameras.id"))

    detections: Mapped[list["Detection"]] = relationship(back_populates="entity")
    tracking_history: Mapped[list["TrackingHistory"]] = relationship(back_populates="entity")


class Detection(Base, BaseTimestamp):
    __tablename__ = "detections"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    frame_id: Mapped[int] = mapped_column(ForeignKey("frames.id"))
    camera_id: Mapped[int] = mapped_column(ForeignKey("cameras.id"))
    video_id: Mapped[int] = mapped_column(ForeignKey("videos.id"))
    entity_id: Mapped[int | None] = mapped_column(ForeignKey("entities.id"))
    label: Mapped[str] = mapped_column(String(100))
    detection_type: Mapped[DetectionType] = mapped_column(Enum(DetectionType), default=DetectionType.object)
    confidence: Mapped[float] = mapped_column()
    track_id: Mapped[str | None] = mapped_column(String(100), index=True)
    bbox: Mapped[dict] = mapped_column(JSON, default=dict)
    metadata_: Mapped[dict] = mapped_column("metadata", JSON, default=dict)

    frame: Mapped[Frame] = relationship(back_populates="detections")
    entity: Mapped[Entity | None] = relationship(back_populates="detections")


class TrackingHistory(Base, BaseTimestamp):
    __tablename__ = "tracking_history"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    entity_id: Mapped[int] = mapped_column(ForeignKey("entities.id"))
    camera_id: Mapped[int | None] = mapped_column(ForeignKey("cameras.id"))
    video_id: Mapped[int | None] = mapped_column(ForeignKey("videos.id"))
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    ended_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    movement_path: Mapped[dict] = mapped_column(JSON, default=dict)
    timeline: Mapped[dict] = mapped_column(JSON, default=dict)

    entity: Mapped[Entity] = relationship(back_populates="tracking_history")


class Alert(Base, BaseTimestamp):
    __tablename__ = "alerts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    camera_id: Mapped[int | None] = mapped_column(ForeignKey("cameras.id"))
    entity_id: Mapped[int | None] = mapped_column(ForeignKey("entities.id"))
    user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    alert_type: Mapped[str] = mapped_column(String(100))
    severity: Mapped[AlertSeverity] = mapped_column(Enum(AlertSeverity), default=AlertSeverity.medium)
    message: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(50), default="open")
    metadata_: Mapped[dict] = mapped_column("metadata", JSON, default=dict)


class Report(Base, BaseTimestamp):
    __tablename__ = "reports"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    video_id: Mapped[int | None] = mapped_column(ForeignKey("videos.id"))
    title: Mapped[str] = mapped_column(String(255))
    summary: Mapped[str] = mapped_column(Text)
    file_url: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(50), default="ready")
    metadata_: Mapped[dict] = mapped_column("metadata", JSON, default=dict)


class LogEntry(Base, BaseTimestamp):
    __tablename__ = "logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    action: Mapped[str] = mapped_column(String(255))
    resource_type: Mapped[str] = mapped_column(String(100))
    resource_id: Mapped[str | None] = mapped_column(String(100))
    payload: Mapped[dict] = mapped_column(JSON, default=dict)
