from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database.session import get_session

from app.modules.auth.schema import (
    UserRegister,
    TokenResponse,
)

from app.modules.auth.service import (
    create_user,
    authenticate_user,
)

from app.modules.auth.security import (
    create_access_token,
)

from app.modules.auth.dependency import get_current_user
from app.models.user import User

router = APIRouter(
    prefix="/auth",
    tags=["认证"],
)


# =========================================================
# 用户注册
# =========================================================

@router.post(
    "/register",
    summary="用户注册",
)
def register(
    user: UserRegister,
    db: Session = Depends(get_session),
):
    """
    用户注册接口

    请求 JSON：

    {
        "username": "maomao",
        "password": "123456",
        "email": "test@example.com"
    }
    """

    return create_user(
        db=db,
        username=user.username,
        password=user.password,
        email=user.email,
    )


# =========================================================
# 用户登录
# =========================================================

@router.post(
    "/login",
    response_model=TokenResponse,
    summary="用户登录",
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_session),
):
    """
    OAuth2 密码模式登录。

    注意：
    这里不能使用 UserLogin JSON。

    Swagger Authorize 会发送：

    username=xxx
    password=xxx

    Content-Type:
    application/x-www-form-urlencoded
    """

    db_user = authenticate_user(
        db=db,
        username=form_data.username,
        password=form_data.password,
    )

    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            headers={
                "WWW-Authenticate": "Bearer"
            },
        )

    access_token = create_access_token(
        {
            "sub": str(db_user.username)
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }
@router.get(
    "/me",
    summary="获取当前用户",
)
def get_me(
    current_user: User = Depends(get_current_user),
):

    roles = []

    permissions = []


    for user_role in current_user.user_roles:

        role = user_role.role


        roles.append(
            {
                "id": role.id,
                "name": role.name,
                "code": role.code
            }
        )


        for role_permission in role.role_permissions:

            permission = role_permission.permission


            permissions.append(
                permission.code
            )



    return {

        "id": current_user.id,

        "username": current_user.username,

        "email": current_user.email,

        "is_active": current_user.is_active,


        "roles": roles,


        "permissions": list(
            set(permissions)
        )

    }