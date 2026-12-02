from datetime import datetime

from pydantic import BaseModel


class UserRoleCreate(BaseModel):
    role_id: int


class UserRoleResponse(BaseModel):
    id: int
    user_id: int
    role_id: int
    created_time: datetime | None = None

    class Config:
        from_attributes = True
