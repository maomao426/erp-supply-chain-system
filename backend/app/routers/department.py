from fastapi import APIRouter

router = APIRouter(prefix="/departments", tags=["部门管理"])

@router.get("/")
async def list_departments():
    return {"data": []}
