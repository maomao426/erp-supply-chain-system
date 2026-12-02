from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime

from app.models.base import Base


class Category(Base):

    __tablename__ = "categories"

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

    parent_id = Column(
        Integer,
        nullable=True,
        default=0,
        index=True
    )

    sort = Column(
        Integer,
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
