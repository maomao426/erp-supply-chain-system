from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_session

from app.api.schemas.user_role import (
    UserRoleCreate,
    UserRoleResponse,
)

from app.api.services.user_role_service import (
    get_user_roles,
    assign_role,
    remove_role,
)

from app.modules.auth.dependency import require_permission

router = APIRouter(
    prefix="/users",
    tags=["用户角色"],
)


@router.get(
    "/{user_id}/roles",
    response_model=list[UserRoleResponse],
    dependencies=[
        Depends(
            require_permission("user:read")
        )
    ],
)
def list_user_roles(
    user_id: int,
    db: Session = Depends(get_session),
):

    return get_user_roles(
        db,
        user_id,
    )


@router.post(
    "/{user_id}/roles",
    response_model=UserRoleResponse,
    dependencies=[
        Depends(
            require_permission("user:update")
        )
    ],
)
def add_user_role(
    user_id: int,
    data: UserRoleCreate,
    db: Session = Depends(get_session),
):

    user_role, status = assign_role(
        db,
        user_id,
        data.role_id,
    )

    if status == "user_not_found":
        raise HTTPException(
            status_code=404,
            detail="用户不存在",
        )

    if status == "role_not_found":
        raise HTTPException(
            status_code=404,
            detail="角色不存在",
        )

    if status == "already_exists":
        raise HTTPException(
            status_code=409,
            detail="用户已经拥有该角色",
        )

    return user_role


@router.delete(
    "/{user_id}/roles/{role_id}",
    dependencies=[
        Depends(
            require_permission("user:update")
        )
    ],
)
def delete_user_role(
    user_id: int,
    role_id: int,
    db: Session = Depends(get_session),
):

    result = remove_role(
        db,
        user_id,
        role_id,
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="用户角色关系不存在",
        )

    return {
        "message": "角色已移除",
    }