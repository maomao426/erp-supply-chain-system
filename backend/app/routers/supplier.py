from fastapi import APIRouter

router = APIRouter(prefix="/suppliers", tags=["供应商管理"])

@router.get("/")
async def list_suppliers():
    return {"data": []}
