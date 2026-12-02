from datetime import datetime

from pydantic import BaseModel, ConfigDict


class CategoryCreate(BaseModel):

    name: str

    code: str

    parent_id: int = 0

    sort: int = 0

    is_active: bool = True

    description: str | None = None


class CategoryUpdate(BaseModel):

    name: str | None = None

    code: str | None = None

    parent_id: int | None = None

    sort: int | None = None

    is_active: bool | None = None

    description: str | None = None


class CategoryResponse(BaseModel):

    id: int

    name: str

    code: str

    parent_id: int

    sort: int

    is_active: bool

    description: str | None = None

    created_time: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
