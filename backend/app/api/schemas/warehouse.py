from datetime import datetime

from pydantic import BaseModel, ConfigDict


class WarehouseCreate(BaseModel):

    name: str

    code: str

    location: str | None = None

    manager: str | None = None

    phone: str | None = None

    capacity: int = 0

    is_active: bool = True

    description: str | None = None


class WarehouseUpdate(BaseModel):

    name: str | None = None

    code: str | None = None

    location: str | None = None

    manager: str | None = None

    phone: str | None = None

    capacity: int | None = None

    is_active: bool | None = None

    description: str | None = None


class WarehouseResponse(BaseModel):

    id: int

    name: str

    code: str

    location: str | None = None

    manager: str | None = None

    phone: str | None = None

    capacity: int

    is_active: bool

    description: str | None = None

    created_time: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
