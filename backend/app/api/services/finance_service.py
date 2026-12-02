from sqlalchemy.orm import Session

from app.models.finance import Finance


def get_finance_records(
    db: Session
):
    return (
        db.query(Finance)
        .order_by(Finance.id.desc())
        .all()
    )


def get_finance_record(
    db: Session,
    finance_id: int
):
    return (
        db.query(Finance)
        .filter(
            Finance.id == finance_id
        )
        .first()
    )


def create_finance_record(
    db: Session,
    type: str,
    amount,
    description: str | None,
    status: str
):
    finance = Finance(
        type=type,
        amount=amount,
        description=description,
        status=status
    )

    db.add(finance)
    db.commit()
    db.refresh(finance)

    return finance


def update_finance_record(
    db: Session,
    finance_id: int,
    data: dict
):
    finance = get_finance_record(
        db,
        finance_id
    )

    if not finance:
        return None

    for key, value in data.items():
        setattr(
            finance,
            key,
            value
        )

    db.commit()
    db.refresh(finance)

    return finance


def delete_finance_record(
    db: Session,
    finance_id: int
):
    finance = get_finance_record(
        db,
        finance_id
    )

    if not finance:
        return None

    db.delete(finance)
    db.commit()

    return finance
