from fastapi import APIRouter

router = APIRouter(prefix="/reports", tags=["报表管理"])

@router.get("/")
async def list_reports():
    return {"data": []}
