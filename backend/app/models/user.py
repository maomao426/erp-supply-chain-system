from sqlalchemy import Column

from sqlalchemy import Integer

from sqlalchemy import String

from sqlalchemy import Boolean

from sqlalchemy import DateTime

from sqlalchemy.orm import relationship
from datetime import datetime


from app.database.session import Base



class User(Base):

    __tablename__ = "users"



    id = Column(

        Integer,

        primary_key=True,

        index=True

    )


    username = Column(

        String(50),

        unique=True,

        nullable=False

    )


    password = Column(

        String(255),

        nullable=False

    )


    email = Column(

        String(100)

    )


    is_active = Column(

        Boolean,

        default=True

    )


    created_time = Column(

        DateTime,

        default=datetime.utcnow

    )

    department_id = Column(
        Integer,
        nullable=True,
        index=True
    )

    user_roles = relationship(
        "UserRole",
        back_populates="user",
        cascade="all, delete-orphan",
    )
    @property
    def roles(self):

        return [
            ur.role.name
            for ur in self.user_roles
        ]