from fastapi import APIRouter

router = APIRouter(prefix="/inventory", tags=["库存管理"])

@router.get("/")
async def list_inventory():
    return {"data": []}
