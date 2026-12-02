from datetime import datetime

from pydantic import BaseModel, ConfigDict


class SupplierCreate(BaseModel):

    name: str

    code: str

    contact_name: str | None = None

    phone: str | None = None

    address: str | None = None

    status: str = "active"


class SupplierUpdate(BaseModel):

    name: str | None = None

    code: str | None = None

    contact_name: str | None = None

    phone: str | None = None

    address: str | None = None

    status: str | None = None


class SupplierResponse(BaseModel):

    id: int

    name: str

    code: str

    contact_name: str | None = None

    phone: str | None = None

    address: str | None = None

    status: str

    created_time: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
