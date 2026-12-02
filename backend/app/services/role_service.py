from sqlalchemy.orm import Session

from app.models.role import Role
from app.schemas.role import RoleCreate
from app.schemas.role import RoleUpdate


class RoleService:

    @staticmethod
    def get_roles(
        db: Session
    ):

        return (
            db.query(Role)
            .order_by(Role.id)
            .all()
        )


    @staticmethod
    def get_role(
        db: Session,
        role_id: int
    ):

        return (
            db.query(Role)
            .filter(Role.id == role_id)
            .first()
        )


    @staticmethod
    def get_role_by_code(
        db: Session,
        code: str
    ):

        return (
            db.query(Role)
            .filter(Role.code == code)
            .first()
        )


    @staticmethod
    def create_role(
        db: Session,
        data: RoleCreate
    ):

        role = Role(
            name=data.name,
            code=data.code,
            description=data.description,
            is_active=True
        )

        db.add(role)

        db.commit()

        db.refresh(role)

        return role


    @staticmethod
    def update_role(
        db: Session,
        role: Role,
        data: RoleUpdate
    ):

        update_data = data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():

            setattr(
                role,
                field,
                value
            )

        db.commit()

        db.refresh(role)

        return role


    @staticmethod
    def delete_role(
        db: Session,
        role: Role
    ):

        db.delete(role)

        db.commit()