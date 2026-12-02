from sqlalchemy import Column, Integer, String, Numeric, DateTime
from datetime import datetime

from app.models.base import Base


class Product(Base):

    __tablename__ = "products"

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

    sku = Column(
        String(50),
        unique=True,
        nullable=False,
        index=True
    )

    category_id = Column(
        Integer,
        nullable=True,
        index=True
    )

    warehouse_id = Column(
        Integer,
        nullable=True,
        index=True
    )

    price = Column(
        Numeric(12, 2),
        nullable=False,
        default=0
    )

    cost = Column(
        Numeric(12, 2),
        nullable=False,
        default=0
    )

    unit = Column(
        String(20),
        nullable=False,
        default="个"
    )

    status = Column(
        String(20),
        nullable=False,
        default="active"
    )

    description = Column(
        String(500),
        nullable=True
    )

    created_time = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )
