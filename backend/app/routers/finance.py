from fastapi import APIRouter

router = APIRouter(prefix="/finance", tags=["财务管理"])

@router.get("/")
async def list_finance_records():
    return {"data": []}
