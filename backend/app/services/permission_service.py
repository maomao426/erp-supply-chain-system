from sqlalchemy.orm import Session

from app.models.permission import Permission
from app.api.schemas.permission import (
    PermissionCreate,
    PermissionUpdate,
)


def get_permissions(
    db: Session,
):
    return (
        db.query(Permission)
        .order_by(Permission.id)
        .all()
    )


def get_permission(
    db: Session,
    permission_id: int,
):
    return (
        db.query(Permission)
        .filter(
            Permission.id == permission_id
        )
        .first()
    )


def get_permission_by_code(
    db: Session,
    code: str,
):
    return (
        db.query(Permission)
        .filter(
            Permission.code == code
        )
        .first()
    )


def create_permission(
    db: Session,
    permission_data: PermissionCreate,
):

    existing = get_permission_by_code(
        db,
        permission_data.code,
    )

    if existing:
        return None

    permission = Permission(
        name=permission_data.name,
        code=permission_data.code,
        description=permission_data.description,
        is_active=True,
    )

    db.add(permission)

    db.commit()

    db.refresh(permission)

    return permission


def update_permission(
    db: Session,
    permission_id: int,
    permission_data: PermissionUpdate,
):

    permission = get_permission(
        db,
        permission_id,
    )

    if not permission:
        return None

    update_data = permission_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():

        setattr(
            permission,
            key,
            value,
        )

    db.commit()

    db.refresh(permission)

    return permission


def delete_permission(
    db: Session,
    permission_id: int,
):

    permission = get_permission(
        db,
        permission_id,
    )

    if not permission:
        return None

    db.delete(permission)

    db.commit()

    return permission