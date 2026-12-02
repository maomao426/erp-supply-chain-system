from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_session

from app.api.services.ai.agent.agent_runner import (
    AIAgentRunner
)

from app.modules.auth.dependency import require_permission


router = APIRouter(
    prefix="/ai-agent",
    tags=["AI Agent"]
)


@router.get(
    "/analysis",
    dependencies=[
        Depends(
            require_permission("finance:read")
        )
    ],
)
def agent_analysis(
    db: Session = Depends(get_session),
):

    return AIAgentRunner.run(db)