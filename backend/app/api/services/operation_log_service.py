from sqlalchemy.orm import Session

from app.models.operation_log import OperationLog



class OperationLogService:


    @staticmethod
    def create_log(
        db: Session,
        data: dict
    ):

        log = OperationLog(
            **data
        )

        db.add(log)

        db.commit()

        db.refresh(log)

        return log



    @staticmethod
    def get_logs(
        db: Session,
        limit: int = 100
    ):

        return (
            db.query(OperationLog)
            .order_by(
                OperationLog.created_time.desc()
            )
            .limit(limit)
            .all()
        )