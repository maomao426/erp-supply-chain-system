from pydantic import BaseModel, EmailStr, ConfigDict


# =========================================================
# 注册
# =========================================================

class UserRegister(BaseModel):

    username: str

    password: str

    email: EmailStr | None = None


# =========================================================
# 普通登录 JSON
# =========================================================

class UserLogin(BaseModel):

    username: str

    password: str


# =========================================================
# Token
# =========================================================

class TokenResponse(BaseModel):

    access_token: str

    token_type: str


# =========================================================
# 当前用户
# =========================================================

class UserResponse(BaseModel):

    id: int

    username: str

    email: str | None = None

    roles: list[str] = []

    permissions: list[str] = []

    model_config = ConfigDict(
        from_attributes=True
    )