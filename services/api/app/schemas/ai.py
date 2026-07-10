from datetime import datetime

from pydantic import BaseModel, Field


class PipelineRequest(BaseModel):
    video_id: int
    frame_indexes: list[int] = Field(default_factory=list)
    analyze_faces: bool = False
    analyze_plates: bool = True
    generate_report: bool = True


class PipelineStageResult(BaseModel):
    stage: str
    status: str
    details: dict = Field(default_factory=dict)


class PipelineResponse(BaseModel):
    video_id: int
    status: str
    stages: list[PipelineStageResult]
    queued_at: datetime
