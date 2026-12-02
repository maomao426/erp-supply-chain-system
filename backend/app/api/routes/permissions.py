from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_session

from app.api.schemas.permission import (
    PermissionCreate,
    PermissionUpdate,
    PermissionResponse,
)

from app.api.services.permission_service import (
    get_permissions,
    get_permission,
    create_permission,
    update_permission,
    delete_permission,
)

from app.modules.auth.dependency import require_permission


router = APIRouter(
    prefix="/permissions",
    tags=["权限管理"],
)


# =========================================================
# 获取权限列表
# 权限：permission:read
# =========================================================

@router.get(
    "",
    response_model=list[PermissionResponse],
    summary="获取权限列表",
    dependencies=[
        Depends(
            require_permission("permission:read")
        )
    ],
)
def list_permissions(
    db: Session = Depends(get_session),
):

    return get_permissions(db)


# =========================================================
# 获取权限详情
# 权限：permission:read
# =========================================================

@router.get(
    "/{permission_id}",
    response_model=PermissionResponse,
    summary="获取权限详情",
    dependencies=[
        Depends(
            require_permission("permission:read")
        )
    ],
)
def get_permission_detail(
    permission_id: int,
    db: Session = Depends(get_session),
):

    permission = get_permission(
        db,
        permission_id,
    )

    if not permission:

        raise HTTPException(
            status_code=404,
            detail="权限不存在",
        )

    return permission


# =========================================================
# 创建权限
# 权限：permission:create
# =========================================================

@router.post(
    "",
    response_model=PermissionResponse,
    summary="创建权限",
    dependencies=[
        Depends(
            require_permission("permission:create")
        )
    ],
)
def create_permission_api(
    data: PermissionCreate,
    db: Session = Depends(get_session),
):

    permission = create_permission(
        db,
        data,
    )

    if not permission:

        raise HTTPException(
            status_code=400,
            detail="权限 code 已存在",
        )

    return permission


# =========================================================
# 修改权限
# 权限：permission:update
# =========================================================

@router.put(
    "/{permission_id}",
    response_model=PermissionResponse,
    summary="修改权限",
    dependencies=[
        Depends(
            require_permission("permission:update")
        )
    ],
)
def update_permission_api(
    permission_id: int,
    data: PermissionUpdate,
    db: Session = Depends(get_session),
):

    permission = update_permission(
        db,
        permission_id,
        data,
    )

    if not permission:

        raise HTTPException(
            status_code=404,
            detail="权限不存在",
        )

    return permission


# =========================================================
# 删除权限
# 权限：permission:delete
# =========================================================

@router.delete(
    "/{permission_id}",
    summary="删除权限",
    dependencies=[
        Depends(
            require_permission("permission:delete")
        )
    ],
)
def delete_permission_api(
    permission_id: int,
    db: Session = Depends(get_session),
):

    permission = delete_permission(
        db,
        permission_id,
    )

    if not permission:

        raise HTTPException(
            status_code=404,
            detail="权限不存在",
        )

    return {
        "message": "权限删除成功",
        "id": permission_id,
    }