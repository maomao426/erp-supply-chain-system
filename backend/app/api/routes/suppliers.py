from fastapi import APIRouter, Depends, HTTPException,Query
from sqlalchemy.orm import Session
from app.models.user import User
from app.modules.auth.dependency import get_current_user
from app.database.session import get_session
from app.api.schemas.supplier import (
    SupplierCreate,
    SupplierUpdate,
    SupplierResponse,
)
from app.api.services.supplier_service import (
    get_suppliers,
    get_supplier,
    create_supplier,
    update_supplier,
    delete_supplier,
)
from app.modules.auth.dependency import require_permission


router = APIRouter(
    prefix="/suppliers",
    tags=["供应商管理"],
)


@router.get(
    "",
    dependencies=[
        Depends(
            require_permission("supplier:read")
        )
    ],
)
def list_suppliers(
    page: int = 1,
    page_size: int = 10,
    keyword: str = Query(
        "",
        description="供应商名称或编码"
    ),
    db: Session = Depends(get_session),
):

    from app.models.supplier import Supplier


    query = db.query(Supplier)


    if keyword:

        query = query.filter(

            (Supplier.name.like(f"%{keyword}%"))
            |
            (Supplier.code.like(f"%{keyword}%"))

        )


    total = query.count()


    suppliers = (
        query
        .order_by(Supplier.id.desc())
        .offset(
            (page - 1) * page_size
        )
        .limit(page_size)
        .all()
    )


    return {

        "total": total,

        "page": page,

        "page_size": page_size,

        "items": suppliers

    }


@router.get(
    "/{supplier_id}",
    response_model=SupplierResponse,
    dependencies=[
        Depends(
            require_permission("supplier:read")
        )
    ],
)
def get_supplier_detail(
    supplier_id: int,
    db: Session = Depends(get_session),
):
    supplier = get_supplier(
        db,
        supplier_id,
    )

    if not supplier:
        raise HTTPException(
            status_code=404,
            detail="供应商不存在",
        )

    return supplier


@router.post(
    "",
    response_model=SupplierResponse,
    dependencies=[
        Depends(
            require_permission("supplier:create")
        )
    ],
)
def create_supplier_api(
    data: SupplierCreate,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    supplier = create_supplier(
        db=db,
        name=data.name,
        code=data.code,
        contact_name=data.contact_name,
        phone=data.phone,
        address=data.address,
        status=data.status,
        user_id=current_user.id
    )

    if supplier is None:
        raise HTTPException(
            status_code=400,
            detail="供应商编号已存在",
        )

    return supplier


@router.put(
    "/{supplier_id}",
    response_model=SupplierResponse,
    dependencies=[
        Depends(
            require_permission("supplier:update")
        )
    ],
)
def update_supplier_api(
    supplier_id: int,
    data: SupplierUpdate,
    db: Session = Depends(get_session),
):
    supplier = update_supplier(
        db,
        supplier_id,
        data.model_dump(
            exclude_unset=True
        ),
    )

    if supplier == "code_exists":
        raise HTTPException(
            status_code=400,
            detail="供应商编号已存在",
        )

    if not supplier:
        raise HTTPException(
            status_code=404,
            detail="供应商不存在",
        )

    return supplier


@router.delete(
    "/{supplier_id}",
    dependencies=[
        Depends(
            require_permission("supplier:delete")
        )
    ],
)
def delete_supplier_api(
    supplier_id: int,
    db: Session = Depends(get_session),
):
    supplier = delete_supplier(
        db,
        supplier_id,
    )

    if not supplier:
        raise HTTPException(
            status_code=404,
            detail="供应商不存在",
        )

    return {
        "message": "供应商删除成功",
        "supplier_id": supplier_id,
    }
