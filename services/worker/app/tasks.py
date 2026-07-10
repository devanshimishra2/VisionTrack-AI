from datetime import datetime, timezone

from app.pipeline import build_pipeline_plan, build_search_intent

from app.celery_app import celery_app


@celery_app.task(name="visiontrack.worker.process_frame_batch")
def process_frame_batch(video_id: int, frame_indexes: list[int]) -> dict:
    return {
        "video_id": video_id,
        "frame_indexes": frame_indexes,
        "processed_at": datetime.now(timezone.utc).isoformat(),
        "status": "processed",
    }


@celery_app.task(name="visiontrack.worker.run_ai_pipeline")
def run_ai_pipeline(video_id: int) -> dict:
    return build_pipeline_plan(video_id)


@celery_app.task(name="visiontrack.worker.interpret_search")
def interpret_search(query: str) -> dict:
    return build_search_intent(query)

