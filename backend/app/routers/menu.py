from fastapi import APIRouter

router = APIRouter(prefix="/menus", tags=["菜单管理"])

@router.get("/")
async def list_menus():
    return {"data": []}
