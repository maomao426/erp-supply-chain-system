from sqlalchemy.orm import Session

from app.models.data_permission import DataPermission


class DataPermissionService:


    @staticmethod
    def create(
        db: Session,
        data: dict
    ):

        permission = DataPermission(
            **data
        )

        db.add(permission)

        db.commit()

        db.refresh(permission)

        return permission



    @staticmethod
    def get_all(
        db: Session
    ):

        return (
            db.query(DataPermission)
            .all()
        )



    @staticmethod
    def get_by_user(
        db: Session,
        user_id: int
    ):

        return (
            db.query(DataPermission)
            .filter(
                DataPermission.user_id == user_id
            )
            .all()
        )



    @staticmethod
    def get_by_role(
        db: Session,
        role_id: int
    ):

        return (
            db.query(DataPermission)
            .filter(
                DataPermission.role_id == role_id
            )
            .all()
        )