from datetime import datetime

from pydantic import BaseModel, ConfigDict



class OperationLogBase(BaseModel):

    user_id: int | None = None

    username: str

    module: str

    operation: str

    method: str

    url: str

    ip: str | None = None



class OperationLogResponse(OperationLogBase):

    id: int

    created_time: datetime


    model_config = ConfigDict(
        from_attributes=True
    )