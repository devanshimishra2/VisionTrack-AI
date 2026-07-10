from fastapi import APIRouter

from app.schemas.core import SearchRequest
from app.services.search import normalize_search_request

router = APIRouter(prefix="/search", tags=["Search"])


@router.post("")
async def search(payload: SearchRequest) -> dict:
    return normalize_search_request(payload)
