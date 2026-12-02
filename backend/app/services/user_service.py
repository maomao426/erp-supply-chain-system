from sqlalchemy.orm import Session

from app.models.user import User
from app.models.user_role import UserRole
from app.models.role import Role
from app.schemas.user import UserCreate
from app.schemas.user import UserUpdate

from app.modules.auth.security import hash_password


class UserService:

    @staticmethod
    def get_users(
        db: Session
    ):

        return (
            db.query(User)
            .order_by(User.id)
            .all()
        )


    @staticmethod
    def get_user(
        db: Session,
        user_id: int
    ):

        return (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )


    @staticmethod
    def get_user_by_username(
        db: Session,
        username: str
    ):

        return (
            db.query(User)
            .filter(User.username == username)
            .first()
        )


    @staticmethod
    def create_user(
        db: Session,
        data: UserCreate
    ):

        user = User(
            username=data.username,
            password=hash_password(data.password),
            email=data.email,
            is_active=True
        )

        db.add(user)

        db.commit()

        db.refresh(user)

        return user


    @staticmethod
    def update_user(
        db: Session,
        user: User,
        data: UserUpdate
    ):

        update_data = data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():

            setattr(
                user,
                field,
                value
            )

        db.commit()

        db.refresh(user)

        return user


    @staticmethod
    def delete_user(
        db: Session,
        user: User
    ):

        db.delete(user)

        db.commit()
        
    @staticmethod
    def assign_role(
        db: Session,
        user_id: int,
        role_id: int,
    ):

        user = (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )

        if user is None:
            return None, "user_not_found"

        role = (
            db.query(Role)
            .filter(Role.id == role_id)
            .first()
        )

        if role is None:
            return None, "role_not_found"

        existing = (
            db.query(UserRole)
            .filter(
                UserRole.user_id == user_id,
                UserRole.role_id == role_id,
            )
            .first()
        )

        if existing:
            return existing, "already_exists"

        user_role = UserRole(
            user_id=user_id,
            role_id=role_id,
        )

        db.add(user_role)

        db.commit()

        db.refresh(user_role)

        return user_role, "created"