from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field


class FinanceCreate(BaseModel):

    type: str = Field(
        ...,
        max_length=20
    )

    amount: Decimal = Field(
        ...,
        decimal_places=2
    )

    description: str | None = Field(
        default=None,
        max_length=200
    )

    status: str = Field(
        default="completed",
        max_length=20
    )


class FinanceUpdate(BaseModel):

    type: str | None = Field(
        default=None,
        max_length=20
    )

    amount: Decimal | None = Field(
        default=None,
        decimal_places=2
    )

    description: str | None = Field(
        default=None,
        max_length=200
    )

    status: str | None = Field(
        default=None,
        max_length=20
    )


class FinanceResponse(BaseModel):

    id: int

    type: str

    amount: Decimal

    description: str | None

    status: str

    created_time: datetime

    class Config:
        from_attributes = True
