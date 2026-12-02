from fastapi import APIRouter

router = APIRouter(prefix="/warehouses", tags=["仓库管理"])

@router.get("/")
async def list_warehouses():
    return {"data": []}
