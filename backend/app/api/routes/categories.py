from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.session import get_session

from app.api.schemas.category import (
    CategoryCreate,
    CategoryUpdate,
    CategoryResponse,
)

from app.api.services.category_service import (
    get_categories,
    get_category,
    create_category,
    update_category,
    delete_category,
)

from app.modules.auth.dependency import require_permission


router = APIRouter(
    prefix="/categories",
    tags=["分类管理"],
)


@router.get(
    "",
    response_model=list[CategoryResponse],
    dependencies=[
        Depends(
            require_permission("category:read")
        )
    ],
)
def list_categories(
    keyword: str = Query(
        "",
        description="分类名称或编码"
    ),
    db: Session = Depends(get_session),
):
    return get_categories(db, keyword=keyword)


@router.get(
    "/{category_id}",
    response_model=CategoryResponse,
    dependencies=[
        Depends(
            require_permission("category:read")
        )
    ],
)
def get_category_detail(
    category_id: int,
    db: Session = Depends(get_session),
):
    category = get_category(db, category_id)

    if not category:
        raise HTTPException(
            status_code=404,
            detail="分类不存在",
        )

    return category


@router.post(
    "",
    response_model=CategoryResponse,
    dependencies=[
        Depends(
            require_permission("category:create")
        )
    ],
)
def create_category_api(
    data: CategoryCreate,
    db: Session = Depends(get_session),
):
    category = create_category(db, data)

    if category is None:
        raise HTTPException(
            status_code=400,
            detail="分类编码已存在",
        )

    return category


@router.put(
    "/{category_id}",
    response_model=CategoryResponse,
    dependencies=[
        Depends(
            require_permission("category:update")
        )
    ],
)
def update_category_api(
    category_id: int,
    data: CategoryUpdate,
    db: Session = Depends(get_session),
):
    category = update_category(
        db,
        category_id,
        data.model_dump(exclude_unset=True),
    )

    if category == "code_exists":
        raise HTTPException(
            status_code=400,
            detail="分类编码已存在",
        )

    if not category:
        raise HTTPException(
            status_code=404,
            detail="分类不存在",
        )

    return category


@router.delete(
    "/{category_id}",
    dependencies=[
        Depends(
            require_permission("category:delete")
        )
    ],
)
def delete_category_api(
    category_id: int,
    db: Session = Depends(get_session),
):
    category = delete_category(db, category_id)

    if not category:
        raise HTTPException(
            status_code=404,
            detail="分类不存在",
        )

    return {
        "message": "分类删除成功",
        "category_id": category_id,
    }
