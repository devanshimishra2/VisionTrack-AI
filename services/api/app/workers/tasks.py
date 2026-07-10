from celery import Celery

from app.core.config import get_settings
from app.services.ai import build_pipeline_plan
from app.schemas.ai import PipelineRequest

settings = get_settings()

celery_app = Celery(
    "visiontrack_ai",
    broker=settings.rabbitmq_url,
    backend=settings.redis_url,
)

celery_app.conf.update(task_track_started=True, task_serializer="json", result_serializer="json")


@celery_app.task(name="visiontrack.process_video")
def process_video(video_id: int) -> dict:
    payload = PipelineRequest(video_id=video_id)
    pipeline = build_pipeline_plan(payload)
    return pipeline.model_dump()


@celery_app.task(name="visiontrack.generate_report")
def generate_report(report_id: int) -> dict:
    return {"report_id": report_id, "status": "report_generated"}
