from sqlalchemy.orm import Session

from app.models.user_role import UserRole
from app.models.user import User
from app.models.role import Role


def get_user_roles(
    db: Session,
    user_id: int,
):

    return (
        db.query(UserRole)
        .filter(
            UserRole.user_id == user_id
        )
        .all()
    )


def get_user_role(
    db: Session,
    user_id: int,
    role_id: int,
):

    return (
        db.query(UserRole)
        .filter(
            UserRole.user_id == user_id,
            UserRole.role_id == role_id,
        )
        .first()
    )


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

    if not user:
        return None, "user_not_found"

    role = (
        db.query(Role)
        .filter(Role.id == role_id)
        .first()
    )

    if not role:
        return None, "role_not_found"

    existing = get_user_role(
        db,
        user_id,
        role_id,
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


def remove_role(
    db: Session,
    user_id: int,
    role_id: int,
):

    user_role = get_user_role(
        db,
        user_id,
        role_id,
    )

    if not user_role:
        return None

    db.delete(user_role)

    db.commit()

    return user_role