from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import DateTime

from datetime import datetime

from app.models.base import Base


class Menu(Base):

    __tablename__ = "menus"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    name = Column(
        String(50),
        nullable=False
    )


    path = Column(
        String(100),
        nullable=False
    )


    component = Column(
        String(100)
    )


    parent_id = Column(
        Integer,
        default=0
    )


    icon = Column(
        String(50)
    )


    sort = Column(
        Integer,
        default=0
    )


    permission_code = Column(
        String(100)
    )


    is_active = Column(
        Boolean,
        default=True
    )


    created_time = Column(
        DateTime,
        default=datetime.utcnow
    )