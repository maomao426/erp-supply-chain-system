from sqlalchemy import Column, Integer, String, Numeric, DateTime
from datetime import datetime

from app.models.base import Base
from app.models.user import User

class Inventory(Base):

    __tablename__ = "inventories"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    product_name = Column(
        String(100),
        nullable=False
    )


    sku = Column(
        String(50),
        unique=True,
        nullable=False,
        index=True
    )


    quantity = Column(
        Integer,
        nullable=False,
        default=0
    )


    warehouse = Column(
        String(100),
        nullable=False
    )


    status = Column(
        String(20),
        nullable=False,
        default="normal"
    )


    created_time = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    user_id = Column(
    Integer,
    nullable=True,
    index=True
)