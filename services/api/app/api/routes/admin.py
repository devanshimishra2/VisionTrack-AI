from fastapi import APIRouter, Depends

from app.dependencies import require_roles

router = APIRouter(prefix="/admin", tags=["Admin"], dependencies=[Depends(require_roles("admin"))])


@router.get("/overview")
async def admin_overview() -> dict:
    return {"users": 0, "cameras": 0, "videos": 0, "alerts": 0}
