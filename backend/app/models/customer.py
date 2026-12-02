from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.models.base import Base


class Customer(Base):

    __tablename__ = "customers"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    user_id = Column(
        Integer,
        nullable=True,
        index=True
    )



    name = Column(
        String(100),
        nullable=False
    )


    code = Column(
        String(50),
        unique=True,
        nullable=False,
        index=True
    )


    contact_name = Column(
        String(50),
        nullable=True
    )


    phone = Column(
        String(30),
        nullable=True
    )


    address = Column(
        String(200),
        nullable=True
    )


    level = Column(
        String(20),
        nullable=False,
        default="normal"
    )


    status = Column(
        String(20),
        nullable=False,
        default="active"
    )

    created_time = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

   