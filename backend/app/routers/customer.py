from fastapi import APIRouter

router = APIRouter(prefix="/customers", tags=["客户管理"])

@router.get("/")
async def list_customers():
    return {"data": []}
