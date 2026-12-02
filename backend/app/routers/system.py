from fastapi import APIRouter

router = APIRouter(prefix="/system", tags=["系统管理"])

@router.get("/config")
async def get_system_config():
    return {"config": {}}

@router.put("/config")
async def update_system_config():
    return {"message": "updated"}
