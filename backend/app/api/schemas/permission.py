from pydantic import BaseModel


class PermissionBase(BaseModel):

    name: str

    code: str

    description: str | None = None


class PermissionCreate(PermissionBase):
    pass


class PermissionUpdate(BaseModel):

    name: str | None = None

    code: str | None = None

    description: str | None = None

    is_active: bool | None = None


class PermissionResponse(PermissionBase):

    id: int

    is_active: bool

    class Config:
        from_attributes = True