from datetime import datetime
from sqlalchemy.orm import relationship
from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import UniqueConstraint
from sqlalchemy.orm import relationship
from app.database.session import Base


class RolePermission(Base):

    __tablename__ = "role_permissions"

    __table_args__ = (
        UniqueConstraint(
            "role_id",
            "permission_id",
            name="uq_role_permission",
        ),
    )

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    role_id = Column(
        Integer,
        ForeignKey("roles.id"),
        nullable=False,
    )

    permission_id = Column(
        Integer,
        ForeignKey("permissions.id"),
        nullable=False,
    )

    created_time = Column(
        DateTime,
        default=datetime.utcnow,
    )
    
    role = relationship(
        "Role",
        back_populates="role_permissions",
    )

    permission = relationship(
        "Permission",
        back_populates="role_permissions",
        lazy="joined",
    )
