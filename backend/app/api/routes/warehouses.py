from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.session import get_session

from app.api.schemas.warehouse import (
    WarehouseCreate,
    WarehouseUpdate,
    WarehouseResponse,
)

from app.api.services.warehouse_service import (
    get_warehouses,
    get_warehouse,
    create_warehouse,
    update_warehouse,
    delete_warehouse,
)

from app.modules.auth.dependency import require_permission


router = APIRouter(
    prefix="/warehouses",
    tags=["仓库管理"],
)


@router.get(
    "",
    response_model=list[WarehouseResponse],
    dependencies=[
        Depends(
            require_permission("warehouse:read")
        )
    ],
)
def list_warehouses(
    keyword: str = Query(
        "",
        description="仓库名称或编码"
    ),
    db: Session = Depends(get_session),
):
    return get_warehouses(db, keyword=keyword)


@router.get(
    "/{warehouse_id}",
    response_model=WarehouseResponse,
    dependencies=[
        Depends(
            require_permission("warehouse:read")
        )
    ],
)
def get_warehouse_detail(
    warehouse_id: int,
    db: Session = Depends(get_session),
):
    warehouse = get_warehouse(db, warehouse_id)

    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="仓库不存在",
        )

    return warehouse


@router.post(
    "",
    response_model=WarehouseResponse,
    dependencies=[
        Depends(
            require_permission("warehouse:create")
        )
    ],
)
def create_warehouse_api(
    data: WarehouseCreate,
    db: Session = Depends(get_session),
):
    warehouse = create_warehouse(db, data)

    if warehouse is None:
        raise HTTPException(
            status_code=400,
            detail="仓库编码已存在",
        )

    return warehouse


@router.put(
    "/{warehouse_id}",
    response_model=WarehouseResponse,
    dependencies=[
        Depends(
            require_permission("warehouse:update")
        )
    ],
)
def update_warehouse_api(
    warehouse_id: int,
    data: WarehouseUpdate,
    db: Session = Depends(get_session),
):
    warehouse = update_warehouse(
        db,
        warehouse_id,
        data.model_dump(exclude_unset=True),
    )

    if warehouse == "code_exists":
        raise HTTPException(
            status_code=400,
            detail="仓库编码已存在",
        )

    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="仓库不存在",
        )

    return warehouse


@router.delete(
    "/{warehouse_id}",
    dependencies=[
        Depends(
            require_permission("warehouse:delete")
        )
    ],
)
def delete_warehouse_api(
    warehouse_id: int,
    db: Session = Depends(get_session),
):
    warehouse = delete_warehouse(db, warehouse_id)

    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="仓库不存在",
        )

    return {
        "message": "仓库删除成功",
        "warehouse_id": warehouse_id,
    }
