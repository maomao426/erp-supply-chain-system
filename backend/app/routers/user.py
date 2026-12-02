from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["用户管理"])

@router.get("/")
async def list_users():
    return {"data": []}

@router.post("/")
async def create_user():
    return {"message": "created"}
