from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.session import Base


class Role(Base):

    __tablename__ = "roles"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(50),
        unique=True,
        nullable=False
    )

    code = Column(
        String(50),
        unique=True,
        nullable=False,
        index=True
    )

    description = Column(
        String(255)
    )

    is_active = Column(
        Boolean,
        default=True,
        nullable=False
    )

    created_time = Column(
        DateTime,
        default=datetime.utcnow
    )

    user_roles = relationship(
        "UserRole",
        back_populates="role",
    )

    role_permissions = relationship(
        "RolePermission",
        back_populates="role",
    )