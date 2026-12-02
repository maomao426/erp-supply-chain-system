from sqlalchemy.orm import Session

from app.models.data_permission import DataPermission



class DataScopeService:


    @staticmethod
    def get_user_scope(
        db: Session,
        user_id:int
    ):

        permission = (
            db.query(DataPermission)
            .filter(
                DataPermission.user_id == user_id
            )
            .first()
        )


        if not permission:

            return "SELF"


        return permission.scope_type