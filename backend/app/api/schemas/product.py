from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class ProductCreate(BaseModel):

    name: str

    sku: str

    category_id: int | None = None

    warehouse_id: int | None = None

    price: Decimal = 0

    cost: Decimal = 0

    unit: str = "个"

    status: str = "active"

    description: str | None = None


class ProductUpdate(BaseModel):

    name: str | None = None

    sku: str | None = None

    category_id: int | None = None

    warehouse_id: int | None = None

    price: Decimal | None = None

    cost: Decimal | None = None

    unit: str | None = None

    status: str | None = None

    description: str | None = None


class ProductResponse(BaseModel):

    id: int

    name: str

    sku: str

    category_id: int | None = None

    warehouse_id: int | None = None

    price: Decimal

    cost: Decimal

    unit: str

    status: str

    description: str | None = None

    created_time: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
