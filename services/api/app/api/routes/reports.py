from fastapi import APIRouter

from app.schemas.core import ReportRead
from app.services.reports import build_investigation_summary

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get("", response_model=list[ReportRead])
async def list_reports() -> list[ReportRead]:
    return [ReportRead(id=1, title="Daily Investigation Summary", summary="Sample report", file_url=None, status="ready")]


@router.post("/generate")
async def generate_report() -> dict:
    return build_investigation_summary("Investigation Report", ["Sample AI-generated finding"])
