from sqlalchemy import Column, Integer, String, Numeric, DateTime
from datetime import datetime

from app.models.base import Base


class Finance(Base):

    __tablename__ = "finance_records"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    type = Column(
        String(20),
        nullable=False
    )

    amount = Column(
        Numeric(12, 2),
        nullable=False
    )

    description = Column(
        String(200),
        nullable=True
    )

    status = Column(
        String(20),
        nullable=False,
        default="completed"
    )

    created_time = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )