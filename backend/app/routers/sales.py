from fastapi import APIRouter

router = APIRouter(prefix="/sales", tags=["销售管理"])

@router.get("/")
async def list_sales_orders():
    return {"data": []}
