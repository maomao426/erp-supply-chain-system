from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.session import get_session

from app.api.schemas.finance import (
    FinanceCreate,
    FinanceUpdate,
    FinanceResponse,
)

from app.api.services.finance_service import (
    get_finance_records,
    get_finance_record,
    create_finance_record,
    update_finance_record,
    delete_finance_record,
)

from app.models.finance import Finance

from app.modules.auth.dependency import require_permission


router = APIRouter(
    prefix="/finance",
    tags=["财务管理"],
)


@router.get(
    "",
    response_model=list[FinanceResponse],
    dependencies=[
        Depends(
            require_permission("finance:read")
        )
    ],
)
def list_finance(
    db: Session = Depends(get_session),
):
    return get_finance_records(db)


# ================================
# 财务统计
# ================================

@router.get(
    "/statistics",
    dependencies=[
        Depends(
            require_permission("finance:read")
        )
    ],
)
def finance_statistics(
    db: Session = Depends(get_session),
):
    income = (
        db.query(
            func.coalesce(
                func.sum(Finance.amount),
                0
            )
        )
        .filter(Finance.type == "income")
        .scalar()
    )

    expense = (
        db.query(
            func.coalesce(
                func.sum(Finance.amount),
                0
            )
        )
        .filter(Finance.type == "expense")
        .scalar()
    )

    record_count = (
        db.query(Finance)
        .count()
    )

    income = float(income or 0)
    expense = float(expense or 0)

    return {
        "total_income": income,
        "total_expense": expense,
        "balance": income - expense,
        "record_count": record_count,
    }


@router.get(
    "/{finance_id}",
    response_model=FinanceResponse,
    dependencies=[
        Depends(
            require_permission("finance:read")
        )
    ],
)
def get_finance_detail(
    finance_id: int,
    db: Session = Depends(get_session),
):
    finance = get_finance_record(
        db,
        finance_id
    )

    if not finance:
        raise HTTPException(
            status_code=404,
            detail="财务记录不存在"
        )

    return finance


@router.post(
    "",
    response_model=FinanceResponse,
    dependencies=[
        Depends(
            require_permission("finance:create")
        )
    ],
)
def create_finance(
    data: FinanceCreate,
    db: Session = Depends(get_session),
):
    return create_finance_record(
        db=db,
        type=data.type,
        amount=data.amount,
        description=data.description,
        status=data.status,
    )


@router.put(
    "/{finance_id}",
    response_model=FinanceResponse,
    dependencies=[
        Depends(
            require_permission("finance:update")
        )
    ],
)
def update_finance(
    finance_id: int,
    data: FinanceUpdate,
    db: Session = Depends(get_session),
):
    finance = update_finance_record(
        db,
        finance_id,
        data.model_dump(
            exclude_unset=True
        )
    )

    if not finance:
        raise HTTPException(
            status_code=404,
            detail="财务记录不存在"
        )

    return finance


@router.delete(
    "/{finance_id}",
    dependencies=[
        Depends(
            require_permission("finance:delete")
        )
    ],
)
def delete_finance(
    finance_id: int,
    db: Session = Depends(get_session),
):
    finance = delete_finance_record(
        db,
        finance_id
    )

    if not finance:
        raise HTTPException(
            status_code=404,
            detail="财务记录不存在"
        )

    return {
        "message": "财务记录删除成功",
        "finance_id": finance_id
    }