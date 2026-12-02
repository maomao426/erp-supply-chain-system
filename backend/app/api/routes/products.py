from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.session import get_session

from app.api.schemas.product import (
    ProductCreate,
    ProductUpdate,
    ProductResponse,
)

from app.api.services.product_service import (
    get_products,
    get_product,
    create_product,
    update_product,
    delete_product,
)

from app.modules.auth.dependency import require_permission


router = APIRouter(
    prefix="/products",
    tags=["产品管理"],
)


@router.get(
    "",
    dependencies=[
        Depends(
            require_permission("product:read")
        )
    ],
)
def list_products(
    page: int = 1,
    page_size: int = 10,
    keyword: str = Query(
        "",
        description="产品名称或SKU"
    ),
    db: Session = Depends(get_session),
):
    return get_products(
        db,
        page=page,
        page_size=page_size,
        keyword=keyword,
    )


@router.get(
    "/{product_id}",
    response_model=ProductResponse,
    dependencies=[
        Depends(
            require_permission("product:read")
        )
    ],
)
def get_product_detail(
    product_id: int,
    db: Session = Depends(get_session),
):
    product = get_product(db, product_id)

    if not product:
        raise HTTPException(
            status_code=404,
            detail="产品不存在",
        )

    return product


@router.post(
    "",
    response_model=ProductResponse,
    dependencies=[
        Depends(
            require_permission("product:create")
        )
    ],
)
def create_product_api(
    data: ProductCreate,
    db: Session = Depends(get_session),
):
    product = create_product(db, data)

    if product is None:
        raise HTTPException(
            status_code=400,
            detail="产品SKU已存在",
        )

    return product


@router.put(
    "/{product_id}",
    response_model=ProductResponse,
    dependencies=[
        Depends(
            require_permission("product:update")
        )
    ],
)
def update_product_api(
    product_id: int,
    data: ProductUpdate,
    db: Session = Depends(get_session),
):
    product = update_product(
        db,
        product_id,
        data.model_dump(exclude_unset=True),
    )

    if product == "sku_exists":
        raise HTTPException(
            status_code=400,
            detail="产品SKU已存在",
        )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="产品不存在",
        )

    return product


@router.delete(
    "/{product_id}",
    dependencies=[
        Depends(
            require_permission("product:delete")
        )
    ],
)
def delete_product_api(
    product_id: int,
    db: Session = Depends(get_session),
):
    product = delete_product(db, product_id)

    if not product:
        raise HTTPException(
            status_code=404,
            detail="产品不存在",
        )

    return {
        "message": "产品删除成功",
        "product_id": product_id,
    }
