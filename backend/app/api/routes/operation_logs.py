from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_session

from app.api.schemas.operation_log import OperationLogResponse

from app.api.services.operation_log_service import OperationLogService



router = APIRouter(
    prefix="/operation-logs",
    tags=["操作日志"]
)



@router.get(
    "",
    response_model=list[OperationLogResponse]
)
def get_operation_logs(
    db: Session = Depends(get_session)
):

    return OperationLogService.get_logs(
        db
    )