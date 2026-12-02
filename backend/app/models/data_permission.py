from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.models.base import Base


class DataPermission(Base):

    __tablename__ = "data_permissions"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    user_id = Column(
        Integer,
        nullable=True
    )


    role_id = Column(
        Integer,
        nullable=True
    )


    scope_type = Column(
        String(50),
        nullable=False
    )


    department_id = Column(
        Integer,
        nullable=True
    )


    created_time = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )