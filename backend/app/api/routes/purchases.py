from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_session

from app.models.purchase import Purchase
from app.models.user import User

from app.modules.auth.dependency import (
    require_permission,
    get_current_user
)
from app.models.user import User
from app.modules.auth.data_scope import apply_data_scope


router = APIRouter(
    prefix="/purchases",
    tags=["采购管理"],
)

current_user: User = Depends(get_current_user)
# =========================================================
# GET 获取采购列表
# =========================================================

@router.get(
    "",
    dependencies=[
        Depends(
            require_permission("purchase:read")
        )
    ],
)
def get_purchases(
    page: int = 1,
    page_size: int = 10,

    db: Session = Depends(get_session),

    current_user: User = Depends(
        get_current_user
    ),
):

    query = db.query(Purchase)


    # ===============================
    # 统一数据权限过滤
    # ===============================

    query = apply_data_scope(
        db,
        query,
        Purchase,
        current_user
    )


    total = query.count()


    purchases = (
        query
        .order_by(
            Purchase.id.desc()
        )
        .offset(
            (page - 1) * page_size
        )
        .limit(
            page_size
        )
        .all()
    )


    return {

        "total": total,

        "page": page,

        "page_size": page_size,

        "items": [

            {
                "id": purchase.id,

                "order_no": purchase.order_no,

                "supplier_name": purchase.supplier_name,

                "amount": float(
                    purchase.amount
                ),

                "status": purchase.status,

                "created_time": purchase.created_time,

            }

            for purchase in purchases

        ]

    }



# =========================================================
# POST 创建采购单
# =========================================================

@router.post(
    "",
    dependencies=[
        Depends(
            require_permission("purchase:create")
        )
    ],
)
def create_purchase(

    data: dict,

    db: Session = Depends(get_session),

    current_user: User = Depends(
        get_current_user
    ),

):


    purchase = Purchase(

        order_no=data.get(
            "order_no"
        ),

        supplier_name=data.get(
            "supplier_name"
        ),

        amount=data.get(
            "amount",
            0
        ),

        status=data.get(
            "status",
            "pending"
        ),
        
        user_id=current_user.id
    )


    db.add(purchase)

    db.commit()

    db.refresh(purchase)


    return {

        "id": purchase.id,

        "order_no": purchase.order_no,

        "message": "采购单创建成功"

    }



# =========================================================
# PUT 修改采购单
# =========================================================

@router.put(
    "/{purchase_id}",
    dependencies=[
        Depends(
            require_permission("purchase:update")
        )
    ],
)
def update_purchase(

    purchase_id: int,

    data: dict,

    db: Session = Depends(get_session),

    current_user: User = Depends(
        get_current_user
    ),

):


    purchase = (
        db.query(Purchase)
        .filter(
            Purchase.id == purchase_id
        )
        .first()
    )


    if not purchase:

        return {
            "message": "采购单不存在"
        }



    for key in [

        "order_no",

        "supplier_name",

        "amount",

        "status",

    ]:

        if key in data:

            setattr(
                purchase,
                key,
                data[key]
            )



    db.commit()

    db.refresh(purchase)


    return {

        "id": purchase.id,

        "message": "采购单修改成功"

    }



# =========================================================
# DELETE 删除采购单
# =========================================================

@router.delete(
    "/{purchase_id}",
    dependencies=[
        Depends(
            require_permission("purchase:delete")
        )
    ],
)
def delete_purchase(

    purchase_id: int,

    db: Session = Depends(get_session),

    current_user: User = Depends(
        get_current_user
    ),

):


    purchase = (
        db.query(Purchase)
        .filter(
            Purchase.id == purchase_id
        )
        .first()
    )


    if not purchase:

        return {

            "message": "采购单不存在"

        }



    db.delete(purchase)

    db.commit()


    return {

        "message": "采购单删除成功",

        "purchase_id": purchase_id,

    }