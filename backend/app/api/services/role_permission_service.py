from sqlalchemy.orm import Session

from app.models.role_permission import RolePermission
from app.models.role import Role
from app.models.permission import Permission


class RolePermissionService:

    @staticmethod
    def get_role_permissions(
        db: Session,
        role_id: int,
    ):
        return (
            db.query(RolePermission)
            .filter(
                RolePermission.role_id == role_id
            )
            .all()
        )

    @staticmethod
    def get_role_permission(
        db: Session,
        role_id: int,
        permission_id: int,
    ):
        return (
            db.query(RolePermission)
            .filter(
                RolePermission.role_id == role_id,
                RolePermission.permission_id == permission_id,
            )
            .first()
        )

    @staticmethod
    def assign_permission(
        db: Session,
        role_id: int,
        permission_id: int,
    ):
        role = (
            db.query(Role)
            .filter(Role.id == role_id)
            .first()
        )

        if not role:
            return None, "role_not_found"

        permission = (
            db.query(Permission)
            .filter(Permission.id == permission_id)
            .first()
        )

        if not permission:
            return None, "permission_not_found"

        existing = RolePermissionService.get_role_permission(
            db,
            role_id,
            permission_id,
        )

        if existing:
            return existing, "already_exists"

        role_permission = RolePermission(
            role_id=role_id,
            permission_id=permission_id,
        )

        db.add(role_permission)

        db.commit()

        db.refresh(role_permission)

        return role_permission, "created"

    @staticmethod
    def remove_permission(
        db: Session,
        role_id: int,
        permission_id: int,
    ):
        role_permission = (
            RolePermissionService.get_role_permission(
                db,
                role_id,
                permission_id,
            )
        )

        if not role_permission:
            return None

        db.delete(role_permission)

        db.commit()

        return role_permission