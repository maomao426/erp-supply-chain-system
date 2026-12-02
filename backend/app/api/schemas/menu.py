from pydantic import BaseModel
from typing import Optional


class MenuBase(BaseModel):

    name: str

    path: str

    component: Optional[str] = None

    parent_id: int = 0

    icon: Optional[str] = None

    sort: int = 0

    permission_code: Optional[str] = None


class MenuCreate(MenuBase):
    pass



class MenuUpdate(BaseModel):

    name: Optional[str] = None

    path: Optional[str] = None

    component: Optional[str] = None

    parent_id: Optional[int] = None

    icon: Optional[str] = None

    sort: Optional[int] = None

    permission_code: Optional[str] = None

    is_active: Optional[bool] = None



class MenuResponse(MenuBase):

    id: int

    is_active: bool


    class Config:
        from_attributes = True