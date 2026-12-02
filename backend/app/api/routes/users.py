from fastapi import APIRouter, Depends, HTTPException,Body
from sqlalchemy.orm import Session

from app.database.session import get_session

from app.services.user_service import UserService
from app.services.role_service import RoleService
from app.schemas.user import (
    UserResponse,
    UserCreate,
    UserUpdate,
)
from app.modules.auth.dependency import (
    get_current_user,
    require_permission,
)


router = APIRouter(
    prefix="/users",
    tags=["用户管理"],
)


@router.get(
    "",
    response_model=list[UserResponse],
)
def get_users(
    db: Session = Depends(get_session),
    current_user=Depends(get_current_user),
    _: bool = Depends(
        require_permission("user:read")
    ),
):

    return UserService.get_users(db)


@router.get(
    "/{user_id}",
    response_model=UserResponse,
)
def get_user(
    user_id: int,
    db: Session = Depends(get_session),
    current_user=Depends(get_current_user),
    _: bool = Depends(
        require_permission("user:read")
    ),
):

    user = UserService.get_user(
        db,
        user_id,
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="用户不存在",
        )

    return user

@router.post(
    "/{user_id}/roles/{role_id}",
)
def assign_user_role(
    user_id: int,
    role_id: int,
    db: Session = Depends(get_session),
    current_user=Depends(get_current_user),
    _: bool = Depends(
        require_permission("user:update")
    ),
):

    user = UserService.get_user(
        db,
        user_id,
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="用户不存在",
        )

    role = RoleService.get_role(
        db,
        role_id,
    )

    if role is None:
        raise HTTPException(
            status_code=404,
            detail="角色不存在",
        )

    result, status = UserService.assign_role(
        db,
        user_id,
        role_id,
    )

    if status == "already_exists":
        return {
            "message": "用户已经拥有该角色",
            "user_id": user_id,
            "role_id": role_id,
        }

    return {
        "message": "用户角色分配成功",
        "user_id": user_id,
        "role_id": role_id,
        "role": role.name,
    }
@router.delete(
    "/{user_id}",
)
def delete_user(
    user_id: int,
    db: Session = Depends(get_session),
    current_user=Depends(get_current_user),
    _: bool = Depends(
        require_permission("user:delete")
    ),
):

    user = UserService.get_user(
        db,
        user_id,
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="用户不存在",
        )


    UserService.delete_user(
        db,
        user,
    )


    return {
        "message": "用户删除成功",
        "user_id": user_id,
    }
@router.post(
    "",
    response_model=UserResponse,
)
def create_user(
    data: UserCreate,
    db: Session = Depends(get_session),
    current_user=Depends(get_current_user),
    _: bool = Depends(
        require_permission("user:create")
    ),
):

    existing = UserService.get_user_by_username(
        db,
        data.username,
    )

    if existing is not None:
        raise HTTPException(
            status_code=400,
            detail="用户名已存在",
        )

    return UserService.create_user(
        db,
        data,
    )
@router.put(
    "/{user_id}",
    response_model=UserResponse,
)
def update_user(
    user_id: int,
    data: UserUpdate = Body(...),
    db: Session = Depends(get_session),
    current_user=Depends(get_current_user),
    _: bool = Depends(
        require_permission("user:update")
    ),
):

    user = UserService.get_user(
        db,
        user_id,
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="用户不存在",
        )

    return UserService.update_user(
        db,
        user,
        data,
    )