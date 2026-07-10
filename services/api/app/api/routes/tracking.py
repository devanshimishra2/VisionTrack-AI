from fastapi import APIRouter

router = APIRouter(prefix="/tracking", tags=["Tracking"])


@router.get("/{entity_id}")
async def tracking_history(entity_id: int) -> dict:
    return {"entity_id": entity_id, "timeline": [], "movement_path": [], "status": "ok"}
