from fastapi import APIRouter

router = APIRouter(prefix="/categories", tags=["分类管理"])

@router.get("/")
async def list_categories():
    return {"data": []}
