from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.session import get_session
from app.models.sale import Sale
from app.models.purchase import Purchase
from app.models.finance import Finance
from app.modules.auth.dependency import require_permission


router = APIRouter(
    prefix="/report",
    tags=["报表统计"],
)


@router.get(
    "/statistics",
    dependencies=[
        Depends(require_permission("finance:read"))
    ],
)
def get_report_statistics(
    db: Session = Depends(get_session),
):
    total_sales = (
        db.query(
            func.coalesce(
                func.sum(Sale.amount),
                0
            )
        )
        .scalar()
    )

    total_purchases = (
        db.query(
            func.coalesce(
                func.sum(Purchase.amount),
                0
            )
        )
        .scalar()
    )

    total_income = (
        db.query(
            func.coalesce(
                func.sum(Finance.amount),
                0
            )
        )
        .filter(
            Finance.type == "income"
        )
        .scalar()
    )

    total_expense = (
        db.query(
            func.coalesce(
                func.sum(Finance.amount),
                0
            )
        )
        .filter(
            Finance.type == "expense"
        )
        .scalar()
    )

    balance = (
        total_income -
        total_expense
    )

    return {
        "total_sales": float(total_sales),
        "total_purchases": float(total_purchases),
        "total_income": float(total_income),
        "total_expense": float(total_expense),
        "balance": float(balance),
    }