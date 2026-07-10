from fastapi import APIRouter

from app.api.routes.admin import router as admin_router
from app.api.routes.ai import router as ai_router
from app.api.routes.alerts import router as alerts_router
from app.api.routes.auth import router as auth_router
from app.api.routes.cameras import router as cameras_router
from app.api.routes.health import router as health_router
from app.api.routes.maps import router as maps_router
from app.api.routes.reports import router as reports_router
from app.api.routes.search import router as search_router
from app.api.routes.tracking import router as tracking_router
from app.api.routes.users import router as users_router
from app.api.routes.videos import router as videos_router

api_router = APIRouter(prefix="/api")
api_router.include_router(health_router)
api_router.include_router(auth_router)
api_router.include_router(ai_router)
api_router.include_router(users_router)
api_router.include_router(cameras_router)
api_router.include_router(videos_router)
api_router.include_router(search_router)
api_router.include_router(tracking_router)
api_router.include_router(alerts_router)
api_router.include_router(reports_router)
api_router.include_router(maps_router)
api_router.include_router(admin_router)
