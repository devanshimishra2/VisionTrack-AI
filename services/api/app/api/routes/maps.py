from fastapi import APIRouter

router = APIRouter(prefix="/maps", tags=["Maps"])


@router.get("/summary")
async def map_summary() -> dict:
    return {"cameras": [], "movement_paths": [], "heatmaps": [], "gps_markers": []}
