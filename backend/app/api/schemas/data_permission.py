from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DataPermissionBase(BaseModel):

    user_id: int | None = None

    role_id: int | None = None

    scope_type: str

    department_id: int | None = None



class DataPermissionCreate(DataPermissionBase):

    pass



class DataPermissionResponse(DataPermissionBase):

    id: int

    created_time: datetime


    model_config = ConfigDict(
        from_attributes=True
    )