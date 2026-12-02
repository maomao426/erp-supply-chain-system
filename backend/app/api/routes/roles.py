from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_session

from app.schemas.role import RoleCreate
from app.schemas.role import RoleResponse
from app.schemas.role import RoleUpdate

from app.modules.auth.dependency import require_permission

from app.services.role_service import RoleService
from app.schemas.role_permission import RolePermissionResponse

from app.services.role_permission_service import RolePermissionService



router = APIRouter(
    prefix="/roles",
    tags=["角色管理"]
)


# =========================================================
# 查询角色列表
# 权限：role:read
# =========================================================

@router.get(
    "",
    response_model=list[RoleResponse],
    dependencies=[
        Depends(
            require_permission("role:read")
        )
    ],
)
def get_roles(
    db: Session = Depends(get_session)
):

    return RoleService.get_roles(db)


# =========================================================
# 查询单个角色
# 权限：role:read
# =========================================================

@router.get(
    "/{role_id}",
    response_model=RoleResponse,
    dependencies=[
        Depends(
            require_permission("role:read")
        )
    ],
)
def get_role(
    role_id: int,
    db: Session = Depends(get_session)
):

    role = RoleService.get_role(
        db,
        role_id
    )

    if not role:

        raise HTTPException(
            status_code=404,
            detail="角色不存在"
        )

    return role


# =========================================================
# 创建角色
# 权限：role:create
# =========================================================

@router.post(
    "",
    response_model=RoleResponse,
    dependencies=[
        Depends(
            require_permission("role:create")
        )
    ],
)
def create_role(
    data: RoleCreate,
    db: Session = Depends(get_session)
):

    existing = RoleService.get_role_by_code(
        db,
        data.code
    )

    if existing:

        raise HTTPException(
            status_code=400,
            detail="角色编码已经存在"
        )

    return RoleService.create_role(
        db,
        data
    )


# =========================================================
# 修改角色
# 权限：role:update
# =========================================================

@router.put(
    "/{role_id}",
    response_model=RoleResponse,
    dependencies=[
        Depends(
            require_permission("role:update")
        )
    ],
)
def update_role(
    role_id: int,
    data: RoleUpdate,
    db: Session = Depends(get_session)
):

    role = RoleService.get_role(
        db,
        role_id
    )

    if not role:

        raise HTTPException(
            status_code=404,
            detail="角色不存在"
        )

    return RoleService.update_role(
        db,
        role,
        data
    )


# =========================================================
# 删除角色
# 权限：role:delete
# =========================================================

@router.delete(
    "/{role_id}",
    dependencies=[
        Depends(
            require_permission("role:delete")
        )
    ],
)
def delete_role(
    role_id: int,
    db: Session = Depends(get_session)
):

    role = RoleService.get_role(
        db,
        role_id
    )

    if not role:

        raise HTTPException(
            status_code=404,
            detail="角色不存在"
        )

    RoleService.delete_role(
        db,
        role
    )

    return {
        "message": "角色删除成功"
    }
# =========================================================
# 查询角色权限
# 权限：role:read
# =========================================================

@router.get(
    "/{role_id}/permissions",
    response_model=list[RolePermissionResponse],
    dependencies=[
        Depends(
            require_permission("role:read")
        )
    ],
)
def get_role_permissions(
    role_id: int,
    db: Session = Depends(get_session),
):

    role = RoleService.get_role(
        db,
        role_id
    )

    if not role:

        raise HTTPException(
            status_code=404,
            detail="角色不存在"
        )

    return RolePermissionService.get_role_permissions(
        db,
        role_id
    )
# =========================================================
# 给角色分配权限
# 权限：role:update
# =========================================================

@router.post(
    "/{role_id}/permissions/{permission_id}",
    response_model=RolePermissionResponse,
    dependencies=[
        Depends(
            require_permission("role:update")
        )
    ],
)
def assign_permission_to_role(
    role_id: int,
    permission_id: int,
    db: Session = Depends(get_session),
):

    role = RoleService.get_role(
        db,
        role_id
    )

    if not role:
        raise HTTPException(
            status_code=404,
            detail="角色不存在"
        )

    result, status = RolePermissionService.assign_permission(
        db,
        role_id,
        permission_id,
    )

    if status == "permission_not_found":
        raise HTTPException(
            status_code=404,
            detail="权限不存在"
        )

    if status == "already_exists":
        raise HTTPException(
            status_code=400,
            detail="角色已经拥有该权限"
        )

    return result
# =========================================================
# 移除角色权限
# 权限：role:update
# =========================================================

@router.delete(
    "/{role_id}/permissions/{permission_id}",
    dependencies=[
        Depends(
            require_permission("role:update")
        )
    ],
)
def remove_permission_from_role(
    role_id: int,
    permission_id: int,
    db: Session = Depends(get_session),
):

    role = RoleService.get_role(
        db,
        role_id
    )

    if not role:
        raise HTTPException(
            status_code=404,
            detail="角色不存在"
        )

    result = RolePermissionService.remove_permission(
        db,
        role_id,
        permission_id,
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="角色没有该权限"
        )

    return {
        "message": "角色权限移除成功",
        "role_id": role_id,
        "permission_id": permission_id,
    }