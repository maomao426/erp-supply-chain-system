from pydantic import BaseModel, ConfigDict


class UserCreate(BaseModel):

    username: str

    password: str

    email: str | None = None


class UserUpdate(BaseModel):

    username: str | None = None

    email: str | None = None

    is_active: bool | None = None


class UserResponse(BaseModel):

    id: int

    username: str

    email: str | None = None

    is_active: bool

    roles: list[str] = []

    model_config = ConfigDict(
        from_attributes=True
    )
