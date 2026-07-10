from fastapi import APIRouter

from app.schemas.core import AlertRead

router = APIRouter(prefix="/alerts", tags=["Alerts"])


@router.get("", response_model=list[AlertRead])
async def list_alerts() -> list[AlertRead]:
    return [
        AlertRead(id=1, alert_type="intrusion", severity="high", message="Restricted area breached", status="open"),
    ]
