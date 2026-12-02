from pydantic import BaseModel
from datetime import datetime


class CustomerCreate(BaseModel):

    name: str

    code: str

    contact_name: str | None = None

    phone: str | None = None

    address: str | None = None

    level: str = "normal"

    status: str = "active"



class CustomerUpdate(BaseModel):

    name: str | None = None

    code: str | None = None

    contact_name: str | None = None

    phone: str | None = None

    address: str | None = None

    level: str | None = None

    status: str | None = None



class CustomerResponse(BaseModel):

    id: int

    name: str

    code: str

    contact_name: str | None

    phone: str | None

    address: str | None

    level: str

    status: str

    created_time: datetime


    class Config:

        from_attributes = True