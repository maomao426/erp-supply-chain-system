from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_session
from app.api.services.ai.analysis_service import AIAnalysisService
from app.modules.auth.dependency import require_permission


router = APIRouter(
    prefix="/ai",
    tags=["AI分析"],
)


@router.get(
    "/analysis",
    dependencies=[
        Depends(require_permission("finance:read"))
    ],
)
def get_ai_analysis(
    db: Session = Depends(get_session),
):
    return AIAnalysisService.get_business_data(db)