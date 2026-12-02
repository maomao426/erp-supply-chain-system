from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session


from app.database.session import get_session


from app.modules.auth.dependency import require_permission


from app.api.schemas.menu import (
    MenuCreate,
    MenuUpdate,
    MenuResponse,
)


from app.api.services.menu_service import (
    get_menus,
    get_menu,
    create_menu,
    update_menu,
    delete_menu,
)



router = APIRouter(
    prefix="/menus",
    tags=["菜单管理"]
)



# =====================================================
# 获取菜单列表
# =====================================================

@router.get(
    "",
    response_model=list[MenuResponse],
    dependencies=[
        Depends(
            require_permission("menu:read")
        )
    ]
)
def list_menus(
    db: Session = Depends(get_session)
):

    return get_menus(db)



# =====================================================
# 获取单个菜单
# =====================================================

@router.get(
    "/{menu_id}",
    response_model=MenuResponse,
    dependencies=[
        Depends(
            require_permission("menu:read")
        )
    ]
)
def get_menu_detail(
    menu_id: int,
    db: Session = Depends(get_session)
):

    menu = get_menu(
        db,
        menu_id
    )


    if not menu:

        raise HTTPException(
            status_code=404,
            detail="菜单不存在"
        )


    return menu



# =====================================================
# 创建菜单
# =====================================================

@router.post(
    "",
    response_model=MenuResponse,
    dependencies=[
        Depends(
            require_permission("menu:create")
        )
    ]
)
def create_menu_api(
    data: MenuCreate,
    db: Session = Depends(get_session)
):

    menu = create_menu(
        db,
        data
    )


    return menu



# =====================================================
# 修改菜单
# =====================================================

@router.put(
    "/{menu_id}",
    response_model=MenuResponse,
    dependencies=[
        Depends(
            require_permission("menu:update")
        )
    ]
)
def update_menu_api(
    menu_id: int,
    data: MenuUpdate,
    db: Session = Depends(get_session)
):

    menu = update_menu(
        db,
        menu_id,
        data
    )


    if not menu:

        raise HTTPException(
            status_code=404,
            detail="菜单不存在"
        )


    return menu



# =====================================================
# 删除菜单
# =====================================================

@router.delete(
    "/{menu_id}",
    dependencies=[
        Depends(
            require_permission("menu:delete")
        )
    ]
)
def delete_menu_api(
    menu_id: int,
    db: Session = Depends(get_session)
):

    menu = delete_menu(
        db,
        menu_id
    )


    if not menu:

        raise HTTPException(
            status_code=404,
            detail="菜单不存在"
        )


    return {
        "message": "删除成功"
    }