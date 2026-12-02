from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.database.session import get_session

from app.api.schemas.data_permission import (
    DataPermissionCreate,
    DataPermissionResponse,
)

from app.api.services.data_permission_service import (
    DataPermissionService,
)


router = APIRouter(
    prefix="/data-permissions",
    tags=["数据权限"]
)



@router.post(
    "",
    response_model=DataPermissionResponse
)
def create_data_permission(
    data: DataPermissionCreate,
    db: Session = Depends(get_session),
):

    return DataPermissionService.create(
        db,
        data.model_dump()
    )



@router.get(
    "",
    response_model=list[DataPermissionResponse]
)
def get_data_permissions(
    db: Session = Depends(get_session),
):

    return DataPermissionService.get_all(
        db
    )