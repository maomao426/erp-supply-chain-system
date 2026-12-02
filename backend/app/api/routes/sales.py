from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_session

from app.models.sale import Sale
from app.models.user import User

from app.modules.auth.data_scope import apply_data_scope
from app.modules.auth.dependency import (
    require_permission,
    get_current_user
)


router = APIRouter(
    prefix="/sales",
    tags=["销售管理"],
)



# =========================================================
# GET 查询销售列表
# =========================================================

@router.get(
    "",
    dependencies=[
        Depends(
            require_permission("sales:read")
        )
    ],
)
def get_sales(

    page: int = 1,

    page_size: int = 10,

    db: Session = Depends(get_session),

    current_user: User = Depends(
        get_current_user
    )

):

    query = db.query(Sale)


    # ================================
    # 统一数据权限
    # ================================

    query = apply_data_scope(
        db,
        query,
        Sale,
        current_user
    )


    total = query.count()


    sales = (
        query
        .order_by(
            Sale.id.desc()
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

                "id": sale.id,

                "order_no": sale.order_no,

                "customer_name": sale.customer_name,

                "amount": float(
                    sale.amount
                ),

                "status": sale.status,

                "user_id": sale.user_id,

                "created_time": sale.created_time

            }

            for sale in sales

        ]

    }



# =========================================================
# POST 创建销售单
# =========================================================


@router.post(
    "",
    dependencies=[
        Depends(
            require_permission("sales:create")
        )
    ],
)
def create_sale(

    data: dict,

    db: Session = Depends(get_session),

    current_user: User = Depends(
        get_current_user
    )

):

    sale = Sale(

        order_no=data.get(
            "order_no"
        ),

        customer_name=data.get(
            "customer_name"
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


    db.add(sale)

    db.commit()

    db.refresh(sale)


    return {

        "id": sale.id,

        "message": "销售单创建成功"

    }



# =========================================================
# PUT 修改销售单
# =========================================================


@router.put(
    "/{sale_id}",
    dependencies=[
        Depends(
            require_permission("sales:update")
        )
    ],
)
def update_sale(

    sale_id: int,

    data: dict,

    db: Session = Depends(get_session),

    current_user: User = Depends(
        get_current_user
    )

):

    sale = (
        db.query(Sale)
        .filter(
            Sale.id == sale_id
        )
        .first()
    )


    if not sale:

        raise HTTPException(
            status_code=404,
            detail="销售单不存在"
        )


    # ================================
    # 数据权限检查
    # ================================

    query = (
        db.query(Sale)
        .filter(
            Sale.id == sale_id
        )
    )


    query = apply_data_scope(
        db,
        query,
        Sale,
        current_user
    )


    allowed_sale = query.first()


    if not allowed_sale:

        raise HTTPException(
            status_code=403,
            detail="没有权限修改该销售单"
        )



    # ================================
    # 更新字段
    # ================================

    for key in [

        "order_no",

        "customer_name",

        "amount",

        "status"

    ]:

        if key in data:

            setattr(
                sale,
                key,
                data[key]
            )


    db.commit()

    db.refresh(sale)


    return {

        "message": "销售单修改成功"

    }



# =========================================================
# DELETE 删除销售单
# =========================================================


@router.delete(
    "/{sale_id}",
    dependencies=[
        Depends(
            require_permission("sales:delete")
        )
    ]
)
def delete_sale(

    sale_id: int,

    db: Session = Depends(get_session),

    current_user: User = Depends(
        get_current_user
    )

):

    sale = (
        db.query(Sale)
        .filter(
            Sale.id == sale_id
        )
        .first()
    )


    if not sale:

        raise HTTPException(
            status_code=404,
            detail="销售单不存在"
        )


    # ================================
    # 数据权限检查
    # ================================

    query = (
        db.query(Sale)
        .filter(
            Sale.id == sale_id
        )
    )


    query = apply_data_scope(
        db,
        query,
        Sale,
        current_user
    )


    allowed_sale = query.first()


    if not allowed_sale:

        raise HTTPException(
            status_code=403,
            detail="没有权限删除该销售单"
        )


    db.delete(sale)

    db.commit()


    return {

        "message": "销售单删除成功"

    }