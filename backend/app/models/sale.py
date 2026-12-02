from sqlalchemy import Column, Integer, String, Numeric, DateTime
from datetime import datetime

from app.models.base import Base


class Sale(Base):

    __tablename__ = "sales"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    order_no = Column(
        String(50),
        unique=True,
        nullable=False,
        index=True
    )


    customer_name = Column(
        String(100),
        nullable=False
    )


    amount = Column(
        Numeric(12, 2),
        nullable=False,
        default=0
    )


    status = Column(
        String(20),
        nullable=False,
        default="pending"
    )


    # 数据权限归属用户
    user_id = Column(
        Integer,
        nullable=True,
        index=True
    )


    created_time = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )