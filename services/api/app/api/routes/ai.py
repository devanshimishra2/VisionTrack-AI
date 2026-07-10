from fastapi import APIRouter

from app.schemas.ai import PipelineRequest, PipelineResponse
from app.services.ai import build_pipeline_plan, build_search_intent

router = APIRouter(prefix="/ai", tags=["AI"])


@router.post("/process", response_model=PipelineResponse)
async def process_pipeline(payload: PipelineRequest) -> PipelineResponse:
    return build_pipeline_plan(payload)


@router.post("/search-intent")
async def interpret_search(query: dict) -> dict:
    return build_search_intent(query.get("query", ""))
