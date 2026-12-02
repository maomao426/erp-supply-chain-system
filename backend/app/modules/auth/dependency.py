from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_session

from app.models.user import User
from app.models.user_role import UserRole
from app.models.role import Role
from app.models.role_permission import RolePermission
from app.models.permission import Permission

from app.modules.auth.security import (
    oauth2_scheme,
    decode_access_token,
)


# =========================================================
# 获取当前登录用户
# =========================================================

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_session),
) -> User:
    print("收到TOKEN:", token)
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="无效的认证凭据",
        headers={
            "WWW-Authenticate": "Bearer"
        },
    )

    payload = decode_access_token(token)

    if payload is None:
        raise credentials_exception

    username = payload.get("sub")

    if not username:
        raise credentials_exception

    user = (
        db.query(User)
        .filter(
            User.username == username
        )
        .first()
    )

    if user is None:
        raise credentials_exception

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="用户已被禁用",
        )

    return user


# =========================================================
# 权限检查
# =========================================================

def require_permission(permission_code: str):

    def permission_dependency(
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_session),
    ):

        # -------------------------------------------------
        # 查询当前用户是否拥有指定权限
        # -------------------------------------------------

        permission = (
            db.query(Permission)
            .join(
                RolePermission,
                RolePermission.permission_id == Permission.id,
            )
            .join(
                Role,
                Role.id == RolePermission.role_id,
            )
            .join(
                UserRole,
                UserRole.role_id == Role.id,
            )
            .filter(
                UserRole.user_id == current_user.id,
                Permission.code == permission_code,
                Permission.is_active == True,
            )
            .first()
        )

        # -------------------------------------------------
        # 没有权限
        # -------------------------------------------------

        if permission is None:

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"没有权限: {permission_code}",
            )

        return True

    return permission_dependency
