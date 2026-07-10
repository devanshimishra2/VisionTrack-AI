from datetime import datetime, timezone


def build_pipeline_plan(video_id: int, frame_indexes: list[int] | None = None, analyze_faces: bool = False, analyze_plates: bool = True, generate_report: bool = True) -> dict:
    stages = [
        {"stage": "frame_extraction", "status": "queued", "details": {"frame_indexes": frame_indexes or []}},
        {"stage": "detection", "status": "queued", "details": {"model": "YOLOv11"}},
        {"stage": "tracking", "status": "queued", "details": {"tracker": "ByteTrack/DeepSORT"}},
        {"stage": "reidentification", "status": "queued", "details": {"model": "FastReID/OSNet"}},
    ]

    if analyze_plates:
        stages.append({"stage": "ocr", "status": "queued", "details": {"engine": "EasyOCR"}})
    if analyze_faces:
        stages.append({"stage": "face_analysis", "status": "queued", "details": {"enabled": True}})
    if generate_report:
        stages.append({"stage": "report_generation", "status": "queued", "details": {"format": "pdf"}})

    return {
        "video_id": video_id,
        "status": "queued",
        "stages": stages,
        "queued_at": datetime.now(timezone.utc).isoformat(),
    }


def build_search_intent(query: str) -> dict:
    normalized = query.strip().lower()
    intent = {"query": normalized, "intent": "generic_search", "filters": {}}

    if "white suv" in normalized:
        intent.update({"intent": "vehicle_search", "vehicle_color": "white", "vehicle_type": "suv"})
    elif "crowd" in normalized:
        intent.update({"intent": "crowd_analysis"})
    elif "abandoned object" in normalized:
        intent.update({"intent": "abandoned_object_search"})

    return intent
