from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class UserCreate(BaseModel):
    email: EmailStr
    full_name: str
    password: str = Field(min_length=8)
    role: str = "viewer"


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    full_name: str
    is_active: bool
    role_name: str | None = None
    created_at: datetime | None = None


class CameraCreate(BaseModel):
    name: str
    source_type: str
    stream_url: str
    location_name: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    metadata: dict = Field(default_factory=dict)


class CameraRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    source_type: str
    stream_url: str
    location_name: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    status: str
    metadata: dict = Field(default_factory=dict)


class VideoCreate(BaseModel):
    title: str
    file_name: str
    storage_key: str
    file_url: str
    camera_id: int | None = None
    duration_seconds: int | None = None
    metadata: dict = Field(default_factory=dict)


class VideoRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    file_name: str
    storage_key: str
    file_url: str
    status: str
    duration_seconds: int | None = None


class SearchRequest(BaseModel):
    query: str
    start_time: datetime | None = None
    end_time: datetime | None = None
    camera_ids: list[int] = Field(default_factory=list)
    entity_types: list[str] = Field(default_factory=list)


class DetectionRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    label: str
    detection_type: str
    confidence: float
    track_id: str | None = None
    bbox: dict


class AlertRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    alert_type: str
    severity: str
    message: str
    status: str


class ReportRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    summary: str
    file_url: str | None = None
    status: str
