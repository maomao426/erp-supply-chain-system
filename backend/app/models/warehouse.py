from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime

from app.models.base import Base


class Warehouse(Base):

    __tablename__ = "warehouses"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(100),
        nullable=False,
        index=True
    )

    code = Column(
        String(50),
        unique=True,
        nullable=False,
        index=True
    )

    location = Column(
        String(200),
        nullable=True
    )

    manager = Column(
        String(50),
        nullable=True
    )

    phone = Column(
        String(30),
        nullable=True
    )

    capacity = Column(
        Integer,
        nullable=True,
        default=0
    )

    is_active = Column(
        Boolean,
        default=True,
        nullable=False
    )

    description = Column(
        String(255),
        nullable=True
    )

    created_time = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )
