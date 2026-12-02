from fastapi import APIRouter

router = APIRouter(prefix="/roles", tags=["角色管理"])

@router.get("/")
async def list_roles():
    return {"data": []}

@router.post("/")
async def create_role():
    return {"message": "created"}
