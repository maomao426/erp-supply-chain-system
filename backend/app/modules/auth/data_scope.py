from sqlalchemy.orm import Session

from app.models.data_permission import DataPermission

from app.models.user import User

def get_data_scope(
    db: Session,
    user_id: int
):
    """
    获取用户数据权限范围
    """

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

def apply_data_scope(
    db: Session,
    query,
    model,
    current_user
):

    scope = get_data_scope(
        db,
        current_user.id
    )


    if scope == "SELF":

        query = query.filter(
            model.user_id == current_user.id
        )


    elif scope == "DEPARTMENT":

        query = (
            query
            .join(
                User,
                model.user_id == User.id
            )
            .filter(
                User.department_id == current_user.department_id
            )
        )


    elif scope == "ALL":

        pass


    return query