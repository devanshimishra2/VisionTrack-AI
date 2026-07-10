from datetime import datetime, timezone

from app.schemas.ai import PipelineRequest, PipelineResponse, PipelineStageResult


def build_pipeline_plan(payload: PipelineRequest) -> PipelineResponse:
    stages: list[PipelineStageResult] = [
        PipelineStageResult(stage="frame_extraction", status="queued", details={"frame_indexes": payload.frame_indexes}),
        PipelineStageResult(stage="detection", status="queued", details={"model": "YOLOv11"}),
        PipelineStageResult(stage="tracking", status="queued", details={"tracker": "ByteTrack/DeepSORT"}),
        PipelineStageResult(stage="reidentification", status="queued", details={"model": "FastReID/OSNet"}),
    ]

    if payload.analyze_plates:
        stages.append(PipelineStageResult(stage="ocr", status="queued", details={"engine": "EasyOCR"}))
    if payload.analyze_faces:
        stages.append(PipelineStageResult(stage="face_analysis", status="queued", details={"enabled": True}))
    if payload.generate_report:
        stages.append(PipelineStageResult(stage="report_generation", status="queued", details={"format": "pdf"}))

    return PipelineResponse(
        video_id=payload.video_id,
        status="queued",
        stages=stages,
        queued_at=datetime.now(timezone.utc),
    )


def build_search_intent(query: str) -> dict:
    normalized = query.strip().lower()
    intent = {
        "query": normalized,
        "intent": "generic_search",
        "filters": {},
    }

    if "white suv" in normalized:
        intent.update({"intent": "vehicle_search", "vehicle_color": "white", "vehicle_type": "suv"})
    elif "crowd" in normalized:
        intent.update({"intent": "crowd_analysis"})
    elif "abandoned object" in normalized:
        intent.update({"intent": "abandoned_object_search"})

    return intent
