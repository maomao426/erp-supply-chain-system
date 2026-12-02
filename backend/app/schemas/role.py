from datetime import datetime

from pydantic import BaseModel
from pydantic import ConfigDict


class RoleBase(BaseModel):

    name: str

    code: str

    description: str | None = None


class RoleCreate(RoleBase):

    pass


class RoleUpdate(BaseModel):

    name: str | None = None

    code: str | None = None

    description: str | None = None

    is_active: bool | None = None


class RoleResponse(RoleBase):

    id: int

    is_active: bool

    created_time: datetime | None = None

    model_config = ConfigDict(
        from_attributes=True
    )