from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.models.base import Base


class OperationLog(Base):

    __tablename__ = "operation_logs"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    user_id = Column(
        Integer,
        nullable=True
    )


    username = Column(
        String(50),
        nullable=False
    )


    module = Column(
        String(50),
        nullable=False
    )


    operation = Column(
        String(100),
        nullable=False
    )


    method = Column(
        String(20),
        nullable=False
    )


    url = Column(
        String(200),
        nullable=False
    )


    ip = Column(
        String(50),
        nullable=True
    )


    created_time = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )