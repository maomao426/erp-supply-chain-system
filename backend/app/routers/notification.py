from fastapi import APIRouter

router = APIRouter(prefix="/notifications", tags=["通知管理"])

@router.get("/")
async def list_notifications():
    return {"data": []}

@router.post("/read/{notification_id}")
async def mark_as_read(notification_id: int):
    return {"message": "marked as read"}
