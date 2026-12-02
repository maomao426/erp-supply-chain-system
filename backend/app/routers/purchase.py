from fastapi import APIRouter

router = APIRouter(prefix="/purchases", tags=["采购管理"])

@router.get("/")
async def list_purchase_orders():
    return {"data": []}
